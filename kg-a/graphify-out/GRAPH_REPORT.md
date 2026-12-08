# Graph Report - kg-a  (2026-12-08)

## Corpus Check
- Corpus is ~7,071 words - fits in a single context window. You may not need a graph.

## Summary
- 67 nodes · 129 edges · 7 communities (5 shown, 2 thin omitted)
- Extraction: 86% EXTRACTED · 13% INFERRED · 1% AMBIGUOUS · INFERRED: 17 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Workbook Schema & Data Sources
- Geographic Classification & Capital Rules
- HTTP Fetching & Module Dependencies
- HTML Table Parsing & Normalization
- Excel Workbook Assembly & Formatting
- Eurasian Extremes & City-States
- CLI Argument Parsing

## God Nodes (most connected - your core abstractions)
1. `Info Sheet (269 Countries/Territories)` - 11 edges
2. `main()` - 10 edges
3. `Population Sheet (239 Countries/Territories)` - 10 edges
4. `Area Sheet (256 Countries/Territories)` - 10 edges
5. `Sources Sheet (Provenance Registry)` - 9 edges
6. `Continent Column (Geographic Region Classification)` - 9 edges
7. `parse_population()` - 7 edges
8. `normalize_country()` - 6 edges
9. `parse_area()` - 6 edges
10. `parse_capitals_page()` - 6 edges

## Surprising Connections (you probably didn't know these)
- `Continent Column (Geographic Region Classification)` --references--> `Wikipedia: List of sovereign states and dependent territories by continent`  [INFERRED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 0 → community 1_
- `main()` --calls--> `fetch_html()`  [EXTRACTED]
  build_countries.py → build_countries.py  _Bridges community 2 → community 4_
- `main()` --calls--> `parse_population()`  [EXTRACTED]
  build_countries.py → build_countries.py  _Bridges community 3 → community 4_
- `main()` --calls--> `parse_args()`  [EXTRACTED]
  build_countries.py → build_countries.py  _Bridges community 6 → community 4_
- `India (Most Populous Country: 1,429,404,000)` --references--> `Population Sheet (239 Countries/Territories)`  [EXTRACTED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 0 → community 5_

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Cross-Sheet Country Entity Join Schema** — graphify_out_converted_countries_22812207_sheet_population, graphify_out_converted_countries_22812207_sheet_area, graphify_out_converted_countries_22812207_sheet_info, graphify_out_converted_countries_22812207_col_country [EXTRACTED 1.00]
- **Wikipedia Multi-List Data Provenance Pipeline** — graphify_out_converted_countries_22812207_sheet_sources, graphify_out_converted_countries_22812207_wiki_list_by_population, graphify_out_converted_countries_22812207_wiki_list_by_area, graphify_out_converted_countries_22812207_wiki_list_by_continent, graphify_out_converted_countries_22812207_wiki_list_national_capitals [EXTRACTED 1.00]
- **Six-Continent Classification Taxonomy** — graphify_out_converted_countries_22812207_col_continent, graphify_out_converted_countries_22812207_continent_africa, graphify_out_converted_countries_22812207_continent_asia, graphify_out_converted_countries_22812207_continent_europe, graphify_out_converted_countries_22812207_continent_north_america, graphify_out_converted_countries_22812207_continent_oceania, graphify_out_converted_countries_22812207_continent_south_america [EXTRACTED 1.00]

## Communities (7 total, 2 thin omitted)

### Community 0 - "Workbook Schema & Data Sources"
Cohesion: 0.23
Nodes (14): Area_km2 Column (Descending Surface Area in km²), Country Column (Cross-Sheet Entity Join Key), Date Column (Population Reference Timestamp), Population Column (Descending Integer Count), Source Provenance Schema (Sheet, URL, Retrieved), Countries Excel Workbook (countries.xlsx), Pitcairn Islands (Smallest Population: 35), Area Sheet (256 Countries/Territories) (+6 more)

### Community 1 - "Geographic Classification & Capital Rules"
Cohesion: 0.20
Nodes (11): Capital Column (National/Territorial Capital Field), Continent Column (Geographic Region Classification), Africa, North America, Oceania, South America, South Africa (Tri-Capital Executive/Judicial/Legislative Split), Partially Recognized and Disputed Territories (+3 more)

### Community 3 - "HTML Table Parsing & Normalization"
Cohesion: 0.47
Nodes (6): normalize_country(), parse_area(), parse_capitals_page(), parse_continent_page(), parse_date_value(), parse_population()

### Community 4 - "Excel Workbook Assembly & Formatting"
Cohesion: 0.29
Nodes (4): add_table_sheet(), build_info(), format_capitals(), main()

### Community 5 - "Eurasian Extremes & City-States"
Cohesion: 0.33
Nodes (6): Asia, Europe, India (Most Populous Country: 1,429,404,000), Russia (Largest Country by Area: 17,098,246 km²), Vatican City (Smallest Area: 0.44 km²), City-States and Special Administrative Regions

## Ambiguous Edges - Review These
- `Wikipedia: List of national capitals` → `Blank Capital Convention for Uninhabited Territories and SARs`  [AMBIGUOUS]
  graphify-out/converted/countries_22812207.md · relation: conceptually_related_to

## Knowledge Gaps
- **2 isolated node(s):** `Population Column (Descending Integer Count)`, `Source Provenance Schema (Sheet, URL, Retrieved)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 13 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Info Sheet (269 Countries/Territories)` connect `Workbook Schema & Data Sources` to `Geographic Classification & Capital Rules`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Info Sheet (269 Countries/Territories)` (e.g. with `Area Sheet (256 Countries/Territories)` and `Population Sheet (239 Countries/Territories)`) actually correct?**
  _`Info Sheet (269 Countries/Territories)` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Population Column (Descending Integer Count)`, `Source Provenance Schema (Sheet, URL, Retrieved)` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Continent Column (Geographic Region Classification)` connect `Geographic Classification & Capital Rules` to `Workbook Schema & Data Sources`, `Eurasian Extremes & City-States`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Population Sheet (239 Countries/Territories)` (e.g. with `Area Sheet (256 Countries/Territories)` and `Info Sheet (269 Countries/Territories)`) actually correct?**
  _`Population Sheet (239 Countries/Territories)` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Why does `Population Sheet (239 Countries/Territories)` connect `Workbook Schema & Data Sources` to `Eurasian Extremes & City-States`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Wikipedia: List of national capitals` and `Blank Capital Convention for Uninhabited Territories and SARs`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._