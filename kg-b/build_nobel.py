"""Build nobel.xlsx from Wikipedia using country names from ../kg-a/countries.xlsx."""

from __future__ import annotations

import io
import os
import re
import unicodedata
from collections import defaultdict
from datetime import datetime, timezone
from urllib.parse import unquote

import openpyxl
import pandas as pd
import requests
from lxml import html as lxml_html
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

URL_BY_COUNTRY = "https://en.wikipedia.org/wiki/List_of_Nobel_laureates_by_country"
URL_LAUREATES = "https://en.wikipedia.org/wiki/List_of_Nobel_laureates"

USER_AGENT = (
    "NobelDatasetBuilder/1.0 "
    "(https://en.wikipedia.org/wiki/Wikipedia:User-Agent_policy; Python requests)"
)

# Synonym mapping from Wikipedia country labels to exact names in ../kg-a/countries.xlsx (Info sheet)
COUNTRY_NAME_MAP = {
    "Russia/ USSR": "Russia",
    "Russia and Soviet Union": "Russia",
    "Czechia": "Czech Republic",
    "East Timor": "Timor-Leste",
    "China, People's Republic of": "China",
    "China, Republic of": "Taiwan",
    "Congo, Democratic Republic": "Democratic Republic of the Congo",
    "Myanmar (Burma)": "Myanmar",
}

CATEGORIES = [
    "Physics",
    "Chemistry",
    "Physiology or Medicine",
    "Literature",
    "Peace",
    "Economic Sciences",
]


def load_reference_countries(path: str) -> set[str]:
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb["Info"]
    countries: set[str] = set()
    for idx, row in enumerate(ws.iter_rows(values_only=True)):
        if idx == 0:
            continue
        if row and row[0]:
            countries.add(str(row[0]).strip())
    wb.close()
    return countries


def normalize_country(raw_name: str, ref_countries: set[str]) -> str:
    name = re.sub(r"\[[^\]]*\]", "", raw_name).strip()
    name = COUNTRY_NAME_MAP.get(name, name)
    if name in ref_countries:
        return name
    # Case-insensitive fallback against reference Info sheet
    lower_map = {c.lower(): c for c in ref_countries}
    if name.lower() in lower_map:
        return lower_map[name.lower()]
    return name


def fetch_page(url: str) -> tuple[str, str]:
    headers = {"User-Agent": USER_AGENT}
    resp = requests.get(url, headers=headers, timeout=30)
    resp.raise_for_status()
    retrieved = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return resp.text, retrieved


def parse_laureate_count(raw_val: str) -> int:
    text = re.sub(r"\[[^\]]*\]", "", str(raw_val)).strip()
    # Handle range like "1–6" (e.g., Taiwan, which links to 6 laureates under Republic of China
    # and is ranked in the 6-laureate tier on Wikipedia)
    m_range = re.match(r"^(\d+)\s*[–-]\s*(\d+)", text)
    if m_range:
        return int(m_range.group(2))
    # Handle "426 (429)" -> first number is number of laureates (parenthetical is number of prizes)
    m_num = re.match(r"^(\d+)", text)
    if not m_num:
        raise ValueError(f"Could not parse laureate count from: {raw_val!r}")
    return int(m_num.group(1))


def parse_by_country_summary(
    html_text: str, ref_countries: set[str]
) -> list[tuple[str, int]]:
    tables = pd.read_html(io.StringIO(html_text))
    summary_df = None
    for df in tables:
        cols = [str(c) for c in df.columns]
        if len(cols) >= 2 and "Country" in cols[0] and "Nobel" in cols[1]:
            summary_df = df
            break
    if summary_df is None:
        raise RuntimeError("Could not find summary table on List_of_Nobel_laureates_by_country")

    rows: list[tuple[str, int]] = []
    for _, row in summary_df.iterrows():
        raw_country = row.iloc[0]
        raw_count = row.iloc[1]
        if pd.isna(raw_country) or pd.isna(raw_count):
            continue
        country_str = str(raw_country).strip()
        if not country_str:
            continue
        country = normalize_country(country_str, ref_countries)
        count = parse_laureate_count(str(raw_count))
        rows.append((country, count))
    return rows


def fold_ascii(s: str) -> str:
    nfkd = unicodedata.normalize("NFKD", s)
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch)).lower()


def clean_href(href: str | None) -> str | None:
    if not href:
        return None
    if href.startswith("#") or "cite_note" in href:
        return None
    if href.startswith("https://en.wikipedia.org/wiki/"):
        slug = href[len("https://en.wikipedia.org/wiki/") :]
    elif href.startswith("/wiki/"):
        slug = href[len("/wiki/") :]
    elif href.startswith("./"):
        slug = href[2:]
    else:
        return None
    return unquote(slug).split("#")[0]


def parse_country_sections(
    html_text: str, ref_countries: set[str]
) -> tuple[
    dict[str, list[tuple[str, bool, bool, str, list[int]]]],
    dict[str, list[tuple[str, bool, bool, str, list[int]]]],
    dict[int, list[tuple[str, str, bool, bool, str]]],
]:
    """Parse per-country laureate lists from List_of_Nobel_laureates_by_country."""
    doc = lxml_html.fromstring(html_text)
    by_href: dict[str, list[tuple[str, bool, bool, str, list[int]]]] = defaultdict(list)
    by_name: dict[str, list[tuple[str, bool, bool, str, list[int]]]] = defaultdict(list)
    by_year: dict[int, list[tuple[str, str, bool, bool, str]]] = defaultdict(list)

    h3s = doc.xpath("//div[contains(@class,'mw-parser-output')]//h3")
    for h3 in h3s:
        raw_cname = re.sub(r"\[edit\]$", "", h3.text_content()).strip()
        cname = normalize_country(raw_cname, ref_countries)
        parent = h3.getparent()
        node = parent if "mw-heading" in (parent.get("class") or "") else h3
        sib = node.getnext()
        while sib is not None:
            cls = sib.get("class") or ""
            if sib.tag in ("h2", "h3") or "mw-heading" in cls:
                break
            lis = sib.xpath(".//li") if sib.tag != "li" else [sib]
            for li in lis:
                txt = " ".join(li.text_content().split())
                a_tags = [
                    a
                    for a in li.xpath(".//a")
                    if clean_href(a.get("href")) is not None
                ]
                if not a_tags:
                    continue
                slug = clean_href(a_tags[0].get("href"))
                name = a_tags[0].text_content().strip()
                first_chunk = txt.split(",")[0]
                has_star = "*" in first_chunk
                # Check if entry mentions "born in <other country>" (indicates award-time country)
                born_match = re.search(r"\bborn in\b([^,]*)", txt, flags=re.IGNORECASE)
                has_born_other = False
                if born_match:
                    born_place = born_match.group(1).lower()
                    if cname.lower() not in born_place:
                        has_born_other = True
                years = [int(y) for y in re.findall(r"\b(19\d\d|20\d\d)\b", txt)]
                entry = (cname, has_star, has_born_other, txt, years)
                if slug:
                    by_href[slug.lower()].append(entry)
                if name:
                    by_name[fold_ascii(name)].append(entry)
                    for y in years:
                        by_year[y].append((cname, name, has_star, has_born_other, txt))
            sib = sib.getnext()

    return by_href, by_name, by_year


def choose_primary_country(
    candidates: list[tuple[str, bool, bool]],
) -> str | None:
    """Choose a single primary country for a laureate listed under multiple countries.

    Wikipedia marks birth-only countries with '*'. Among non-starred entries,
    entries noting 'born in <other country>' represent the laureate's citizenship
    or affiliation country at award time.
    """
    if not candidates:
        return None
    # Deduplicate while preserving strongest signal per country
    best_per_country: dict[str, tuple[bool, bool]] = {}
    for cname, has_star, has_born_other in candidates:
        prev = best_per_country.get(cname)
        if prev is None:
            best_per_country[cname] = (has_star, has_born_other)
        else:
            # Prefer non-star and has_born_other
            best_per_country[cname] = (
                prev[0] and has_star,
                prev[1] or has_born_other,
            )

    items = [(c, s, b) for c, (s, b) in best_per_country.items()]
    non_star = [x for x in items if not x[1]]
    pool = non_star if non_star else items
    born_other = [x for x in pool if x[2]]
    if born_other:
        pool = born_other
    # Deterministic alphabetical tie-break
    pool.sort(key=lambda x: x[0])
    return pool[0][0]


def match_laureate_country(
    name: str,
    year: int,
    slug: str | None,
    by_href: dict[str, list[tuple[str, bool, bool, str, list[int]]]],
    by_name: dict[str, list[tuple[str, bool, bool, str, list[int]]]],
    by_year: dict[int, list[tuple[str, str, bool, bool, str]]],
) -> str | None:
    # 1. Exact Wikipedia article slug match
    if slug and slug.lower() in by_href:
        hits = by_href[slug.lower()]
        year_hits = [h for h in hits if year in h[4]] or hits
        return choose_primary_country([(h[0], h[1], h[2]) for h in year_hits])

    # 2. Exact ASCII-folded name match
    folded = fold_ascii(name)
    if folded in by_name:
        hits = by_name[folded]
        year_hits = [h for h in hits if year in h[4]] or hits
        return choose_primary_country([(h[0], h[1], h[2]) for h in year_hits])

    # 3. Fuzzy match within the exact same award year (handles middle initials/names & spelling variants)
    tokens = re.findall(r"[a-z]+", folded)
    if not tokens:
        return None
    first_tok, last_tok = tokens[0], tokens[-1]
    given_toks = set(tokens[:-1])
    cand_hits: list[tuple[str, bool, bool]] = []
    for cname, bname, has_star, has_born_other, _txt in by_year.get(year, []):
        btoks = re.findall(r"[a-z]+", fold_ascii(bname))
        if not btoks:
            continue
        b_given = set(btoks[:-1])
        # Match if surname matches and first initial or any given-name token overlaps,
        # OR all query tokens appear in candidate tokens (e.g. "Abiy Ahmed" in "Abiy Ahmed Ali")
        same_surname_and_given = (btoks[-1] == last_tok) and (
            btoks[0][0] == first_tok[0] or bool(given_toks & b_given)
        )
        subset_tokens = len(tokens) >= 2 and all(t in btoks for t in tokens)
        if same_surname_and_given or subset_tokens:
            cand_hits.append((cname, has_star, has_born_other))

    return choose_primary_country(cand_hits)


def parse_laureates_and_categories(
    laureates_html: str,
    by_country_html: str,
    ref_countries: set[str],
    min_year: int = 2000,
) -> tuple[list[tuple[str, int, str, str | None]], list[tuple[str, int]]]:
    by_href, by_name, by_year = parse_country_sections(by_country_html, ref_countries)

    # Use pandas.read_html for all-time ByCategory counts (handles 1901-1968 rowspan cleanly)
    df = pd.read_html(io.StringIO(laureates_html))[0]
    clean_cols = ["Year"] + [
        re.sub(r"\s*\[.*?\]", "", str(c))
        .strip()
        .replace("Physiologyor Medicine", "Physiology or Medicine")
        for c in df.columns[1:]
    ]
    df.columns = clean_cols

    cat_counts: dict[str, int] = {c: 0 for c in CATEGORIES}
    for _, row in df.iterrows():
        m = re.match(r"(\d{4})", str(row["Year"]).strip())
        if not m:
            continue
        for cat in CATEGORIES:
            val = "" if pd.isna(row[cat]) else str(row[cat]).strip()
            val_clean = re.sub(r"\[[^\]]*\]", "", val).strip()
            if (
                not val_clean
                or val_clean in ("—", "–", "-", "None")
                or "not awarded" in val_clean.lower()
                or "cancelled" in val_clean.lower()
            ):
                continue
            parts = [p.strip() for p in val.split(";") if p.strip()]
            cat_counts[cat] += len(parts)

    # Use lxml for 2000-today Laureates so we also preserve Wikipedia hrefs for exact country matching
    doc_l = lxml_html.fromstring(laureates_html)
    ltable = doc_l.xpath("//table[contains(@class,'wikitable')]")[0]
    tr_list = ltable.xpath(".//tr")
    raw_headers = [" ".join(th.text_content().split()) for th in tr_list[0].xpath("./th")]
    table_cats = [
        re.sub(r"\[.*?\]", "", h)
        .strip()
        .replace("Physiologyor Medicine", "Physiology or Medicine")
        for h in raw_headers[1:]
    ]

    laureates_rows: list[tuple[str, int, str, str | None]] = []
    for tr in tr_list[1:]:
        cells = tr.xpath("./th|./td")
        if not cells:
            continue
        m = re.match(r"(\d{4})", cells[0].text_content().strip())
        if not m:
            continue
        year = int(m.group(1))
        if year < min_year:
            continue
        for cat, td in zip(table_cats, cells[1:]):
            cell_txt = " ".join(td.text_content().split())
            cell_clean = re.sub(r"\[[^\]]*\]", "", cell_txt).strip()
            if (
                not cell_clean
                or cell_clean in ("—", "–", "-", "None")
                or "not awarded" in cell_clean.lower()
                or "cancelled" in cell_clean.lower()
            ):
                continue
            parts = [p.strip() for p in cell_txt.split(";") if p.strip()]
            a_tags = [
                a for a in td.xpath(".//a") if clean_href(a.get("href")) is not None
            ]
            for idx_p, raw_part in enumerate(parts):
                name = re.sub(r"\[[^\]]*\]", "", raw_part).strip()
                name = re.sub(r"\s*\(\d+\)\s*$", "", name).strip()
                slug = (
                    clean_href(a_tags[idx_p].get("href"))
                    if idx_p < len(a_tags)
                    else None
                )
                country = match_laureate_country(
                    name, year, slug, by_href, by_name, by_year
                )
                laureates_rows.append((name, year, cat, country))

    by_category_rows = [(cat, cat_counts[cat]) for cat in CATEGORIES]
    return laureates_rows, by_category_rows


def write_sheet_table(
    wb: openpyxl.Workbook,
    sheet_name: str,
    table_name: str,
    headers: list[str],
    rows: list[tuple],
    num_formats: dict[int, str] | None = None,
) -> None:
    ws = wb.create_sheet(title=sheet_name)
    ws.append(headers)
    for row in rows:
        ws.append(list(row))

    max_row = len(rows) + 1
    max_col = len(headers)
    end_col = get_column_letter(max_col)
    ref = f"A1:{end_col}{max_row}"

    tbl = Table(displayName=table_name, ref=ref)
    tbl.tableStyleInfo = TableStyleInfo(
        name="TableStyleMedium9",
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False,
    )
    ws.add_table(tbl)

    # Header styling & freeze top row
    for col_idx in range(1, max_col + 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.alignment = Alignment(horizontal="left", vertical="center")

    if num_formats:
        for col_idx, fmt in num_formats.items():
            for r in range(2, max_row + 1):
                ws.cell(row=r, column=col_idx).number_format = fmt

    # Auto-fit column widths
    for col_idx in range(1, max_col + 1):
        max_len = len(str(headers[col_idx - 1]))
        for r in range(2, max_row + 1):
            val = ws.cell(row=r, column=col_idx).value
            if val is not None:
                max_len = max(max_len, len(str(val)))
        ws.column_dimensions[get_column_letter(col_idx)].width = min(max_len + 4, 80)

    ws.freeze_panes = "A2"


def main() -> None:
    ref_path = os.path.abspath(os.path.join("..", "kg-a", "countries.xlsx"))
    ref_countries = load_reference_countries(ref_path)

    by_country_html, retrieved_by_country = fetch_page(URL_BY_COUNTRY)
    laureates_html, retrieved_laureates = fetch_page(URL_LAUREATES)

    by_country_rows = parse_by_country_summary(by_country_html, ref_countries)
    laureates_rows, by_category_rows = parse_laureates_and_categories(
        laureates_html, by_country_html, ref_countries, min_year=2000
    )

    sources_rows = [
        ("ByCountry", URL_BY_COUNTRY, retrieved_by_country),
        ("Laureates", URL_LAUREATES, retrieved_laureates),
        ("Laureates", URL_BY_COUNTRY, retrieved_by_country),
        ("ByCategory", URL_LAUREATES, retrieved_laureates),
    ]

    wb = openpyxl.Workbook()
    # Remove default sheet
    wb.remove(wb.active)

    write_sheet_table(
        wb,
        "ByCountry",
        "tblByCountry",
        ["Country", "Laureates"],
        by_country_rows,
        num_formats={2: "#,##0"},
    )
    write_sheet_table(
        wb,
        "Laureates",
        "tblLaureates",
        ["Name", "Year", "Category", "Country"],
        laureates_rows,
        num_formats={2: "0"},
    )
    write_sheet_table(
        wb,
        "ByCategory",
        "tblByCategory",
        ["Category", "Count"],
        by_category_rows,
        num_formats={2: "#,##0"},
    )
    write_sheet_table(
        wb,
        "Sources",
        "tblSources",
        ["Sheet", "URL", "Retrieved"],
        sources_rows,
    )

    out_path = os.path.abspath("nobel.xlsx")
    wb.save(out_path)

    # Print row counts (data rows) for each sheet
    print(f"Saved {out_path}")
    print(f"ByCountry:  {len(by_country_rows)} rows")
    print(f"Laureates:  {len(laureates_rows)} rows")
    print(f"ByCategory: {len(by_category_rows)} rows")
    print(f"Sources:    {len(sources_rows)} rows")


if __name__ == "__main__":
    main()
