# GoldSense AI — Integrated Gold and Platinum Research Documentation



**Project:** GoldSense AI  

**Research Period:** January 2019 – October 2026  

**Market Focus:** India  

**Research Type:** Historical Price, Performance, Comparative and Macroeconomic Analysis  

**Data Approach:** Zero-cost public data sources  

**Status:** Integrated Research Documentation — Task 75



---



## 1. Research Objective



The objective of this research is to study historical gold and platinum price movements, compare their performance, examine their relationship with macroeconomic indicators, and develop an evidence-based understanding of the Indian precious-metals market.



The research focuses on:



- Gold and platinum price trends.

- Monthly and yearly performance.

- Return and volatility comparison.

- Gold-to-platinum price ratio.

- Rolling correlation between gold and platinum returns.

- Macroeconomic factors such as USD/INR, inflation, interest rates and global market indicators.

- Data quality, source verification and research limitations.



## 2. Research Period and Data Coverage



| Item | Details |

|---|---|

| Start period | January 2019 |

| End period | October 2026 |

| Monthly observations | 94 |

| Gold price coverage | 94 monthly observations |

| Platinum price coverage | 94 monthly observations |

| Research frequency | Monthly |

| Currency | Indian Rupees (INR) |

| Price unit | Estimated INR per 10 grams |



The integrated monthly dataset contains 94 observations from January 2019 through October 2026.



The monthly estimates are calculated using global commodity prices and USD/INR exchange rates. They must not be interpreted as verified Indian retail prices or official Indian benchmark rates.



## 3. Data Sources



### 3.1 World Bank Pink Sheet



Used for historical global gold and platinum commodity prices.



Source: https://www.worldbank.org/en/research/commodity-markets



### 3.2 Federal Reserve Economic Data (FRED)



Used for macroeconomic and exchange-rate indicators.



Source: https://fred.stlouisfed.org/



Relevant series include:



- USD/INR exchange rate.

- Broad US Dollar Index.

- US Consumer Price Index.

- US Federal Funds Rate.

- US Treasury yield indicators.



### 3.3 Data Calculation Method



Estimated INR price per 10 grams:



Estimated INR per 10g = (Global USD price per troy ounce × USD/INR × 10) / 31.1034768



This calculation converts the global USD price into an estimated INR price per 10 grams.



**Important:** This calculation does not include Indian import duties, GST, local premiums, making charges, retail margins or other market-specific costs.



## 4. Integrated Research Dataset



Task 73 created the integrated monthly research master.



Main script:



`60_build_gold_platinum_research_master.py`



Output directory:



`outputs/gold_platinum_research_master/`



Generated files:



1. `60_gold_platinum_research_master_monthly.csv`

2. `60_gold_platinum_research_master_quality_report.csv`

3. `60_gold_platinum_research_master_summary.txt`



The master dataset combines:



- Gold estimated INR prices.

- Platinum estimated INR prices.

- Gold monthly returns.

- Platinum monthly returns.

- USD/INR changes.

- Macroeconomic indicators.

- Gold-to-platinum price ratio.

- Return spread.

- Rolling 12-month return correlation.

- Source and verification labels.



The integration uses the Date field and validates one-to-one monthly records.



## 5. Comparative Interpretation



Task 74 generated the comparative interpretation.



Main script:



`61_gold_platinum_research_interpretation.py`



Output directory:



`outputs/gold_platinum_research_master/`



The generated outputs include:



- Calendar-year comparison.

- Monthly performance comparison.

- Performance summary.

- Price-ratio summary and extremes.

- Rolling-correlation summary and extremes.

- Top outperformance months.

- Interpretation quality report.

- Research interpretation text report.



### 5.1 Monthly Performance



| Metric | Gold | Platinum |

|---|---:|---:|

| Average monthly return | +1.648% | +1.336% |

| Monthly return volatility | 3.799% | 7.394% |



Gold outperformed platinum in 56 of 93 valid monthly comparisons.



Platinum outperformed gold in 37 of 93 valid monthly comparisons.



These figures describe historical estimated returns and do not predict future performance.



### 5.2 Calendar-Year Performance



| Year | Gold Return | Platinum Return |

|---|---:|---:|

| 2019 | Not available | Not available |

| 2020 | +29.97% | +15.11% |

| 2021 | -1.34% | -5.86% |

| 2022 | +9.88% | +17.03% |

| 2023 | +13.75% | -6.64% |

| 2024 | +33.39% | +2.39% |

| 2025 | +72.43% | +113.85% |

| 2026 (Jan–Oct) | +1.07% | -9.16% |



2019 calendar-year returns are unavailable because the required December 2018 baseline is outside the dataset.



2026 represents a partial year, not a full calendar-year return.



### 5.3 Gold-to-Platinum Price Ratio



| Metric | Value |

|---|---:|

| Average ratio | 2.096 |

| Median ratio | 2.050 |

| Minimum ratio | 1.450 |

| Maximum ratio | 3.377 |



The ratio represents the estimated gold price divided by the estimated platinum price, using the same currency and weight unit.



It helps compare the relative price levels of the two metals.



### 5.4 Rolling 12-Month Return Correlation



| Metric | Value |

|---|---:|

| Average correlation | +0.415 |

| Minimum correlation | -0.135 |

| Maximum correlation | +0.869 |

| Valid rolling observations | 82 |



The correlation measures the historical relationship between gold and platinum monthly returns over rolling 12-month periods.



Correlation does not establish causation or guarantee that both metals will move together in the future.



## 6. Research Interpretation



The historical results show differences in the performance and volatility of gold and platinum.



Key observations:



1. Gold recorded lower monthly return volatility than platinum during the research period.

2. Gold outperformed platinum in more valid monthly comparisons.

3. Platinum recorded stronger estimated calendar-year performance in 2025.

4. Gold recorded stronger relative calendar-year performance in 2024.

5. The gold-to-platinum price ratio varied considerably over the research period.

6. The rolling correlation changed over time, indicating that the relationship between the two metals was not constant.



These are descriptive statistical observations. They do not independently establish the reasons behind individual price movements.



## 7. Data Quality and Validation



Task 73 and Task 74 included structural and calculation checks.



Validation results:



- 94 expected monthly observations.

- No duplicate monthly dates.

- No missing estimated gold prices.

- No missing estimated platinum prices.

- 93 valid monthly return observations.

- 82 valid rolling 12-month correlation observations.

- Correlation values remain within the valid range of -1 to +1.

- Source and verification labels are retained.



The missing first-period returns and rolling-correlation warm-up observations are expected calculation limitations.



Macroeconomic indicators may contain missing values where the original source does not provide an observation. These values should not be filled without a documented methodological reason.



## 8. Data Verification and Important Limitations



This research uses free public sources because paid historical Indian benchmark data is outside the project's budget.



Important limitations:



1. Monthly INR prices are calculated estimates, not verified Indian market benchmark rates.

2. Global commodity prices may differ from Indian market prices because of duties, taxes, premiums and other local factors.

3. Historical Indian platinum benchmark coverage remains incomplete.

4. Source purity and methodology must be independently confirmed before describing a dataset as an official 999-purity benchmark.

5. The monthly dataset does not provide a complete daily Indian market history.

6. Macroeconomic correlation does not prove that an indicator caused a price movement.

7. Historical performance cannot guarantee future returns.



### Publication Rule



The dashboard and research reports must clearly distinguish:



- Officially verified Indian benchmark prices.

- Secondary-source observations.

- Calculated global-to-INR estimates.

- Unverified or incomplete historical observations.



Do not label calculated estimates as official Indian gold or platinum prices.



## 9. Research Ethics and Interpretation Rules



- Use reliable and traceable public sources.

- Preserve source names and URLs.

- Record verification status.

- Do not invent missing market explanations.

- Use "Insufficient evidence" when a price movement explanation cannot be verified.

- Avoid unsupported claims about festivals, industrial demand or macroeconomic events causing price changes.

- Do not present historical analysis as investment advice.

- Respect source terms and publication restrictions.



## 10. Next Research Workstreams



The next research stages will expand the project beyond historical price comparison.



### Workstream A — Indian Industry Identification and Classification



First identify the broad range of industries that use gold and platinum.



Then develop a classification framework and validate free data sources before conducting individual industry analysis.



Potential areas for investigation include:



- Jewellery and consumer luxury.

- Investment, bullion and financial markets.

- Electronics and electrical applications.

- Automotive and catalytic converters.

- Chemicals, petrochemicals and energy.

- Healthcare, medical and dental applications.

- Aerospace and defence.

- Glass, fibreglass and industrial manufacturing.

- Other specialized applications.



Gold and platinum applications must be distinguished. Quantitative demand figures should be included only when supported by credible sources.



### Workstream B — Indian Festivals and Seasonal Demand



Study relevant Indian festivals, including:



- Akshaya Tritiya.

- Dhanteras.

- Diwali.

- Dussehra and Navratri.

- Ugadi and Gudi Padwa.

- Pongal and Sankranti.

- Onam.

- Durga Puja.



Compare verified festival dates with historical price windows. Do not assume that a festival caused a price movement.



### Workstream C — Indian Wedding and Marriage Seasons



Study regional wedding seasons, available jewellery demand indicators and historical price movements.



### Workstream D — GST, Taxation and Government Policy



Investigate documented changes in GST, import duties and other relevant government policies using official sources.



Separate policy effects from global commodity price and currency movements.



### Workstream E — Indian Economic Conditions



Examine relevant indicators such as:



- Inflation.

- RBI policy rates.

- USD/INR exchange rates.

- Household purchasing power.

- Gold and platinum imports.

- Economic growth.

- Government policy.



## 11. Zero-Cost Research Strategy



The project will prioritize free and publicly accessible sources.



Potential sources include:



- World Bank.

- FRED.

- Reserve Bank of India.

- Ministry of Finance.

- Ministry of Commerce and Industry.

- Directorate General of Commercial Intelligence and Statistics.

- World Gold Council.

- World Platinum Investment Council.

- US Geological Survey.

- Relevant Indian government and industry publications.



Source availability, access conditions and methodology must be checked before using any dataset.



No paid historical data subscription is required for the planned research stages.



## 12. Final Status



**Task 73:** Integrated Gold–Platinum Research Master — Completed.



**Task 74:** Gold–Platinum Comparative Interpretation — Completed.



**Task 75:** Integrated Research Documentation — Documentation content prepared.



The integrated research provides a reproducible foundation for further India-focused market, industry, seasonal-demand and macroeconomic analysis.



**Final Research Principle:** Every conclusion must be supported by traceable evidence, clearly stated calculations and transparent limitations.



---



**Document:** `gold_platinum_integrated_research_documentation.md`  

**Project:** GoldSense AI  

**Research Period:** January 2019 – October 2026  

**Status:** Task 75 — Ready for file save and validation




# GoldSense AI — Integrated Research Documentation Addendum

## Tasks 76–82: Industry Research, Trade Analysis and Market Evidence

**Documentation update date:** 02 December 2026  
**Research period:** January 2019 – October 2026 for the integrated monthly price analysis  
**Scope:** Indian gold and platinum markets, industry demand, jewellery trade, import/export classification and supporting global comparisons.

---

## Task 76 — Industry Classification and Source Validation

### Objective

Establish a structured classification of gold and platinum end-use industries and identify reliable Indian and international sources for future research.

### Research coverage

The industry framework contains:
- 11 end-use industry categories.
- 6 supply-chain activities.
- 3 broad analytical categories.
- A candidate source registry of 18 sources with more than 34 source-to-industry mappings.

Industries considered include jewellery, investment, electronics and electrical equipment, automotive catalysts, chemicals and petrochemicals, glass and fibreglass, medical and dental applications, energy and hydrogen, aerospace and defence, and industrial equipment.

### Verified findings

| Evidence | Finding | Scope and limitation |
|---|---|---|
| WGC | India gold jewellery demand was 430.5 tonnes in 2025, compared with 563.4 tonnes in 2024. | Annual Indian jewellery demand |
| WGC | India gold bar and coin demand was 280.4 tonnes in 2025. | Investment demand |
| IBM | Primary gold production was 1,603 kg in FY 2023–24. | Domestic mine production |
| IBM | Total bullion production was 16,639 kg in FY 2023–24. | Broader bullion category, not primary mine production alone |
| RBI | Gold reserves were 880.52 tonnes as of 31 March 2026. | Central-bank reserve holdings, not consumer demand |
| WPIC | Platinum demand is distributed across automotive, industrial, jewellery and investment applications. | Global platinum evidence, not an Indian sector breakdown |
| USGS | Published PGM statistics include grouped platinum-group-metal categories. | Do not interpret aggregate PGM figures as platinum-only |
| BIS | Indian hallmarking FAQs cover gold and silver. | Not evidence of platinum hallmarking coverage |

### Conclusion

A source classification framework is available for further industry research. Gold and platinum must be analysed separately because their applications, demand structures and available evidence differ.

Candidate HS classifications require verification against applicable official tariff schedules before being used as definitive commodity classifications.

---

## Task 77 — India Platinum Import and Export Data Availability and Validation

### Objective

Identify official Indian trade-data sources and establish a reproducible register of platinum-specific import and export observations.

### Official source portals

- Imports: https://tradestat.commerce.gov.in/meidb/commoditywise_import
- Exports: https://tradestat.commerce.gov.in/meidb/commoditywise_export

The TradeStat observations were collected using the 8-digit specific HS-code option and quantity reporting.

### Platinum trade-code register

| HS code | Commodity classification |
|---|---|
| 71101111 | Platinum, unwrought, containing 99.0% or more |
| 71101119 | Other platinum, unwrought or in powder form |
| 71101121 | Platinum powder, containing 99.0% or more |
| 71101129 | Other platinum powder |
| 71101910 | Platinum in other forms, containing 99.0% or more |
| 71101990 | Other platinum in other forms |

### Reporting periods

The observations cover:
- September 2025 — Revised (R).
- September 2026 — Final (F).
- April–September 2025 — Revised (R).
- April–September 2026 — Final (F).

Reported physical quantities are retained in the source unit KGS.

### Data-quality controls

The Task 77 quality report passed all 9 structural and validation checks.

Important controls:
- Missing export results are not converted to zero.
- Uncertain export observations remain missing.
- Reporting status and source dates are retained.
- HS-code and trade-type combinations are checked for duplicates.
- Source-reported units are preserved.

### Limitation

TradeStat observations were manually transcribed from the portal by the user. They should not be described as independently revalidated live data.

---

## Task 78 — April 2026 Platinum HS-Code and Unit Transition Audit

### Objective

Examine changes in platinum-related import policy and identify possible HS-code or reporting-unit discontinuities around April 2026.

### Official policy evidence

DGFT Notification No. 03/2026-27 dated 2 April 2026 changed the import policy for the following codes:

- 71101119
- 71101129
- 71101990

The policy changed from Restricted to Free, subject to the stated condition that platinum alloys containing more than 1% gold by weight remain restricted.

Effective date: 2 April 2026.

Official notification:

https://content.dgft.gov.in/Website/dgftprod/4b3ce088-3baa-45ab-98e3-7e52f85c747b/Notification-chp-71-English.pdf

The notification does not establish the status of every other platinum-related code. Applicable schedule verification remains necessary.

### Portal observations

The six platinum trade codes were checked again for September and April–September periods.

The current observations use KG or KGS. These labels represent equivalent quantity units in the collected records, but they do not prove that the official tariff reporting unit remained unchanged throughout the historical period.

### Unresolved discrepancy

For HS code 71101129, April–September 2025 import quantity was recorded as:
- Task 77 observation: 170 kg.
- Task 78 portal observation: 107 kg.

Difference: 63 kg.

The discrepancy remains unresolved. Both observations must be retained in the audit trail until the correct portal result or revision history is established.

### Quality result

The Task 78 quality report passed 10 checks. These checks validate the recorded structure and audit controls; they do not independently resolve the discrepancy or establish complete historical tariff continuity.

---

## Task 79 — India versus Global Industry Comparison

### Objective

Compare available Indian gold demand evidence with global gold demand and identify where comparable Indian platinum sector data are unavailable.

### Gold demand comparison — 2025

| Category | India | Global |
|---|---:|---:|
| Jewellery demand | 430.5 tonnes | 1,542.3 tonnes |
| Bars and coins | 280.4 tonnes | 1,374.1 tonnes |

Source: World Gold Council, Gold Demand Trends — Full Year 2025.

### Platinum global sector evidence

The available WPIC evidence provides global five-year ranges for 2021–2025:

| Sector | Global range |
|---|---:|
| Automotive | 36–44% |
| Industrial | 23–35% |
| Jewellery | 24–30% |
| Investment | -8 to 14% |

These are global five-year ranges, not Indian industry shares. The investment range represents net investment behaviour and must not be interpreted as an ordinary positive market-share percentage.

### Conclusion

Comparable India-specific platinum sector demand percentages were not established in this task.

Import quantities cannot be treated as domestic consumption because imports, exports, inventories, recycling, fabrication and domestic production affect the relationship between trade and final demand.

### Quality result

The Task 79 quality report passed all 8 checks.

---

## Task 80 — India Gold Industry Demand and Usage Analysis

### Objective

Collect India-specific gold industry evidence and distinguish measured demand from recycling capability, trade data and qualitative applications.

### Key evidence

| Area | Evidence | Limitation |
|---|---|---|
| Jewellery | WGC reported 430.5 tonnes of Indian gold jewellery demand in 2025. | Annual jewellery demand |
| Investment | WGC reported 280.4 tonnes of Indian bar and coin demand in 2025. | Investment demand |
| Old-gold exchange | WGC India Focus Q1 2026 reported an estimated 40–60% share of retailer jewellery transactions involving old-gold exchange. | Not national recycling tonnage or a nationwide rate |
| E-waste recycling | CPCB framework identified 11 recyclers claiming gold recovery facilities. | Capability evidence, not actual annual recovery |
| Mining | IBM reported primary gold production of 1,603 kg in FY 2023–24. | Mine production, not total Indian supply |
| Recycling | WGC reported 31.2 tonnes of net gold recycling/scrap in Q1 2026. | Quarterly figure |
| Industrial demand | WGC reported 2 tonnes of industrial gold demand in Q1 2026. | Does not separately quantify electronics, medical or other uses |
| Imports | WGC reported 186 tonnes of net bullion imports in Q1 2026. | Not a full-year demand or import-dependence measure |

### Conclusion

Indian gold demand has substantial jewellery and investment components. Available industrial and recycling statistics do not consistently provide detailed end-use breakdowns.

The CPCB recycler count should not be converted into estimated gold recovery quantities without actual recovery data.

### Quality result

The Task 80 quality report passed all 8 checks.

---

## Task 81 — India Platinum Industry Demand and Usage Analysis

### Objective

Assess Indian platinum demand and industry applications while separating platinum-specific evidence from broader PGM statistics.

### Key evidence

| Area | Evidence | Limitation |
|---|---|---|
| Jewellery fabrication | PGI/GJEPC reported 280,000 ounces of Indian platinum jewellery fabrication in 2025, with 4% growth. | Retain the source-reported ounce unit; do not assume a different ounce convention |
| Retail sales | PGI reported 10–15% growth among its retail partners. | Partner-level evidence, not a nationwide market growth estimate |
| Platinum imports | IBM reported 5,318 kg for platinum powder, unwrought and other forms in FY 2023–24. | Commodity-category definition must be retained |
| Other PGMs | IBM reported 5,092 kg of other PGM imports. | Not platinum-only |
| Platinum-clad materials | IBM reported 9,315 kg in a separate platinum-clad base/precious-metal category. | Not pure platinum imports |
| Platinum powder | IBM reported 250 kg of platinum powder imports. | Relationship to the broader 5,318 kg category is not established |
| Mineral resources | Combined PGM resources were reported at 20.92 tonnes as of 1 April 2020. | Combined PGM figure, not platinum-only resources |
| Industrial applications | IBM identifies automotive catalysts, industrial, electronics and dental/medical applications for PGMs. | Qualitative application evidence; no India-specific platinum consumption split |
| Fuel-cell research | PIB/DST/ARCI reported platinum-based fuel-cell electrocatalyst research in 2022. | Research activity does not establish commercial platinum consumption |
| Recycling | CPCB guidance discusses recovery of platinum and precious metals from spent catalysts and chemical sludge. | Technical guidance, not measured recovery volume |

### Conclusion

Jewellery is an important Indian platinum demand area in the available evidence. However, a complete quantitative Indian platinum end-use breakdown is not established.

Combined PGM statistics must never be represented as platinum-only statistics. Import categories must also be checked for possible overlap before aggregation.

### Quality result

The Task 81 quality report passed all 11 checks.

---

## Task 82 — India Platinum Jewellery Trade and Domestic Market Analysis

### Objective

Analyse candidate platinum jewellery HS codes, collect import and export observations and calculate net trade quantities.

### Candidate jewellery HS-code register

| HS code | Commodity |
|---|---|
| 71131921 | Platinum jewellery, unstudded |
| 71131922 | Platinum jewellery, studded with pearls |
| 71131923 | Platinum jewellery, studded with diamonds of heading 7102 |
| 71131924 | Platinum jewellery, studded with diamonds of heading 7104 |
| 71131925 | Platinum jewellery, studded with other precious and semi-precious stones |
| 71131929 | Other category; portal description requires mapping confirmation |

The broader HS heading 711319 covers jewellery of precious metals other than silver. It should not automatically be treated as platinum-only without confirming the detailed tariff description.

### Domestic market evidence

PGI/GJEPC reported Indian platinum jewellery fabrication of 280,000 ounces in 2025, with 4% growth.

PGI also reported 10–15% growth among its retail partners. This is not a nationwide market measurement.

Fabrication, retail partner growth and official import/export quantities measure different activities. They must not be added together or treated as interchangeable measures of domestic consumer demand.

### Trade observations

TradeStat portal observations were manually transcribed for six candidate codes, covering six import and six export records.

All quantities are retained in KGS.

The reporting periods are September 2025 (R), September 2026 (F), April–September 2025 (R) and April–September 2026 (F).

### Aggregate trade quantities for the six selected codes

| Period | Imports (kg) | Exports (kg) | Net imports (kg) |
|---|---:|---:|---:|
| September 2025 | 27 | 155 | -128 |
| September 2026 | 50 | 159 | -109 |
| April–September 2025 | 165 | 1,002 | -837 |
| April–September 2026 | 3,540 | 892 | 2,648 |

Formula:

**Net imports = Imports − Exports**

### Important interpretation

The April–September 2026 net import total is strongly influenced by the 2,641 kg import observation under HS code 71131925.

The commodity description for HS code 71131929 is:

`OTHERS-OF-ARTCLS OF OTHR PRCS MTL W/N PLTD OR CLAD`

Its mapping to platinum jewellery requires confirmation. The code should remain flagged as a classification uncertainty.

For HS code 71131925 exports, September quantity changed from 5 kg in 2025 to 0 kg in 2026. The portal displayed 0% growth, but the calculated change is -100%. The discrepancy is preserved and flagged.

Where the comparison-year baseline is zero, percentage growth is undefined and must not be invented.

Negative net imports indicate that exports exceeded imports for the selected code and period. They do not mean negative domestic consumption.

### Scope limitations

- The six candidate codes do not necessarily represent the entire Indian platinum jewellery market.
- Classification uncertainty may affect aggregate totals.
- Trade quantities do not establish domestic sales or final consumption.
- Portal observations were user-transcribed and not independently revalidated.
- The 14 passing quality checks establish structural and arithmetic consistency, not source accuracy or classification certainty.

### Quality result

The Task 82 quality report passed all 14 structural and arithmetic checks. Source discrepancies and classification limitations remain explicitly documented.

---

## Cross-Task Research Standards and Interpretation Rules

The following standards apply to all GoldSense AI research and dashboard outputs.

### 1. Data provenance

Every material finding should retain:
- Source organisation and publication.
- Source URL.
- Publication or reporting date.
- Geographic scope.
- Measurement unit.
- Verification status.
- Known limitations and assumptions.

### 2. Evidence classification

Distinguish clearly between:
- Verified source-reported facts.
- User-transcribed official portal observations.
- Calculated values derived from recorded data.
- Estimates and model-derived values.
- Correlations and statistical associations.
- Hypotheses requiring further evidence.

### 3. Physical units

- Metal prices: Indian Rupees (₹), generally ₹/10g.
- Metal weights in industry and demand analysis: grams (g), with larger quantities expressed using clearly labelled kg or tonnes where appropriate.
- Imports and exports: retain official source-reported units such as KG/KGS.
- Never silently convert or aggregate different source units.
- Preserve original units and conversion details in audit records.

### 4. Analytical charts and tooltips

Use Plotly line charts wherever a time-series line chart is meaningful and not misleading.

Every applicable data point should display relevant date-specific hover information.

Price-chart tooltips must use exactly these four fields:

1. Date
2. Price (₹/10g)
3. Rate of Change (%)
4. Market Fluctuation

For a point without a verified explanation, use the exact value:

`Market Fluctuation`

Do not attribute price movements to festivals, weddings, interest-rate decisions, geopolitical events or currency changes solely because they occurred around the same date.

Non-price charts should display the relevant metric and its correct unit rather than forcing price-chart fields onto unrelated data.

### 5. Gold and platinum separation

Gold and platinum applications, supply chains, industry demand and trade classifications must be assessed independently.

Do not:
- Treat combined PGM data as platinum-only.
- Treat gold demand evidence as platinum demand evidence.
- Treat imports as domestic consumption.
- Treat jewellery fabrication as final consumer demand.
- Treat retail partner performance as nationwide market growth.

---

## Planned Next Workstream — State-wise Festival Calendar and Price Analysis

### Objective

Develop a source-verified Indian festival calendar and examine its timing alongside the existing gold and platinum price datasets.

### Research scope

Include only major festivals with meaningful, evidence-supported relevance to gold or platinum jewellery purchases.

Potential events include:
- Dhanteras and Diwali.
- Akshaya Tritiya.
- Ugadi/Gudi Padwa.
- Pongal/Makar Sankranti.
- Eid al-Fitr, where jewellery-sales relevance is supported.
- Eid al-Adha, only where evidence supports inclusion.
- Christmas, where evidence supports inclusion.
- Easter, only where evidence supports inclusion.
- Other major regional events when credible evidence establishes relevance.

Assess gold and platinum relevance independently. Do not assume that an event associated with gold buying necessarily drives platinum jewellery sales.

### State-wise calendar

Create a separate, source-verified calendar containing:
- Festival name.
- State or region.
- Year.
- Exact festival date.
- Source URL.
- Date-verification status.
- Relevant metal and evidence notes.

Include appropriate regional coverage, including Telangana, Andhra Pradesh, Karnataka, Tamil Nadu, Kerala, Maharashtra, Gujarat, West Bengal, Punjab, Uttar Pradesh, Rajasthan and Odisha, with additional states where research supports inclusion.

Lunar-calendar dates and regional observance differences must be verified for each year.

### Existing price data only

Use the existing 2019–2026 gold and platinum price datasets. Do not create or download another price dataset for this workstream.

The integrated monthly dataset contains 94 observations from January 2019 through October 2026.

Therefore:
- Monthly observations can be matched to the relevant festival month.
- Monthly data must not be presented as exact festival-day prices.
- Existing daily observations may be used only when they cover the exact festival date.
- Missing daily observations must remain missing rather than being estimated or fabricated.

### Analytical limitations

Analyse available before, during and after festival movements only where data coverage permits.

National price observations are not state-specific prices. A state festival calendar matched to national prices is a timing comparison, not proof of state-level demand or price causation.

Festival timing, correlation and price movement alone do not establish that a festival caused a market change.

### Dashboard design requirement

The festival analysis should use one shared Plotly graph area.

- Provide a state dropdown at the top-left.
- Selecting a state should update festival markers and the related analysis within the same graph.
- Allow Gold and Platinum selection within the same graph area.
- Do not create a separate graph for each state.
- Preserve date-specific hover details and the agreed four-field price tooltip.
- Display `Market Fluctuation` where no verified explanation exists.

---

## Task 83 — Integrated Documentation Update

**Status:** Documentation update in progress.

This addendum consolidates Tasks 76–82 and records the planned state-wise festival research and dashboard requirements.

Final documentation validation must confirm:
- Existing Tasks 73–75 content remains intact.
- Tasks 76–82 findings and limitations are included.
- Source references and reporting periods are preserved.
- Units and calculations are correctly described.
- Planned work is not represented as completed work.
- The document remains UTF-8 encoded and readable.

**End of addendum.**