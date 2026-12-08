"""Build countries.xlsx from Wikipedia tables.

Usage:
    uv run --with pandas --with lxml --with openpyxl --with requests python build_countries.py
    uv run --with pandas --with lxml --with openpyxl --with requests python build_countries.py --output temp.xlsx
"""

import argparse
import datetime
import io
from pathlib import Path
import re
from typing import Optional

from lxml import html as lxml_html
import openpyxl
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo
import pandas as pd
import requests

DEFAULT_OUTPUT_PATH = Path(__file__).resolve().parent / "countries.xlsx"

HEADERS = {
    "User-Agent": "CountriesExcelBuilder/1.0 (https://en.wikipedia.org/wiki/Main_Page; Python requests)"
}

SOURCES = {
    "Population": "https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population",
    "Area": "https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_area",
    "Continent": "https://en.wikipedia.org/wiki/List_of_sovereign_states_and_dependent_territories_by_continent",
    "Capitals": "https://en.wikipedia.org/wiki/List_of_national_capitals",
}

BRACKET_RE = re.compile(r"\[[^\]]*\]")
TRAILING_SOV_RE = re.compile(
    r"\s*\((?:UK|US|France|Denmark|China|Australia|Netherlands|New Zealand|Norway|Chile|Argentina|Unclaimed|disputed|Finland)\)\s*$"
)

# Canonical English country/dependency name mapping across all Wikipedia sources
CANONICAL_NAME_MAP = {
    "Bahamas, The": "Bahamas",
    "The Bahamas": "Bahamas",
    "Gambia, The": "Gambia",
    "The Gambia": "Gambia",
    "Congo, Democratic Republic of the": "Democratic Republic of the Congo",
    "Congo, Republic of the": "Republic of the Congo",
    "Congo": "Republic of the Congo",
    "Korea, North": "North Korea",
    "Korea, South": "South Korea",
    "East Timor": "Timor-Leste",
    "Ivory Coast (Côte d'Ivoire)": "Ivory Coast",
    "Côte d'Ivoire": "Ivory Coast",
    "United States Virgin Islands": "U.S. Virgin Islands",
    "Guernsey, Bailiwick of": "Guernsey",
    "Falklands": "Falkland Islands",
    "Sahrawi Arab Democratic Republic": "Western Sahara",
    "Åland Islands": "Åland",
    "French Southern Territories": "French Southern and Antarctic Lands",
    "Saint Helena": "Saint Helena, Ascension and Tristan da Cunha",
    "Svalbard and Jan Mayen": "Svalbard",
}

# Non-country / planetary / continent / subnational aggregate rows to exclude
EXCLUDE_POP = {"World"}
EXCLUDE_AREA = {
    "Earth",
    "Antarctica",
    "Australian Antarctic Territory",
    "Queen Maud Land",
    "British Antarctic Territory",
    "Marie Byrd Land",
    "Argentine Antarctica",
    "Chilean Antarctic Territory",
    "Ross Dependency",
    "Adélie Land",
    "Peter I Island",
    "Kingdom of Denmark",
    "France (metropolitan)",
    "Norway (mainland)",
    "England",
    "Scotland",
    "Wales",
    "Northern Ireland",
    "Easter Island",
    "Spratly Islands",
}
EXCLUDE_CAPITALS = {
    "European Union (de facto)",
    "European Union",
    "Ascension Island",
    "Tristan da Cunha",
    "British Antarctic Territory",
}

CONTINENTS = {"Africa", "Asia", "Europe", "North America", "Oceania", "South America"}


def normalize_country(raw: str) -> str:
    s = str(raw).replace("\xa0", " ").strip()
    s = BRACKET_RE.sub("", s).strip()
    s = TRAILING_SOV_RE.sub("", s).strip()
    s = re.sub(r"\s+", " ", s)
    return CANONICAL_NAME_MAP.get(s, s)


def fetch_html(url: str) -> tuple[str, str]:
    resp = requests.get(url, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    retrieved = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return resp.text, retrieved


def parse_date_value(raw) -> Optional[object]:
    if pd.isna(raw):
        return None
    s = BRACKET_RE.sub("", str(raw)).strip()
    if not s or s.lower() == "nan":
        return None
    for fmt in ("%d %b %Y", "%d %B %Y", "%Y-%m-%d"):
        try:
            return datetime.datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    # Keep partial dates like '2023' or 'Dec 2026' as exact text without inventing day/month
    return s


def parse_population(html_text: str) -> list[tuple[str, Optional[int], Optional[object]]]:
    df = pd.read_html(io.StringIO(html_text))[0]
    rows = []
    seen = set()
    for _, r in df.iterrows():
        loc = r["Location"]
        if pd.isna(loc):
            continue
        raw_loc = BRACKET_RE.sub("", str(loc)).strip()
        if not raw_loc or raw_loc in EXCLUDE_POP:
            continue
        country = normalize_country(raw_loc)
        if country in seen:
            continue
        seen.add(country)

        pop_val = r["Population"]
        if pd.isna(pop_val):
            pop_int = None
        else:
            pop_clean = re.sub(r"[^\d.]", "", str(pop_val))
            pop_int = int(round(float(pop_clean))) if pop_clean else None

        dt_val = parse_date_value(r["Date"])
        rows.append((country, pop_int, dt_val))
    return rows


def parse_area(html_text: str) -> list[tuple[str, Optional[float]]]:
    tables = pd.read_html(io.StringIO(html_text))
    target_df = None
    for t in tables:
        cols = [str(c) for c in t.columns]
        if any("Country / dependency" in c for c in cols):
            target_df = t
            break
    if target_df is None:
        raise RuntimeError("Could not find Area table in Wikipedia page")

    loc_col = next(c for c in target_df.columns if "Country / dependency" in str(c))
    tot_col = next(c for c in target_df.columns if "Total in km" in str(c))

    rows = []
    seen = set()
    for _, r in target_df.iterrows():
        loc = r[loc_col]
        if pd.isna(loc):
            continue
        country = normalize_country(str(loc))
        if not country or country in EXCLUDE_AREA:
            continue
        if country in seen:
            continue
        seen.add(country)

        tot = r[tot_col]
        area_num: Optional[float] = None
        if not pd.isna(tot):
            m = re.match(r"^\s*([\d,]+(?:\.\d+)?)", str(tot))
            if m:
                num_str = m.group(1).replace(",", "")
                val = float(num_str)
                area_num = int(val) if val.is_integer() else val

        rows.append((country, area_num))
    return rows


def parse_continent_page(html_text: str) -> dict[str, list[str]]:
    tree = lxml_html.fromstring(html_text)
    cont_map: dict[str, list[str]] = {}
    cur_cont: Optional[str] = None
    for el in tree.xpath("//h2 | //table[contains(@class, 'wikitable')]"):
        if el.tag == "h2":
            txt = re.sub(r"\[edit\]$", "", "".join(el.itertext()).strip()).strip()
            cur_cont = txt if txt in CONTINENTS else None
        elif cur_cont:
            for tr in el.xpath(".//tr"):
                tds = tr.xpath("./td")
                if not tds:
                    continue
                cell = re.sub(r"\s+", " ", "".join(tds[0].itertext()).strip())
                if not cell or cell.startswith("↓") or "↑" in cell or "→" in cell:
                    continue
                common = cell.split(" – ")[0]
                country = normalize_country(common)
                if not country:
                    continue
                lst = cont_map.setdefault(country, [])
                if cur_cont not in lst:
                    lst.append(cur_cont)
    return cont_map


def parse_capitals_page(html_text: str) -> tuple[dict[str, list[str]], dict[str, str]]:
    tables = pd.read_html(io.StringIO(html_text))
    target_df = None
    for t in tables:
        cols = [str(c) for c in t.columns]
        if "City/Town" in cols and "Country/Territory" in cols:
            target_df = t
            break
    if target_df is None:
        raise RuntimeError("Could not find Capitals table in Wikipedia page")

    cap_map: dict[str, list[str]] = {}
    cap_cont_map: dict[str, str] = {}

    for _, r in target_df.iterrows():
        raw_c = r["Country/Territory"]
        if pd.isna(raw_c):
            continue
        raw_c_clean = BRACKET_RE.sub("", str(raw_c)).replace("\xa0", " ").strip()
        if not raw_c_clean or raw_c_clean in EXCLUDE_CAPITALS:
            continue
        country = normalize_country(raw_c_clean)
        if country in EXCLUDE_CAPITALS:
            continue

        city = r["City/Town"]
        if not pd.isna(city):
            city_clean = BRACKET_RE.sub("", str(city)).replace("\xa0", " ").strip()
            city_clean = re.sub(r"\s+", " ", city_clean)
            if city_clean:
                lst = cap_map.setdefault(country, [])
                if city_clean not in lst:
                    lst.append(city_clean)

        cont = r["Continent"]
        if not pd.isna(cont):
            cont_clean = BRACKET_RE.sub("", str(cont)).strip()
            if cont_clean in CONTINENTS:
                cap_cont_map[country] = cont_clean

    return cap_map, cap_cont_map


def format_capitals(cities: list[str]) -> Optional[str]:
    if not cities:
        return None
    if len(cities) == 1:
        return cities[0]

    def priority(city: str) -> int:
        low = city.lower()
        if "official" in low or "constitutional" in low or "de jure" in low or "executive" in low:
            return 0
        if "former" in low:
            return 2
        return 1

    ordered = sorted(cities, key=priority)
    return ", ".join(ordered)


def build_info(
    cont_map: dict[str, list[str]],
    cap_map: dict[str, list[str]],
    cap_cont_map: dict[str, str],
) -> list[tuple[str, Optional[str], Optional[str]]]:
    all_countries = sorted(set(cont_map.keys()) | set(cap_map.keys()))
    rows = []
    for country in all_countries:
        conts = cont_map.get(country, [])
        if len(conts) == 1:
            continent = conts[0]
        elif len(conts) > 1:
            c_pref = cap_cont_map.get(country)
            continent = c_pref if c_pref in conts else conts[0]
        else:
            continent = cap_cont_map.get(country)

        capital = format_capitals(cap_map.get(country, []))
        rows.append((country, continent, capital))
    return rows


def add_table_sheet(
    wb: openpyxl.Workbook,
    sheet_name: str,
    table_name: str,
    headers: list[str],
    rows: list[tuple],
    col_formats: Optional[dict[int, str]] = None,
) -> None:
    ws = wb.create_sheet(title=sheet_name)
    ws.append(headers)
    for row in rows:
        ws.append(list(row))

    max_row = max(len(rows) + 1, 2)
    max_col = len(headers)
    ref = f"A1:{get_column_letter(max_col)}{max_row}"

    tab = Table(displayName=table_name, ref=ref)
    tab.tableStyleInfo = TableStyleInfo(
        name="TableStyleMedium9",
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False,
    )
    ws.add_table(tab)

    ws.freeze_panes = "A2"
    for col_idx in range(1, max_col + 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.alignment = Alignment(horizontal="left", vertical="center")

    if col_formats:
        for row_idx in range(2, len(rows) + 2):
            for col_idx, fmt in col_formats.items():
                cell = ws.cell(row=row_idx, column=col_idx)
                val = cell.value
                if val is None:
                    continue
                if fmt == "area_num":
                    if isinstance(val, int):
                        cell.number_format = "#,##0"
                    elif isinstance(val, float):
                        if val.is_integer():
                            cell.number_format = "#,##0"
                        else:
                            dec = len(str(val).split(".")[1])
                            cell.number_format = "#,##0." + ("0" * min(dec, 2))
                elif fmt == "date_or_text":
                    if isinstance(val, datetime.date):
                        cell.number_format = "yyyy-mm-dd"
                else:
                    cell.number_format = fmt

    for col_idx in range(1, max_col + 1):
        max_len = len(str(headers[col_idx - 1]))
        for row_idx in range(2, len(rows) + 2):
            val = ws.cell(row=row_idx, column=col_idx).value
            if val is not None:
                if isinstance(val, datetime.date):
                    s_len = 12
                elif isinstance(val, (int, float)):
                    s_len = len(f"{val:,.2f}")
                else:
                    s_len = len(str(val))
                if s_len > max_len:
                    max_len = s_len
        ws.column_dimensions[get_column_letter(col_idx)].width = min(max_len + 4, 65)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Download Wikipedia country tables and build countries.xlsx."
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help=f"Output Excel workbook path (default: {DEFAULT_OUTPUT_PATH.name})",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output_path = args.output.resolve()

    pop_html, pop_ts = fetch_html(SOURCES["Population"])
    area_html, area_ts = fetch_html(SOURCES["Area"])
    cont_html, cont_ts = fetch_html(SOURCES["Continent"])
    cap_html, cap_ts = fetch_html(SOURCES["Capitals"])

    pop_rows = parse_population(pop_html)
    area_rows = parse_area(area_html)
    cont_map = parse_continent_page(cont_html)
    cap_map, cap_cont_map = parse_capitals_page(cap_html)
    info_rows = build_info(cont_map, cap_map, cap_cont_map)

    sources_rows = [
        ("Population", SOURCES["Population"], pop_ts),
        ("Area", SOURCES["Area"], area_ts),
        ("Info", SOURCES["Continent"], cont_ts),
        ("Info", SOURCES["Capitals"], cap_ts),
    ]

    wb = openpyxl.Workbook()
    wb.remove(wb.active)

    add_table_sheet(
        wb,
        sheet_name="Population",
        table_name="tblPopulation",
        headers=["Country", "Population", "Date"],
        rows=pop_rows,
        col_formats={2: "#,##0", 3: "date_or_text"},
    )
    add_table_sheet(
        wb,
        sheet_name="Area",
        table_name="tblArea",
        headers=["Country", "Area_km2"],
        rows=area_rows,
        col_formats={2: "area_num"},
    )
    add_table_sheet(
        wb,
        sheet_name="Info",
        table_name="tblInfo",
        headers=["Country", "Continent", "Capital"],
        rows=info_rows,
    )
    add_table_sheet(
        wb,
        sheet_name="Sources",
        table_name="tblSources",
        headers=["Sheet", "URL", "Retrieved"],
        rows=sources_rows,
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)

    print(f"Saved: {output_path}")
    print(f"Population: {len(pop_rows)} rows")
    print(f"Area: {len(area_rows)} rows")
    print(f"Info: {len(info_rows)} rows")
    print(f"Sources: {len(sources_rows)} rows")


if __name__ == "__main__":
    main()
