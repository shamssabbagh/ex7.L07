# Graph Report - kg-b  (2026-12-08)

## Corpus Check
- Corpus is ~6,064 words - fits in a single context window. You may not need a graph.

## Summary
- 484 nodes · 1400 edges · 24 communities
- Extraction: 83% EXTRACTED · 17% INFERRED · 0% AMBIGUOUS · INFERRED: 234 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- US Laureates Hub (2006-2024)
- Chemistry Prize & Laureates
- Smaller-Count Nobel Countries
- 2004, 2014 & 2023 Laureates
- 2007, 2011 & Australian Laureates
- European Literature & 2022 Peace
- Nobel Builder Python Pipeline
- 2001 & 2010 Laureates
- 2016 Nobel Prizes
- 2019 Nobel Prizes
- 2021 Nobel Prizes
- 2020 Nobel Prizes
- 2013 Nobel Prizes
- 2018 Nobel Prizes
- 2005 Nobel Prizes
- 2000 Nobel Prizes & South Korea
- 2003 Nobel Prizes
- Peace Prize & Human Rights
- 2025 Nobel Prizes
- 2012 Nobel Prizes
- 2002 Nobel Prizes
- Workbook Structure & Wikipedia Sources
- South Asian Peace Laureates
- 2018 Peace Laureates

## God Nodes (most connected - your core abstractions)
1. `United States (426 laureates)` - 160 edges
2. `Sheet: ByCountry` - 86 edges
3. `Physics (231 laureates)` - 73 edges
4. `Chemistry (202 laureates)` - 70 edges
5. `Physiology or Medicine (235 laureates)` - 67 edges
6. `Economic Sciences (101 laureates)` - 58 edges
7. `Peace (144 laureates)` - 39 edges
8. `Sheet: Laureates` - 32 edges
9. `United Kingdom (143 laureates)` - 29 edges
10. `Literature (123 laureates)` - 28 edges

## Surprising Connections (you probably didn't know these)
- `Sheet: Laureates` --shares_data_with--> `Sheet: ByCountry`  [INFERRED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 2 → community 21_
- `Sheet: ByCountry` --references--> `Australia (15 laureates)`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 2 → community 4_
- `Sheet: ByCountry` --references--> `Austria (25 laureates)`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 2 → community 5_
- `Sheet: ByCountry` --references--> `Bangladesh (1 laureate)`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 2 → community 17_
- `Sheet: ByCountry` --references--> `Belgium (12 laureates)`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 2 → community 12_

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Six Nobel Prize Categories** — graphify_out_converted_nobel_622da880_physics, graphify_out_converted_nobel_622da880_chemistry, graphify_out_converted_nobel_622da880_physiology_or_medicine, graphify_out_converted_nobel_622da880_literature, graphify_out_converted_nobel_622da880_peace, graphify_out_converted_nobel_622da880_economic_sciences [EXTRACTED 1.00]
- **International Organization Peace Laureates Without Country Affiliation** — graphify_out_converted_nobel_622da880_united_nations, graphify_out_converted_nobel_622da880_international_atomic_energy_agency, graphify_out_converted_nobel_622da880_grameen_bank, graphify_out_converted_nobel_622da880_intergovernmental_panel_on_climate_change, graphify_out_converted_nobel_622da880_european_union, graphify_out_converted_nobel_622da880_international_campaign_to_abolish_nuclear_weapons, graphify_out_converted_nobel_622da880_world_food_programme [EXTRACTED 1.00]
- **2026 Nobel Laureates** — graphify_out_converted_nobel_622da880_francis_halzen, graphify_out_converted_nobel_622da880_henri_b_kagan, graphify_out_converted_nobel_622da880_kensō_soai, graphify_out_converted_nobel_622da880_karl_deisseroth, graphify_out_converted_nobel_622da880_peter_hegemann, graphify_out_converted_nobel_622da880_georg_nagel, graphify_out_converted_nobel_622da880_anne_carson, graphify_out_converted_nobel_622da880_navi_pillay, graphify_out_converted_nobel_622da880_robert_e_hall, graphify_out_converted_nobel_622da880_michael_woodford [EXTRACTED 1.00]

## Communities (24 total, 0 thin omitted)

### Community 0 - "US Laureates Hub (2006-2024)"
Cohesion: 0.09
Nodes (52): Andrew Fire (2006, Physiology or Medicine), Barack Obama (2009, Peace), Barry Barish (2017, Physics), Ben Bernanke (2022, Economic Sciences), Carol W. Greider (2009, Physiology or Medicine), Charles K. Kao (2009, Physics), Christopher A. Sims (2011, Economic Sciences), Craig Mello (2006, Physiology or Medicine) (+44 more)

### Community 1 - "Chemistry Prize & Laureates"
Cohesion: 0.10
Nodes (43): Aaron Ciechanover (2004, Chemistry), Ada Yonath (2009, Chemistry), Akira Suzuki (2010, Chemistry), Angus Deaton (2015, Economic Sciences), Arthur B. McDonald (2015, Physics), Avram Hershko (2004, Chemistry), Aziz Sancar (2015, Chemistry), Carolyn Bertozzi (2022, Chemistry) (+35 more)

### Community 2 - "Smaller-Count Nobel Countries"
Cohesion: 0.05
Nodes (41): Algeria (2 laureates), Argentina (5 laureates), Azerbaijan (1 laureate), Brazil (1 laureate), Bulgaria (1 laureate), Chile (2 laureates), Costa Rica (1 laureate), Cyprus (1 laureate) (+33 more)

### Community 3 - "2004, 2014 & 2023 Laureates"
Cohesion: 0.10
Nodes (37): Alexey Ekimov (2023, Chemistry), Anne L'Huillier (2023, Physics), Claudia Goldin (2023, Economic Sciences), David Gross (2004, Physics), Drew Weissman (2023, Physiology or Medicine), Edvard Moser (2014, Physiology or Medicine), Edward C. Prescott (2004, Economic Sciences), Eric Betzig (2014, Chemistry) (+29 more)

### Community 4 - "2007, 2011 & Australian Laureates"
Cohesion: 0.11
Nodes (36): Adam Riess (2011, Physics), Al Gore (2007, Peace), Albert Fert (2007, Physics), Arvid Carlsson (2000, Physiology or Medicine), Australia (15 laureates), Barry Marshall (2005, Physiology or Medicine), Brian Schmidt (2011, Physics), Bruce Beutler (2011, Physiology or Medicine) (+28 more)

### Community 5 - "European Literature & 2022 Peace"
Cohesion: 0.10
Nodes (33): Alain Aspect (2022, Physics), Ales Bialiatski (2022, Peace), Alice Munro (2013, Literature), Anne Carson (2026, Literature), Annie Ernaux (2022, Literature), Anton Zeilinger (2022, Physics), Austria (25 laureates), Belarus (6 laureates) (+25 more)

### Community 6 - "Nobel Builder Python Pipeline"
Cohesion: 0.12
Nodes (13): choose_primary_country(), clean_href(), fetch_page(), fold_ascii(), load_reference_countries(), main(), match_laureate_country(), normalize_country() (+5 more)

### Community 7 - "2001 & 2010 Laureates"
Cohesion: 0.13
Nodes (27): Andre Geim (2010, Physics), Carl Wieman (2001, Physics), China (3 laureates), Christopher A. Pissarides (2010, Economic Sciences), Dale T. Mortensen (2010, Economic Sciences), Eric Allin Cornell (2001, Physics), George Akerlof (2001, Economic Sciences), Ghana (1 laureate) (+19 more)

### Community 8 - "2016 Nobel Prizes"
Cohesion: 0.17
Nodes (17): Ben Feringa (2016, Chemistry), Bengt R. Holmström (2016, Economic Sciences), Bob Dylan (2016, Literature), Colombia (2 laureates), David J. Thouless (2016, Physics), Duncan Haldane (2016, Physics), Finland (5 laureates), Fraser Stoddart (2016, Chemistry) (+9 more)

### Community 9 - "2019 Nobel Prizes"
Cohesion: 0.23
Nodes (16): Abhijit Banerjee (2019, Economic Sciences), Abiy Ahmed (2019, Peace), Akira Yoshino (2019, Chemistry), Didier Queloz (2019, Physics), Esther Duflo (2019, Economic Sciences), Ethiopia (1 laureate), Gregg L. Semenza (2019, Physiology or Medicine), Jim Peebles (2019, Physics) (+8 more)

### Community 10 - "2021 Nobel Prizes"
Cohesion: 0.22
Nodes (15): Abdulrazak Gurnah (2021, Literature), Ardem Patapoutian (2021, Physiology or Medicine), Benjamin List (2021, Chemistry), David Card (2021, Economic Sciences), David Julius (2021, Physiology or Medicine), David MacMillan (2021, Chemistry), Dmitry Muratov (2021, Peace), Giorgio Parisi (2021, Physics) (+7 more)

### Community 11 - "2020 Nobel Prizes"
Cohesion: 0.26
Nodes (13): Andrea M. Ghez (2020, Physics), Charles M. Rice (2020, Physiology or Medicine), Emmanuelle Charpentier (2020, Chemistry), Harvey J. Alter (2020, Physiology or Medicine), Jennifer Doudna (2020, Chemistry), Louise Glück (2020, Literature), Michael Houghton (2020, Physiology or Medicine), Paul Milgrom (2020, Economic Sciences) (+5 more)

### Community 12 - "2013 Nobel Prizes"
Cohesion: 0.28
Nodes (13): Arieh Warshel (2013, Chemistry), Belgium (12 laureates), Eugene F. Fama (2013, Economic Sciences), François Englert (2013, Physics), James E. Rothman (2013, Physiology or Medicine), Lars Peter Hansen (2013, Economic Sciences), Martin Karplus (2013, Chemistry), Michael Levitt (2013, Chemistry) (+5 more)

### Community 13 - "2018 Nobel Prizes"
Cohesion: 0.26
Nodes (13): Arthur Ashkin (2018, Physics), Donna Strickland (2018, Physics), Frances H. Arnold (2018, Chemistry), George Smith (2018, Chemistry), Greg Winter (2018, Chemistry), Gérard Mourou (2018, Physics), James P. Allison (2018, Physiology or Medicine), Olga Tokarczuk (2018, Literature) (+5 more)

### Community 14 - "2005 Nobel Prizes"
Cohesion: 0.26
Nodes (13): Egypt (6 laureates), Harold Pinter (2005, Literature), International Atomic Energy Agency (2005, Peace), John L. Hall (2005, Physics), Mohamed ElBaradei (2005, Peace), Richard R. Schrock (2005, Chemistry), Robert Aumann (2005, Economic Sciences), Robert H. Grubbs (2005, Chemistry) (+5 more)

### Community 15 - "2000 Nobel Prizes & South Korea"
Cohesion: 0.27
Nodes (12): Alan J. Heeger (2000, Chemistry), Alan MacDiarmid (2000, Chemistry), Daniel McFadden (2000, Economic Sciences), Han Kang (2024, Literature), Herbert Kroemer (2000, Physics), Hideki Shirakawa (2000, Chemistry), Jack Kilby (2000, Physics), James Heckman (2000, Economic Sciences) (+4 more)

### Community 16 - "2003 Nobel Prizes"
Cohesion: 0.26
Nodes (12): Alexei Abrikosov (2003, Physics), Anthony James Leggett (2003, Physics), Clive Granger (2003, Economic Sciences), J. M. Coetzee (2003, Literature), Paul Lauterbur (2003, Physiology or Medicine), Peter Agre (2003, Chemistry), Peter Mansfield (2003, Physiology or Medicine), Robert F. Engle (2003, Economic Sciences) (+4 more)

### Community 17 - "Peace Prize & Human Rights"
Cohesion: 0.26
Nodes (12): Bangladesh (1 laureate), Ellen Johnson Sirleaf (2011, Peace), Grameen Bank (2006, Peace), Iran (2 laureates), Leymah Gbowee (2011, Peace), Liberia (2 laureates), Muhammad Yunus (2006, Peace), Narges Mohammadi (2023, Peace) (+4 more)

### Community 18 - "2025 Nobel Prizes"
Cohesion: 0.30
Nodes (12): Fred Ramsdell (2025, Physiology or Medicine), Joel Mokyr (2025, Economic Sciences), John Clarke (2025, Physics), John M. Martinis (2025, Physics), Mary E. Brunkow (2025, Physiology or Medicine), María Corina Machado (2025, Peace), Michel H. Devoret (2025, Physics), Peter Howitt (2025, Economic Sciences) (+4 more)

### Community 19 - "2012 Nobel Prizes"
Cohesion: 0.29
Nodes (10): Alvin E. Roth (2012, Economic Sciences), Brian K. Kobilka (2012, Chemistry), David J. Wineland (2012, Physics), European Union (2012, Peace), John B. Gurdon (2012, Physiology or Medicine), Lloyd S. Shapley (2012, Economic Sciences), Robert J. Lefkowitz (2012, Chemistry), Serge Haroche (2012, Physics) (+2 more)

### Community 20 - "2002 Nobel Prizes"
Cohesion: 0.36
Nodes (10): Daniel Kahneman (2002, Economic Sciences), H. Robert Horvitz (2002, Physiology or Medicine), Jimmy Carter (2002, Peace), John Sulston (2002, Physiology or Medicine), Masatoshi Koshiba (2002, Physics), Raymond Davis Jr. (2002, Physics), Riccardo Giacconi (2002, Physics), Sydney Brenner (2002, Physiology or Medicine) (+2 more)

### Community 21 - "Workbook Structure & Wikipedia Sources"
Cohesion: 0.60
Nodes (6): nobel.xlsx (Nobel Laureates Workbook), Sheet: ByCategory, Sheet: Laureates, Sheet: Sources, Wikipedia: List of Nobel laureates, Wikipedia: List of Nobel laureates by country

### Community 22 - "South Asian Peace Laureates"
Cohesion: 0.40
Nodes (5): India (13 laureates), Kailash Satyarthi (2014, Peace), Malala Yousafzai (2014, Peace), Navi Pillay (2026, Peace), Pakistan (2 laureates)

### Community 23 - "2018 Peace Laureates"
Cohesion: 0.50
Nodes (4): Democratic Republic of the Congo (1 laureate), Denis Mukwege (2018, Peace), Iraq (1 laureate), Nadia Murad (2018, Peace)

## Knowledge Gaps
- **40 isolated node(s):** `Ireland (11 laureates)`, `Czech Republic (6 laureates)`, `Taiwan (6 laureates)`, `Argentina (5 laureates)`, `Romania (4 laureates)` (+35 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 52 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `United States (426 laureates)` connect `US Laureates Hub (2006-2024)` to `Chemistry Prize & Laureates`, `Smaller-Count Nobel Countries`, `2004, 2014 & 2023 Laureates`, `2007, 2011 & Australian Laureates`, `European Literature & 2022 Peace`, `2001 & 2010 Laureates`, `2016 Nobel Prizes`, `2019 Nobel Prizes`, `2021 Nobel Prizes`, `2020 Nobel Prizes`, `2013 Nobel Prizes`, `2018 Nobel Prizes`, `2005 Nobel Prizes`, `2000 Nobel Prizes & South Korea`, `2003 Nobel Prizes`, `2025 Nobel Prizes`, `2012 Nobel Prizes`, `2002 Nobel Prizes`?**
  _High betweenness centrality (0.376) - this node is a cross-community bridge._
- **What connects `Ireland (11 laureates)`, `Czech Republic (6 laureates)`, `Taiwan (6 laureates)` to the rest of the system?**
  _40 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `US Laureates Hub (2006-2024)` be split into smaller, more focused modules?**
  _Cohesion score 0.09049773755656108 - nodes in this community are weakly interconnected._
- **Why does `Sheet: ByCountry` connect `Smaller-Count Nobel Countries` to `US Laureates Hub (2006-2024)`, `Chemistry Prize & Laureates`, `2004, 2014 & 2023 Laureates`, `2007, 2011 & Australian Laureates`, `European Literature & 2022 Peace`, `2001 & 2010 Laureates`, `2016 Nobel Prizes`, `2019 Nobel Prizes`, `2021 Nobel Prizes`, `2013 Nobel Prizes`, `2018 Nobel Prizes`, `2005 Nobel Prizes`, `2000 Nobel Prizes & South Korea`, `2003 Nobel Prizes`, `Peace Prize & Human Rights`, `2025 Nobel Prizes`, `Workbook Structure & Wikipedia Sources`, `South Asian Peace Laureates`, `2018 Peace Laureates`?**
  _High betweenness centrality (0.276) - this node is a cross-community bridge._
- **Should `Chemistry Prize & Laureates` be split into smaller, more focused modules?**
  _Cohesion score 0.09634551495016612 - nodes in this community are weakly interconnected._
- **Why does `Physics (231 laureates)` connect `2004, 2014 & 2023 Laureates` to `US Laureates Hub (2006-2024)`, `Chemistry Prize & Laureates`, `2007, 2011 & Australian Laureates`, `European Literature & 2022 Peace`, `2001 & 2010 Laureates`, `2016 Nobel Prizes`, `2019 Nobel Prizes`, `2021 Nobel Prizes`, `2020 Nobel Prizes`, `2013 Nobel Prizes`, `2018 Nobel Prizes`, `2005 Nobel Prizes`, `2000 Nobel Prizes & South Korea`, `2003 Nobel Prizes`, `2025 Nobel Prizes`, `2012 Nobel Prizes`, `2002 Nobel Prizes`, `Workbook Structure & Wikipedia Sources`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Should `Smaller-Count Nobel Countries` be split into smaller, more focused modules?**
  _Cohesion score 0.04878048780487805 - nodes in this community are weakly interconnected._