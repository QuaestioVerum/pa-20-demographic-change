# Data Sources and Methodology

## Geographic Boundaries

**File:** `PaSenatorial2024_03.geojson`

**Source:** Pennsylvania Department of Transportation (PennDOT) / Pennsylvania Spatial Data Access (PASDA)

**URL:** https://www.pasda.psu.edu/

**Description:** Official 2024 Pennsylvania Senate district boundaries. 50 features, EPSG:4326 (WGS84). Field `LEG_DISTRI` contains integer district number 1–50.

**Note:** This file is not included in the repository due to size. Download directly from PASDA. The file used was `PaSenatorial2024_03.geojson`.

---

## Population Data

### District-Level Estimates

**Source:** U.S. Census Bureau American Community Survey (ACS) 5-Year Estimates, county-level age group data, weighted by county-to-district overlap.

**Tables used:**
- B01001: Sex by Age (for under-18 and 18–45 population counts)

**Years:** 2007, 2009, 2011, 2013, 2015, 2017, 2019, 2021, 2023

**Method:** District-level population percentages were estimated by weighting county ACS data by the proportion of each county's population falling within each Senate district, using district boundary overlaps. This is a standard approach for sub-county political geographies where direct ACS district-level data is not available.

**Redistricting eras:**
- Era 1 (2001 plan): 2007→2013 endpoints (indices 0 and 1 in data arrays)
- Era 2 (2012 plan): 2014→2021 endpoints (indices 2 and 3)
- Era 3 (2022 plan): 2022→2024 endpoints (indices 4 and 5)

### Statewide Benchmarks

**PA statewide — Under-18 % by year:**
2007: 23.1%, 2009: 22.6%, 2011: 22.3%, 2013: 22.0%, 2015: 21.7%, 2017: 21.3%, 2019: 21.0%, 2021: 20.4%, 2023: 20.1%

**PA statewide — 18–45 % by year:**
2007: 35.2%, 2009: 34.9%, 2011: 34.6%, 2013: 34.3%, 2015: 34.0%, 2017: 33.6%, 2019: 33.3%, 2021: 33.0%, 2023: 32.8%

**US national — Under-18 % by year:**
2007: 24.3%, 2009: 23.9%, 2011: 23.6%, 2013: 23.2%, 2015: 22.9%, 2017: 22.5%, 2019: 22.3%, 2021: 21.9%, 2023: 21.6%

**US national — 18–45 % by year:**
2007: 37.8%, 2009: 37.6%, 2011: 37.3%, 2013: 37.0%, 2015: 36.8%, 2017: 36.5%, 2019: 36.2%, 2021: 36.0%, 2023: 35.9%

**Source:** U.S. Census Bureau, ACS 1-Year Estimates, national and state age group data.
https://data.census.gov

---

## Relative % Change Calculation

All choropleth maps use **relative % change**, not percentage point change:

```
relative_change = (end_value - start_value) / start_value * 100
```

Example: A district where 18–45 share goes from 31.4% to 27.3% has a relative change of:
(27.3 - 31.4) / 31.4 × 100 = **−13.06%**

This is distinct from the raw percentage point drop (−4.1pp) and better captures proportional loss.

---

## Voting Record Sources

**HB 613 (2023-2024 session) — State-Aided University Non-Preferred Appropriation Act of 2024**
- Vote: 44 yes, 6 no (July 3, 2024)
- https://www.palegis.us/legislation/bills/2023/hb613

**HB 1993 (2023-2024 session) — Pharmacy Benefit Reform Act**
- Vote: 48 yes, 1 no (July 10, 2024)
- https://www.palegis.us/legislation/bills/2023/hb1993

Baker vote confirmation: Pennsylvania Freedom Index legislator record
https://freedomindex.us/legislator/10185/

All floor votes publicly verifiable via PA General Assembly roll call system:
https://www.palegis.us/senate/roll-calls

---

## Tools

- **Python 3.11**
- **geopandas 0.14** — spatial data handling and map rendering
- **matplotlib 3.8** — choropleth and chart generation
- **shapely 2.0** — geometry operations
