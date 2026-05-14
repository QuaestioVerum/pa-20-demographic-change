# PA Senate District 20 — Youth Population Loss Analysis

Independent research on demographic decline in Pennsylvania Senate District 20 (Sen. Lisa Baker, R-20), with comparison to statewide and national trends.

## Key Finding

District 20 ranks **#1 worst out of all 50 Pennsylvania Senate districts** for losing working-age adults (18–45) over the full period 2007–2024, with a relative decline of **−13.06%** — nearly double the Pennsylvania statewide rate and more than 3 percentage points worse than the next-worst district.

For under-18 population loss, District 20 ranks **#4 worst** out of 50 districts.

---

## Repository Structure

```
pa_senate_d20/
├── README.md
├── data/
│   ├── district_population_pct.csv       # 18-45 and under-18 % by district, all 6 time points
│   ├── benchmarks.csv                    # PA statewide and US national benchmarks
│   └── district_rankings.csv            # Full 1-50 ranking for both cohorts
├── maps/
│   ├── pa_senate_18_45_only.png          # Three-era choropleth, 18-45 cohort
│   └── pa_senate_18_45_trend.png         # Trend line chart: D-20, PA, US
├── code/
│   └── generate_maps.py                  # Python script to reproduce all maps
└── sources.md                            # Full data sourcing and methodology
```

---

## Outputs

### Choropleth Maps
Three-era maps showing relative % change in 18–45 population share per district. Color scaled to each era's actual min/max — red = larger relative loss, blue = smaller. District 20 outlined in gold.

- **Era 1:** 2001 redistricting plan, 2007→2013
- **Era 2:** 2012 redistricting plan, 2014→2021
- **Era 3:** 2022 redistricting plan, 2022→2024

### Trend Line Chart
18–45 % of population from 2007–2023 for:
- PA statewide
- District 20 (Baker)
- US national

---

## Voting Record

Two bills passed with strong Republican majority support that directly affect 18–45 retention, against which Sen. Baker voted no:

| Bill | Subject | Vote | Baker |
|------|---------|------|-------|
| HB 1993 (July 2024) | Pharmacy Benefit Manager reform — banned spread pricing, patient steering, clawbacks by PBMs | 48–1 | **NO** (lone dissenter) |
| HB 613 (July 2024) | State university funding — Penn State, Pitt, Temple, Lincoln; funds in-state tuition discounts of $15K+/year | 44–6 | **NO** |

Vote records publicly verifiable at: https://www.palegis.us

---

## Reproduction

Requires Python 3.8+ with:
```
geopandas
matplotlib
shapely
```

Install:
```bash
pip install geopandas matplotlib shapely
```

Run:
```bash
python code/generate_maps.py
```

GeoJSON boundary file must be downloaded separately (see sources.md).
