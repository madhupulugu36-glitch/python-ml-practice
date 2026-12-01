
from pathlib import Path
import pandas as pd

# ============================================================
# TASK 80 - INDIA GOLD INDUSTRY DEMAND & USAGE ANALYSIS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs" / "industry_research" / "task80"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

REPORT_DATE = "2026-12-01"

records = [
    {
        "Evidence_ID": "T80-001",
        "Source": "World Gold Council",
        "Publication": "Gold Demand Trends Full Year 2025 - Jewellery",
        "Publication_Date": "2026-01-29",
        "Evidence_URL": "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2025/jewellery",
        "Metal": "Gold",
        "Geographic_Scope": "India",
        "Industry": "Jewellery",
        "Measure": "Consumer jewellery demand",
        "Period": "Calendar year 2025",
        "Value": 430.5,
        "Unit": "tonnes",
        "Evidence_Status": "Verified - India-specific published figure",
        "Limitations": "Consumer demand is not the same as jewellery manufacturing output or exports."
    },
    
    {
        "Evidence_ID": "T80-008",
        "Source": "World Gold Council",
        "Publication": "Gold Demand Trends India Focus Q1 2026",
        "Publication_Date": "2026-04-29",
        "Evidence_URL": "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-india-focus-q1-2026",
        "Metal": "Gold",
        "Geographic_Scope": "India",
        "Industry": "Gold recycling",
        "Measure": "Net recycling - scrap supply",
        "Period": "Q1 2026",
        "Value": 31.2,
        "Unit": "tonnes",
        "Evidence_Status": "Verified - India-specific quarterly published figure",
        "Limitations": "Quarterly scrap supply, not annual recycling or old-gold exchange volume."
    },
    {
        "Evidence_ID": "T80-009",
        "Source": "World Gold Council",
        "Publication": "Gold Demand Trends India Focus Q1 2026",
        "Publication_Date": "2026-04-29",
        "Evidence_URL": "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-india-focus-q1-2026",
        "Metal": "Gold",
        "Geographic_Scope": "India",
        "Industry": "Industrial applications",
        "Measure": "Total industrial gold demand",
        "Period": "Q1 2026",
        "Value": 2,
        "Unit": "tonnes",
        "Evidence_Status": "Verified - India-specific quarterly published figure",
        "Limitations": "Broad industrial category; does not separately quantify electronics, medical or dental demand."
    },
    {
        "Evidence_ID": "T80-010",
        "Source": "World Gold Council",
        "Publication": "Gold Demand Trends India Focus Q1 2026",
        "Publication_Date": "2026-04-29",
        "Evidence_URL": "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-india-focus-q1-2026",
        "Metal": "Gold",
        "Geographic_Scope": "India",
        "Industry": "Bullion supply and imports",
        "Measure": "Net bullion imports",
        "Period": "Q1 2026",
        "Value": 186,
        "Unit": "tonnes",
        "Evidence_Status": "Verified - India-specific quarterly published figure",
        "Limitations": "Net bullion imports are not total gold demand or a complete annual import-dependence measure."
    },

    {
        "Evidence_ID": "T80-002",
        "Source": "World Gold Council",
        "Publication": "Gold Demand Trends Full Year 2025 - Investment",
        "Publication_Date": "2026-01-29",
        "Evidence_URL": "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2025/investment",
        "Metal": "Gold",
        "Geographic_Scope": "India",
        "Industry": "Investment",
        "Measure": "Bars and coins demand",
        "Period": "Calendar year 2025",
        "Value": 280.4,
        "Unit": "tonnes",
        "Evidence_Status": "Verified - India-specific published figure",
        "Limitations": "Bars and coins are not equivalent to total private gold holdings or all investment products."
    },
    {
        "Evidence_ID": "T80-003",
        "Source": "World Gold Council",
        "Publication": "Gold Demand Trends India Focus Q1 2026",
        "Publication_Date": "2026",
        "Evidence_URL": "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-india-focus-q1-2026",
        "Metal": "Gold",
        "Geographic_Scope": "India",
        "Industry": "Jewellery recycling and exchange",
        "Measure": "Retailer transactions involving old-gold exchange",
        "Period": "Q1 2026",
        "Value": None,
        "Unit": "40-60% of jewellery transactions (reported range)",
        "Evidence_Status": "Published qualitative/range evidence - numeric field intentionally blank",
        "Limitations": "Transaction share is not a gold recycling tonnage or national recycling rate."
    },
    {
        "Evidence_ID": "T80-004",
        "Source": "Central Pollution Control Board",
        "Publication": "Framework for Generation of EPR Certificate under E-Waste Management Rules, 2022",
        "Publication_Date": "2023",
        "Evidence_URL": "https://cpcb.nic.in/openpdffile.php?id=TGF0ZXN0RmlsZS8zOTBfMTY5NTM1ODM1OF9tZWRpYXBob3RvMjA2MzgucGRm",
        "Metal": "Gold",
        "Geographic_Scope": "India",
        "Industry": "E-waste recycling",
        "Measure": "Recyclers claiming facilities for gold recovery",
        "Period": "CPCB framework publication",
        "Value": 11,
        "Unit": "recyclers",
        "Evidence_Status": "Official capability evidence",
        "Limitations": "Number of recyclers claiming facilities does not establish actual annual gold recovery or operational output."
    },
    {
        "Evidence_ID": "T80-005",
        "Source": "Gems and Jewellery Export Promotion Council",
        "Publication": "Statistics and Trade Research",
        "Publication_Date": "Accessed 2026-12-01",
        "Evidence_URL": "https://www.gjepc.org/statistics.php",
        "Metal": "Gold and other gems and jewellery",
        "Geographic_Scope": "India",
        "Industry": "Jewellery trade",
        "Measure": "Availability of commodity-wise import and export statistics",
        "Period": "Monthly and periodic reports",
        "Value": None,
        "Unit": "Source availability - no quantity entered",
        "Evidence_Status": "Official statistical source identified",
        "Limitations": "Aggregate gems and jewellery trade figures are not gold-only demand. Gold-specific commodity data must be extracted separately."
    },
    {
        "Evidence_ID": "T80-006",
        "Source": "Indian Bureau of Mines",
        "Publication": "Indian Minerals Yearbook 2024 - Gold",
        "Publication_Date": "2026-01",
        "Evidence_URL": "https://ibm.gov.in/writereaddata/files/17690756386971f3b675b8aFINAL_IMYB2024_as_on_21.01.2026.pdf",
        "Metal": "Gold",
        "Geographic_Scope": "India",
        "Industry": "Mining and bullion supply",
        "Measure": "Primary gold production",
        "Period": "Financial year 2023-24",
        "Value": 1603,
        "Unit": "kg",
        "Evidence_Status": "Previously verified in Task 66 - reused reference",
        "Limitations": "Primary mine production is distinct from total bullion production and secondary recovery."
    },
    {
        "Evidence_ID": "T80-007",
        "Source": "Indian Bureau of Mines",
        "Publication": "Indian Minerals Yearbook 2024 - Gold",
        "Publication_Date": "2026-01",
        "Evidence_URL": "https://ibm.gov.in/writereaddata/files/17690756386971f3b675b8aFINAL_IMYB2024_as_on_21.01.2026.pdf",
        "Metal": "Gold",
        "Geographic_Scope": "India",
        "Industry": "Bullion supply",
        "Measure": "Total gold bullion production",
        "Period": "Financial year 2023-24",
        "Value": 16639,
        "Unit": "kg",
        "Evidence_Status": "Previously verified in Task 66 - reused reference",
        "Limitations": "Includes primary and secondary forms. It is not equivalent to mine production or domestic consumption."
    }
]

df = pd.DataFrame(records)

# Evidence quality checks
checks = []

def add_check(name, passed, detail):
    checks.append({
        "Check": name,
        "Status": "PASS" if passed else "FAIL",
        "Details": detail
    })

add_check(
    "Evidence IDs unique",
    df["Evidence_ID"].is_unique,
    f"Records={len(df)}, unique IDs={df['Evidence_ID'].nunique()}"
)

add_check(
    "All sources recorded",
    df["Source"].notna().all() and (df["Source"].str.strip() != "").all(),
    "Every evidence record has a source."
)

add_check(
    "All URLs recorded",
    df["Evidence_URL"].notna().all() and df["Evidence_URL"].str.startswith("https://").all(),
    "Every evidence record has an HTTPS source URL."
)

add_check(
    "India-specific geographic scope",
    df["Geographic_Scope"].str.contains("India", case=False).all(),
    "All records explicitly identify India."
)

add_check(
    "No unsupported values inserted",
    df.loc[df["Evidence_ID"].isin(["T80-003", "T80-005"]), "Value"].isna().all(),
    "Old-gold transaction share and GJEPC source availability are not converted into tonnage."
)

add_check(
    "IBM measures separated",
    df.loc[df["Evidence_ID"] == "T80-006", "Value"].iloc[0]
    != df.loc[df["Evidence_ID"] == "T80-007", "Value"].iloc[0],
    "Primary production and total bullion production remain separate measures."
)

add_check(
    "Limitations recorded",
    df["Limitations"].notna().all() and (df["Limitations"].str.strip() != "").all(),
    "Every record contains an interpretation limitation."
)

add_check(
    "No platinum evidence misclassified",
    (df["Metal"] != "Platinum").all(),
    "This task contains India-specific gold evidence only."
)

quality_df = pd.DataFrame(checks)

# Save outputs
evidence_path = OUTPUT_DIR / "80_india_gold_evidence_register.csv"
quality_path = OUTPUT_DIR / "80_india_gold_evidence_quality_report.csv"
summary_path = OUTPUT_DIR / "80_india_gold_evidence_summary.txt"

df.to_csv(evidence_path, index=False, encoding="utf-8-sig")
quality_df.to_csv(quality_path, index=False, encoding="utf-8-sig")


summary = f"""
TASK 80 - INDIA GOLD INDUSTRY DEMAND & USAGE ANALYSIS
====================================================
Report date: {REPORT_DATE}

EVIDENCE REGISTER
-----------------
Total records: {len(df)}
India-specific gold records: {len(df)}
Numeric values recorded: {df['Value'].notna().sum()}
Records with no numeric value: {df['Value'].isna().sum()}

IMPORTANT VERIFIED FINDINGS
---------------------------
India gold jewellery demand, CY2025: 430.5 tonnes
India gold bars and coins demand, CY2025: 280.4 tonnes

Q1 2026 INDIA FINDINGS
----------------------
Net gold recycling (scrap supply): 31.2 tonnes
Industrial gold demand: 2 tonnes
Net bullion imports: 186 tonnes
Old-gold exchange: 40-60% of retailer jewellery transactions
CPCB recyclers claiming gold recovery facilities: 11

DOMESTIC PRODUCTION - FY2023-24
-------------------------------
IBM primary gold production: 1,603 kg
IBM total gold bullion production: 16,639 kg

INTERPRETATION RULES
--------------------
1. Jewellery demand is not manufacturing output.
2. Bars and coins demand is not total private gold holdings.
3. Old-gold exchange transaction share is not recycling tonnage.
4. Q1 recycling supply is not an annual recycling estimate.
5. Recycler capability is not actual recovered gold quantity.
6. Industrial demand does not separately quantify electronics or medical use.
7. Primary mine production differs from total bullion production.
8. Bullion production is not domestic consumption.
9. Net bullion imports are not a complete annual import-dependence measure.
10. Aggregate gems and jewellery trade is not gold-only trade.
11. No unsupported India-specific electronics or medical demand quantity
    is included.

QUALITY CHECKS
--------------
Passed: {(quality_df['Status'] == 'PASS').sum()}
Failed: {(quality_df['Status'] == 'FAIL').sum()}

India-specific electronics-only and medical-only gold demand:
NOT ESTABLISHED in this evidence register.

Annual gold recycling tonnage:
NOT ESTABLISHED. Q1 2026 net recycling supply is documented separately.

Annual India gold import dependence:
NOT ESTABLISHED. Requires a full validated supply-demand reconciliation.
"""

summary_path.write_text(summary.strip() + "\n", encoding="utf-8")

summary_path.write_text(summary.strip() + "\n", encoding="utf-8")

print("\nTASK 80 - INDIA GOLD INDUSTRY DEMAND & USAGE ANALYSIS")
print("=" * 58)
print(df[["Evidence_ID", "Industry", "Measure", "Value", "Unit"]].to_string(index=False))
print("\nQUALITY REPORT")
print(quality_df.to_string(index=False))
print(f"\nPASS: {(quality_df['Status'] == 'PASS').sum()}")
print(f"FAIL: {(quality_df['Status'] == 'FAIL').sum()}")
print("\nOUTPUT FILES")
print(evidence_path)
print(quality_path)
print(summary_path)