# Global Learning Proficiency: World, Africa and Ghana

**[View the interactive dashboard](https://public.tableau.com/shared/85KMWMTBJ?:display_count=n&:origin=viz_share_link)**

**Can children read and do mathematics?** An analysis of learning proficiency across the world, Africa and Ghana, using UNESCO, World Bank and PISA 2025 data, with statistical validation and a Tableau dashboard.

![Project summary](images/project_summary.png)

## Headlines
- **World:** an estimated 44% of children reach minimum proficiency in reading at the end of primary, and 43% in mathematics (2024).
- **Sub-Saharan Africa:** 24% in both subjects, compared with 84% (reading) in Europe and Northern America.
- **Ghana:** girls and boys perform similarly, except in Grade 6 reading, where girls lead by 2.9 points.
- **PISA 2025:** GDP per capita has the strongest association with proficiency (Spearman 0.78).

## Questions
1. How does proficiency compare across countries and school levels?
2. How do African countries in PISA 2025 compare with all participating countries?
3. What does Ghana's 2024 data show, including differences between girls and boys?
4. Which World Bank indicators are associated with PISA proficiency?

## Key findings

### PISA 2025 (share of students reaching at least Level 2)
| Subject | 5 African countries | All 86 countries |
|---|---|---|
| Mathematics | 18.4% | 49.5% |
| Reading | 18.7% | 52.2% |

The African countries are Mauritius, Zambia, Morocco, Kenya and Rwanda. They do not represent the whole continent, and they are included in the 86-country average.

### Ghana, 2024
| Assessment | Both sexes | Girls | Boys |
|---|---|---|---|
| Mathematics, Grade 4 | 65.6% | 65.8% | 65.4% |
| Mathematics, Grade 6 | 63.6% | 63.7% | 63.6% |
| Reading, Grade 4 | 59.6% | 59.6% | 59.6% |
| Reading, Grade 6 | 72.8% | 74.7% | 71.8% |

The clearest gender difference is in Grade 6 reading, where girls are 2.9 points ahead.

### Country characteristics and PISA 2025
Spearman correlations, mathematics / reading:

| World Bank indicator | Correlation | Countries |
|---|---|---|
| GDP per capita (PPP) | 0.78 / 0.78 | 86 |
| Internet users | 0.59 / 0.55 | 86 |
| Pupil-teacher ratio (2012-2019 data) | -0.58 / -0.54 | 81 |
| Primary completion | 0.18 / 0.20 | 72 |
| Education expenditure | 0.17 / 0.19 | 82 |

- In the model with GDP, internet use, education expenditure and primary completion (69 countries), R² is 0.58 for mathematics and 0.60 for reading.
- In that model, GDP per capita is the strongest predictor. Primary completion is also significant for reading. Internet use and education expenditure are not significant.
- Using indicator values from 2022 or earlier gives similar results for GDP (0.76 / 0.77).

These are **associations between countries**. They do not show that any indicator causes higher proficiency.

## Dashboard
`dashboard/Learning_Proficiency_Story.twbx` is a three-page Tableau workbook:

1. **World:** headline estimates, a country map and regional comparison
2. **Africa and Ghana:** an Africa map, country comparison, Ghana gender results and the PISA gap
3. **Drivers:** GDP and internet scatter plots and correlations

## Approach
1. Audited coverage by country, year and indicator before comparing anything
2. Compared latest available results, and used UNESCO's estimates for world and regional figures
3. Matched PISA 2025 results to World Bank indicators
4. Tested associations with confidence intervals, adjusted p-values, regression, non-linear models and leave-one-out checks

## Reproduce
From the repository root (needs pandas, openpyxl and scipy):

```bash
python analysis/build_dashboard_data.py    # rebuilds data/dashboard_data.xlsx
python analysis/lagged_correlations.py     # rebuilds the lagged correlation table
```

## Repository
| Path | Contents |
|---|---|
| `dashboard/` | Tableau workbook |
| `analysis/` | Python scripts |
| `data/` | Tidy table behind the dashboard |
| `images/` | Summary graphic and screenshots |
| `Africa_Analysis/` | Coverage, comparability, results and the Ghana case study |
| `Global_Analysis/` | Coverage audits, PISA 2025 and statistical validation |

## Data sources
- [UNESCO Institute for Statistics](https://databrowser.uis.unesco.org/), SDG indicator 4.1.1, November 2026 release, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- [World Bank Open Data](https://data.worldbank.org/)

Two raw files, `SDG_DATA_NATIONAL.csv` and `SDG_METADATA.csv`, are not included because of their size. Download them from the UIS.

## Limitations
- Coverage differs greatly by year, grade and country.
- National and regional assessments are not directly comparable with PISA.
- The primary-level rows in `Global_2025_Indicator_Summary.csv` cover 16 African countries only, so they are not global averages.
- Country averages are not weighted by population.
- The pupil-teacher ratio data is older than the other indicators.
- Ghana's figures come from the 2024 National Standardised Test (Grades 4 and 6, private schools excluded). Many other African countries use different tests, so they are not directly comparable.

## Author
Richmond Antwi, data analyst, Ghana
