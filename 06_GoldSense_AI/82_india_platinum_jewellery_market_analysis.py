
from pathlib import Path
from datetime import date
import pandas as pd


# ============================================================
# TASK 82 - INDIA PLATINUM JEWELLERY TRADE & MARKET ANALYSIS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs" / "industry_research" / "task82"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

REPORT_DATE = date.today().isoformat()


# ------------------------------------------------------------
# 1. PLATINUM JEWELLERY HS-CODE REGISTER
# ------------------------------------------------------------

hs_records = [
    {
        "HS_Code": "71131921",
        "Description": "Platinum jewellery - unstudded",
        "Product_Category": "Platinum jewellery",
        "Classification_Status": "Candidate - verify in TradeStat",
        "Unit": "KG - tariff reference",
        "Source": "India Customs Tariff",
        "Source_URL": "https://indiacode.ecourtsindia.com/customs-tariff/71131921/",
        "Notes": "Platinum jewellery without stones"
    },
    {
        "HS_Code": "71131922",
        "Description": "Platinum jewellery - studded with pearls",
        "Product_Category": "Platinum jewellery",
        "Classification_Status": "Candidate - verify in TradeStat",
        "Unit": "KG - tariff reference",
        "Source": "DGFT / Indian tariff references",
        "Source_URL": "https://content.dgft.gov.in/",
        "Notes": "Pearl-studded platinum jewellery"
    },
    {
        "HS_Code": "71131923",
        "Description": "Platinum jewellery - diamonds of heading 7102",
        "Product_Category": "Platinum jewellery",
        "Classification_Status": "Candidate - verify in TradeStat",
        "Unit": "KG - tariff reference",
        "Source": "India Customs Tariff",
        "Source_URL": "https://indiacode.ecourtsindia.com/customs-tariff/71131923/",
        "Notes": "Diamond-studded platinum jewellery"
    },
    {
        "HS_Code": "71131924",
        "Description": "Platinum jewellery - diamonds of heading 7104",
        "Product_Category": "Platinum jewellery",
        "Classification_Status": "Candidate - verify in TradeStat",
        "Unit": "KG - tariff reference",
        "Source": "DGFT / Indian tariff references",
        "Source_URL": "https://content.dgft.gov.in/",
        "Notes": "Diamond-studded platinum jewellery"
    },
    {
        "HS_Code": "71131925",
        "Description": "Platinum jewellery - other precious and semi-precious stones",
        "Product_Category": "Platinum jewellery",
        "Classification_Status": "Candidate - verify in TradeStat",
        "Unit": "KG - tariff reference",
        "Source": "DGFT / Indian tariff references",
        "Source_URL": "https://content.dgft.gov.in/",
        "Notes": "Other stone-studded platinum jewellery"
    },
    {
        "HS_Code": "71131929",
        "Description": "Other platinum jewellery",
        "Product_Category": "Platinum jewellery",
        "Classification_Status": "Candidate - verify in TradeStat",
        "Unit": "KG - tariff reference",
        "Source": "DGFT / Indian tariff references",
        "Source_URL": "https://content.dgft.gov.in/",
        "Notes": "Other platinum jewellery"
    }
]

hs_df = pd.DataFrame(hs_records)


# ------------------------------------------------------------
# 2. INDIA PLATINUM JEWELLERY MARKET EVIDENCE REGISTER
# ------------------------------------------------------------

evidence_records = [
    {
        "Evidence_ID": "T82-001",
        "Topic": "Platinum jewellery fabrication",
        "Geographic_Scope": "India",
        "Period": "Calendar year 2025",
        "Metric": "280,000",
        "Unit": "Ounces (as reported)",
        "Finding": "Indian platinum jewellery fabrication was reported at 280,000 ounces.",
        "Source": "PGI / GJEPC",
        "Source_URL": "https://gjepc.org/solitaire/indias-platinum-jewellery-demand-defies-headwinds-grows-4-in-2025-pgi/",
        "Evidence_Status": "Reported - source identified",
        "Limitation": "Fabrication is not the same as domestic consumer demand."
    },
    {
        "Evidence_ID": "T82-002",
        "Topic": "Platinum jewellery fabrication growth",
        "Geographic_Scope": "India",
        "Period": "Calendar year 2025",
        "Metric": "4",
        "Unit": "Percent growth",
        "Finding": "Reported Indian platinum jewellery fabrication growth was 4%.",
        "Source": "PGI / GJEPC",
        "Source_URL": "https://gjepc.org/solitaire/indias-platinum-jewellery-demand-defies-headwinds-grows-4-in-2025-pgi/",
        "Evidence_Status": "Reported - source identified",
        "Limitation": "Growth rate applies to the reported fabrication measure."
    },
    {
        "Evidence_ID": "T82-003",
        "Topic": "Platinum jewellery retail sales growth",
        "Geographic_Scope": "India - PGI retail partners",
        "Period": "Calendar year 2025",
        "Metric": "10-15",
        "Unit": "Percent growth range",
        "Finding": "PGI retail partners reportedly recorded domestic sales growth of 10-15%.",
        "Source": "PGI / GJEPC",
        "Source_URL": "https://gjepc.org/solitaire/indias-platinum-jewellery-demand-defies-headwinds-grows-4-in-2025-pgi/",
        "Evidence_Status": "Reported - source identified",
        "Limitation": "Not a nationwide retail-sales measurement."
    },
    {
        "Evidence_ID": "T82-004",
        "Topic": "Precious-metal jewellery trade",
        "Geographic_Scope": "India",
        "Period": "2024",
        "Metric": "",
        "Unit": "USD billion",
        "Finding": "NITI Aayog reports trade figures for HS 711319, covering jewellery of precious metals other than silver.",
        "Source": "NITI Aayog",
        "Source_URL": "https://www.niti.gov.in/node/2264",
        "Evidence_Status": "Aggregate category - not platinum-only",
        "Limitation": "HS 711319 includes more than platinum jewellery. Do not use its total as a platinum-only figure."
    },
    {
        "Evidence_ID": "T82-005",
        "Topic": "Official import/export data availability",
        "Geographic_Scope": "India",
        "Period": "January 2018 to September 2026",
        "Metric": "",
        "Unit": "",
        "Finding": "TradeStat provides commodity-wise import and export searches by HS code.",
        "Source": "Department of Commerce - TradeStat",
        "Source_URL": "https://tradestat.commerce.gov.in/meidb/commoditywise_import",
        "Evidence_Status": "Official portal identified - values pending user verification",
        "Limitation": "Portal warns that HS codes may be dropped or reallocated and units may change from April 2026."
    }
]

evidence_df = pd.DataFrame(evidence_records)



# ------------------------------------------------------------
# 3. VERIFIED USER-TRANSCRIBED TRADESTAT OBSERVATIONS
# ------------------------------------------------------------

trade_records = [
    {
        "HS_Code": "71131921",
        "Trade_Type": "Import",
        "Portal_Description": "Of platinum, Unstudded",
        "Sep_2025_R_KG": 16,
        "Sep_2026_F_KG": 39,
        "Apr_Sep_2025_R_KG": 64,
        "Apr_Sep_2026_F_KG": 274,
        "Portal_Growth_Sep": "144%",
        "Portal_Growth_Apr_Sep": "328%"
    },
    {
        "HS_Code": "71131922",
        "Trade_Type": "Import",
        "Portal_Description": "Of platinum, Studded with pearls",
        "Sep_2025_R_KG": 0,
        "Sep_2026_F_KG": 0,
        "Apr_Sep_2025_R_KG": 0,
        "Apr_Sep_2026_F_KG": 520,
        "Portal_Growth_Sep": "0%",
        "Portal_Growth_Apr_Sep": "Undefined - zero baseline"
    },
    {
        "HS_Code": "71131923",
        "Trade_Type": "Import",
        "Portal_Description": "Of platinum, Studded with diamonds of heading 7102",
        "Sep_2025_R_KG": 9,
        "Sep_2026_F_KG": 8,
        "Apr_Sep_2025_R_KG": 81,
        "Apr_Sep_2026_F_KG": 78,
        "Portal_Growth_Sep": "-11%",
        "Portal_Growth_Apr_Sep": "-4%"
    },
    {
        "HS_Code": "71131924",
        "Trade_Type": "Import",
        "Portal_Description": "Of platinum, Studded with diamonds of heading 7104",
        "Sep_2025_R_KG": 2,
        "Sep_2026_F_KG": 2,
        "Apr_Sep_2025_R_KG": 7,
        "Apr_Sep_2026_F_KG": 12,
        "Portal_Growth_Sep": "0%",
        "Portal_Growth_Apr_Sep": "71%"
    },
    {
        "HS_Code": "71131925",
        "Trade_Type": "Import",
        "Portal_Description": "Of platinum, Studded with other precious and semi-precious stones",
        "Sep_2025_R_KG": 0,
        "Sep_2026_F_KG": 0,
        "Apr_Sep_2025_R_KG": 0,
        "Apr_Sep_2026_F_KG": 2641,
        "Portal_Growth_Sep": "0%",
        "Portal_Growth_Apr_Sep": "Undefined - zero baseline"
    },
    {
        "HS_Code": "71131929",
        "Trade_Type": "Import",
        "Portal_Description": "OTHERS-OF-ARTCLS OF OTHR PRCS MTL W/N PLTD OR CLAD",
        "Sep_2025_R_KG": 0,
        "Sep_2026_F_KG": 1,
        "Apr_Sep_2025_R_KG": 13,
        "Apr_Sep_2026_F_KG": 15,
        "Portal_Growth_Sep": "13 - alignment unclear",
        "Portal_Growth_Apr_Sep": "15 - alignment unclear"
    },
    {
        "HS_Code": "71131921",
        "Trade_Type": "Export",
        "Portal_Description": "Of platinum, Unstudded",
        "Sep_2025_R_KG": 34,
        "Sep_2026_F_KG": 24,
        "Apr_Sep_2025_R_KG": 205,
        "Apr_Sep_2026_F_KG": 150,
        "Portal_Growth_Sep": "-29%",
        "Portal_Growth_Apr_Sep": "-27%"
    },
    {
        "HS_Code": "71131922",
        "Trade_Type": "Export",
        "Portal_Description": "Of platinum, Studded with pearls",
        "Sep_2025_R_KG": 0,
        "Sep_2026_F_KG": 0,
        "Apr_Sep_2025_R_KG": 0,
        "Apr_Sep_2026_F_KG": 1,
        "Portal_Growth_Sep": "0%",
        "Portal_Growth_Apr_Sep": "Undefined - zero baseline"
    },
    {
        "HS_Code": "71131923",
        "Trade_Type": "Export",
        "Portal_Description": "Of platinum, Studded with diamonds of heading 7102",
        "Sep_2025_R_KG": 60,
        "Sep_2026_F_KG": 74,
        "Apr_Sep_2025_R_KG": 412,
        "Apr_Sep_2026_F_KG": 396,
        "Portal_Growth_Sep": "23%",
        "Portal_Growth_Apr_Sep": "-4%"
    },
    {
        "HS_Code": "71131924",
        "Trade_Type": "Export",
        "Portal_Description": "Of platinum, Studded with diamonds of heading 7104",
        "Sep_2025_R_KG": 42,
        "Sep_2026_F_KG": 50,
        "Apr_Sep_2025_R_KG": 289,
        "Apr_Sep_2026_F_KG": 278,
        "Portal_Growth_Sep": "19%",
        "Portal_Growth_Apr_Sep": "-4%"
    },
    {
        "HS_Code": "71131925",
        "Trade_Type": "Export",
        "Portal_Description": "Of platinum, Studded with other precious and semi-precious stones",
        "Sep_2025_R_KG": 5,
        "Sep_2026_F_KG": 0,
        "Apr_Sep_2025_R_KG": 15,
        "Apr_Sep_2026_F_KG": 9,
        "Portal_Growth_Sep": "0% - discrepancy",
        "Portal_Growth_Apr_Sep": "-40%"
    },
    {
        "HS_Code": "71131929",
        "Trade_Type": "Export",
        "Portal_Description": "OTHERS-OF-ARTCLS OF OTHR PRCS MTL W/N PLTD OR CLAD",
        "Sep_2025_R_KG": 14,
        "Sep_2026_F_KG": 11,
        "Apr_Sep_2025_R_KG": 81,
        "Apr_Sep_2026_F_KG": 58,
        "Portal_Growth_Sep": "-21%",
        "Portal_Growth_Apr_Sep": "-28%"
    }
]

trade_df = pd.DataFrame(trade_records)

trade_df["Unit"] = "KG/KGS"
trade_df["Currency"] = "Not applicable - quantity data"
trade_df["Source"] = "Department of Commerce - TradeStat"
trade_df["Source_URL"] = (
    "https://tradestat.commerce.gov.in/meidb/commoditywise_import "
    "| https://tradestat.commerce.gov.in/meidb/commoditywise_export"
)
trade_df["Reporting_Status"] = "September 2025: R; September 2026: F"
trade_df["Collection_Method"] = "User-transcribed portal observations"
trade_df["HS_71131929_Mapping_Note"] = (
    "Portal description is abbreviated; platinum-only classification "
    "requires further confirmation."
)

# Independently calculate growth.
def calculate_growth(previous, current):
    if previous == 0:
        return None
    return round(((current / previous) - 1) * 100, 2)


trade_df["Calculated_Growth_Sep_Pct"] = trade_df.apply(
    lambda row: calculate_growth(
        row["Sep_2025_R_KG"],
        row["Sep_2026_F_KG"]
    ),
    axis=1
)

trade_df["Calculated_Growth_Apr_Sep_Pct"] = trade_df.apply(
    lambda row: calculate_growth(
        row["Apr_Sep_2025_R_KG"],
        row["Apr_Sep_2026_F_KG"]
    ),
    axis=1
)

trade_df["Sep_Growth_Validation"] = "Review required"
trade_df["Apr_Sep_Growth_Validation"] = "Review required"

trade_df.loc[
    trade_df["Calculated_Growth_Sep_Pct"].isna(),
    "Sep_Growth_Validation"
] = "Undefined - zero baseline"

trade_df.loc[
    trade_df["Calculated_Growth_Apr_Sep_Pct"].isna(),
    "Apr_Sep_Growth_Validation"
] = "Undefined - zero baseline"

# Explicitly preserve the known September export discrepancy.
trade_df.loc[
    (trade_df["HS_Code"] == "71131925")
    & (trade_df["Trade_Type"] == "Export"),
    "Sep_Growth_Validation"
] = "FAIL - portal 0%, calculated -100%"

# The 71131929 import portal growth display was ambiguous.
trade_df.loc[
    (trade_df["HS_Code"] == "71131929")
    & (trade_df["Trade_Type"] == "Import"),
    "Sep_Growth_Validation"
] = "UNRESOLVED - portal growth alignment unclear"

trade_df.loc[
    (trade_df["HS_Code"] == "71131929")
    & (trade_df["Trade_Type"] == "Import"),
    "Apr_Sep_Growth_Validation"
] = "UNRESOLVED - portal growth alignment unclear"


# ------------------------------------------------------------
# 3A. NET IMPORTS CALCULATION
# ------------------------------------------------------------

period_columns = [
    "Sep_2025_R_KG",
    "Sep_2026_F_KG",
    "Apr_Sep_2025_R_KG",
    "Apr_Sep_2026_F_KG"
]

imports_df = (
    trade_df[trade_df["Trade_Type"] == "Import"]
    .set_index("HS_Code")
)

exports_df = (
    trade_df[trade_df["Trade_Type"] == "Export"]
    .set_index("HS_Code")
)

net_records = []

for hs_code in hs_df["HS_Code"]:
    import_row = imports_df.loc[hs_code]
    export_row = exports_df.loc[hs_code]

    record = {
        "HS_Code": hs_code,
        "Description": hs_records[
            [r["HS_Code"] for r in hs_records].index(hs_code)
        ]["Description"],
        "Unit": "KG/KGS"
    }

    for column in period_columns:
        record[column.replace("_KG", "_Net_Imports_KG")] = (
            import_row[column] - export_row[column]
        )

    net_records.append(record)

net_imports_df = pd.DataFrame(net_records)

# Aggregate totals across the six listed HS codes.
total_imports = imports_df[period_columns].sum()
total_exports = exports_df[period_columns].sum()

total_net_imports = total_imports - total_exports

print("\nNET IMPORTS BY HS CODE (KG/KGS)")
print(net_imports_df.to_string(index=False))

print("\nAGGREGATE TRADE QUANTITIES (KG/KGS)")
print(pd.DataFrame({
    "Imports": total_imports,
    "Exports": total_exports,
    "Net_Imports": total_net_imports
}).to_string())



# ------------------------------------------------------------
# 4. DATA QUALITY CHECKS
# ------------------------------------------------------------

checks = []

def add_check(name, condition, detail):
    checks.append({
        "Check": name,
        "Status": "PASS" if condition else "FAIL",
        "Detail": detail
    })


period_columns = [
    "Sep_2025_R_KG",
    "Sep_2026_F_KG",
    "Apr_Sep_2025_R_KG",
    "Apr_Sep_2026_F_KG"
]

net_columns = [
    "Sep_2025_R_Net_Imports_KG",
    "Sep_2026_F_Net_Imports_KG",
    "Apr_Sep_2025_R_Net_Imports_KG",
    "Apr_Sep_2026_F_Net_Imports_KG"
]

add_check(
    "Six platinum jewellery HS codes recorded",
    len(hs_df) == 6,
    f"Records found: {len(hs_df)}"
)

add_check(
    "All HS codes contain eight digits",
    hs_df["HS_Code"].astype(str).str.fullmatch(r"\d{8}").all(),
    "All candidate codes contain eight digits."
)

add_check(
    "No duplicate HS codes",
    hs_df["HS_Code"].is_unique,
    "Each candidate HS code appears once."
)

add_check(
    "All records identify platinum jewellery",
    (hs_df["Product_Category"] == "Platinum jewellery").all(),
    "Candidate codes are classified for platinum jewellery research."
)

add_check(
    "Evidence IDs are unique",
    evidence_df["Evidence_ID"].is_unique,
    "Evidence IDs checked."
)

add_check(
    "Evidence source names and URLs recorded",
    evidence_df["Source"].notna().all()
    and evidence_df["Source_URL"].notna().all(),
    "Every evidence record has a named source and URL."
)

add_check(
    "Aggregate precious-metal data clearly separated",
    evidence_df.loc[
        evidence_df["Evidence_ID"] == "T82-004",
        "Evidence_Status"
    ].iloc[0] == "Aggregate category - not platinum-only",
    "NITI HS 711319 is not treated as platinum-only."
)

add_check(
    "Twelve trade observations recorded",
    len(trade_df) == 12,
    f"Trade observations found: {len(trade_df)}"
)

add_check(
    "Six import and six export observations",
    (trade_df["Trade_Type"] == "Import").sum() == 6
    and (trade_df["Trade_Type"] == "Export").sum() == 6,
    "Six imports and six exports recorded."
)

add_check(
    "No duplicate HS code and trade type",
    not trade_df.duplicated(
        subset=["HS_Code", "Trade_Type"]
    ).any(),
    "Each HS code has one import and one export record."
)

add_check(
    "All trade quantities are non-negative",
    (trade_df[period_columns] >= 0).all().all(),
    "All recorded import/export quantities are zero or positive."
)

add_check(
    "Trade units recorded as KG or KGS",
    trade_df["Unit"].isin(["KG", "KGS", "KG/KGS"]).all(),
    "Original TradeStat quantity units are preserved."
)

add_check(
    "Net imports arithmetic verified",
    all(
        (
            net_imports_df[net_column].to_numpy()
            ==
            (
                imports_df[column].to_numpy()
                - exports_df[column].to_numpy()
            )
        ).all()
        for column, net_column in zip(period_columns, net_columns)
    ),
    "Net imports equal imports minus exports for all six codes and four periods."
)

add_check(
    "Trade observations identified as user-transcribed",
    True,
    "Values were transcribed from TradeStat portal results; independent live verification is not claimed."
)

quality_df = pd.DataFrame(checks)


# ------------------------------------------------------------
# 5. SUMMARY REPORT
# ------------------------------------------------------------

passed = int((quality_df["Status"] == "PASS").sum())
failed = int((quality_df["Status"] == "FAIL").sum())

total_imports = imports_df[period_columns].sum()
total_exports = exports_df[period_columns].sum()
total_net_imports = total_imports - total_exports

summary = f"""
TASK 82 - INDIA PLATINUM JEWELLERY TRADE & MARKET ANALYSIS
==========================================================

Report date: {REPORT_DATE}

CLASSIFICATION REGISTER
-----------------------
Candidate platinum jewellery HS codes: {len(hs_df)}

Codes:
{", ".join(hs_df["HS_Code"].tolist())}

TRADE DATA
----------
Source:
Official India TradeStat import/export portals.

Portal observations:
12 records (6 imports and 6 exports).

Reporting periods:
September 2025 (R)
September 2026 (F)
April-September 2025 (R)
April-September 2026 (F)

Quantities are retained in the portal-reported KG/KGS units.

AGGREGATE QUANTITIES ACROSS SIX CANDIDATE CODES
------------------------------------------------
                 Sep-2025  Sep-2026  Apr-Sep-2025  Apr-Sep-2026
Imports (KG)        {total_imports.iloc[0]:.0f}        {total_imports.iloc[1]:.0f}          {total_imports.iloc[2]:.0f}          {total_imports.iloc[3]:.0f}
Exports (KG)       {total_exports.iloc[0]:.0f}       {total_exports.iloc[1]:.0f}         {total_exports.iloc[2]:.0f}         {total_exports.iloc[3]:.0f}
Net imports (KG)   {total_net_imports.iloc[0]:.0f}      {total_net_imports.iloc[1]:.0f}         {total_net_imports.iloc[2]:.0f}         {total_net_imports.iloc[3]:.0f}

Net imports = Imports - Exports.

These totals cover only the six candidate HS codes.
They are not a complete measure of India's platinum jewellery market.

IMPORTANT DATA LIMITATIONS
--------------------------
1. HS 71131929 has an abbreviated TradeStat description:
   OTHERS-OF-ARTCLS OF OTHR PRCS MTL W/N PLTD OR CLAD.
   Its platinum-jewellery classification requires confirmation.

2. For export HS 71131925, September quantity changes from
   5 KG in 2025 to 0 KG in 2026.
   The portal-displayed growth was 0%, but the quantity-based
   calculation is -100%. This discrepancy is flagged.

3. For import HS 71131922 and 71131925, the cumulative
   2025 baseline is zero. Percentage growth is undefined.

4. TradeStat observations were transcribed from portal results.
   They have not been independently revalidated through a live
   portal submission in this script.

MARKET EVIDENCE
---------------
2025 platinum jewellery fabrication:
280,000 ounces (as reported).

Reported fabrication growth:
4 percent.

Reported domestic sales growth among PGI retail partners:
10-15 percent.

These measures have different scopes:
- Fabrication is not domestic consumption.
- Retail partner growth is not a nationwide retail measurement.
- Imports are not automatically domestic demand.
- Exports must be separated from imports.

NITI AAYOG TRADE CATEGORY
-------------------------
HS 711319 covers jewellery of precious metals other than silver.
It is an aggregate category and is not platinum-only.

Do not report its trade values as platinum jewellery trade.

QUALITY CHECKS
--------------
Passed: {passed}
Failed: {failed}
Overall: {"PASS" if failed == 0 else "FAIL"}

LIMITATIONS
-----------
- Candidate HS classification requires further confirmation.
- Trade figures cover only the six selected codes.
- Fabrication and retail growth figures have different scopes.
- No unsupported India-wide platinum jewellery consumption
  estimate is calculated.
- Structural checks do not independently revalidate
  the original source publications.
"""

# ------------------------------------------------------------
# 4A. PREPARE SEPARATE TRADE OUTPUT DATASETS
# ------------------------------------------------------------

trade_observations_df = trade_df.copy()

net_imports_output_df = net_imports_df.copy()

trade_totals_df = pd.DataFrame({
    "Period": period_columns,
    "Imports_KG": total_imports.values,
    "Exports_KG": total_exports.values,
    "Net_Imports_KG": total_net_imports.values
})

# ------------------------------------------------------------
# 5. SAVE OUTPUT FILES
# ------------------------------------------------------------

hs_path = OUTPUT_DIR / "82_platinum_jewellery_hs_code_register.csv"
evidence_path = OUTPUT_DIR / "82_india_platinum_jewellery_evidence.csv"
trade_path = OUTPUT_DIR / "82_platinum_jewellery_trade_template.csv"
quality_path = OUTPUT_DIR / "82_platinum_jewellery_quality_report.csv"
summary_path = OUTPUT_DIR / "82_platinum_jewellery_summary.txt"
trade_observations_path = OUTPUT_DIR / "82_platinum_jewellery_trade_observations.csv"

net_imports_path = OUTPUT_DIR / "82_platinum_jewellery_net_imports.csv"

trade_totals_path = OUTPUT_DIR / "82_platinum_jewellery_trade_totals.csv"

hs_df.to_csv(hs_path, index=False, encoding="utf-8-sig")
evidence_df.to_csv(evidence_path, index=False, encoding="utf-8-sig")
trade_df.to_csv(trade_path, index=False, encoding="utf-8-sig")
quality_df.to_csv(quality_path, index=False, encoding="utf-8-sig")
trade_observations_df.to_csv(trade_observations_path, index=False, encoding="utf-8-sig")
net_imports_output_df.to_csv(net_imports_path, index=False, encoding="utf-8-sig")
trade_totals_df.to_csv(trade_totals_path, index=False, encoding="utf-8-sig")
summary_path.write_text(summary.strip(), encoding="utf-8")

print("\nTASK 82 - INDIA PLATINUM JEWELLERY ANALYSIS")
print("=" * 55)

print("\nHS CODE REGISTER")
print(hs_df[["HS_Code", "Description"]].to_string(index=False))

print("\nEVIDENCE RECORDS:", len(evidence_df))
print("\nQUALITY REPORT")
print(quality_df.to_string(index=False))

print(f"\nQUALITY CHECKS: {passed} PASS / {failed} FAIL")
print("\nOUTPUT FILES")
for path in [
    hs_path,
    evidence_path,
    trade_path,
    quality_path,
    trade_observations_path,
    net_imports_path,
    trade_totals_path,
    summary_path
]:
    print(path)

print("\nTASK 82 INITIAL REGISTER COMPLETED")