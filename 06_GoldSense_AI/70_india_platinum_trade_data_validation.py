
from pathlib import Path
import pandas as pd

# ============================================================
# TASK 77 - INDIA PLATINUM TRADE DATA VALIDATION
# ============================================================

REPORT_DATE = "2026-12-01"
SOURCE = "Department of Commerce - TradeStat"
SOURCE_URL = "https://tradestat.commerce.gov.in/meidb/"

OUTPUT_DIR = Path("outputs/industry_research")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------------------
# Platinum-specific HS code trade records
# Values are in kilograms (KGS).
# None means unavailable / unclear, NOT zero.
# ------------------------------------------------------------

records = [
    {
        "HS_Code": "71101111",
        "Trade_Type": "Imports",
        "Sep_2025_KG": 111,
        "Sep_2026_KG": 44,
        "Apr_Sep_2025_KG": 798,
        "Apr_Sep_2026_KG": 274,
        "Validation_Notes": "Confirmed from user-provided TradeStat result",
    },
    {
        "HS_Code": "71101111",
        "Trade_Type": "Exports",
        "Sep_2025_KG": 0,
        "Sep_2026_KG": 0,
        "Apr_Sep_2025_KG": 93,
        "Apr_Sep_2026_KG": 41,
        "Validation_Notes": "Confirmed from user-provided TradeStat result",
    },
    {
        "HS_Code": "71101119",
        "Trade_Type": "Imports",
        "Sep_2025_KG": 17,
        "Sep_2026_KG": 1,
        "Apr_Sep_2025_KG": 2067,
        "Apr_Sep_2026_KG": 62,
        "Validation_Notes": "Confirmed from user-provided TradeStat result",
    },
    {
        "HS_Code": "71101119",
        "Trade_Type": "Exports",
        "Sep_2025_KG": 7,
        "Sep_2026_KG": None,
        "Apr_Sep_2025_KG": 30,
        "Apr_Sep_2026_KG": 105,
        "Validation_Notes": (
            "September 2026 quantity unclear; "
            "reported growth -22%; verify"
        ),
    },
    {
        "HS_Code": "71101121",
        "Trade_Type": "Imports",
        "Sep_2025_KG": 0,
        "Sep_2026_KG": 255,
        "Apr_Sep_2025_KG": 100,
        "Apr_Sep_2026_KG": 1293,
        "Validation_Notes": "Confirmed after user correction",
    },
    {
        "HS_Code": "71101121",
        "Trade_Type": "Exports",
        "Sep_2025_KG": 150,
        "Sep_2026_KG": None,
        "Apr_Sep_2025_KG": 150,
        "Apr_Sep_2026_KG": 83,
        "Validation_Notes": (
            "September 2026 quantity unclear; "
            "verify original portal table"
        ),
    },
    {
        "HS_Code": "71101129",
        "Trade_Type": "Imports",
        "Sep_2025_KG": 0,
        "Sep_2026_KG": 0,
        "Apr_Sep_2025_KG": 170,
        "Apr_Sep_2026_KG": 0,
        "Validation_Notes": "Confirmed after user correction",
    },
    {
        "HS_Code": "71101129",
        "Trade_Type": "Exports",
        "Sep_2025_KG": None,
        "Sep_2026_KG": None,
        "Apr_Sep_2025_KG": None,
        "Apr_Sep_2026_KG": None,
        "Validation_Notes": (
            "No results returned by TradeStat; "
            "not treated as zero"
        ),
    },
    {
        "HS_Code": "71101910",
        "Trade_Type": "Imports",
        "Sep_2025_KG": 19,
        "Sep_2026_KG": 72,
        "Apr_Sep_2025_KG": 159,
        "Apr_Sep_2026_KG": 169,
        "Validation_Notes": "Confirmed from user-provided TradeStat result",
    },
    {
        "HS_Code": "71101910",
        "Trade_Type": "Exports",
        "Sep_2025_KG": 0,
        "Sep_2026_KG": 0,
        "Apr_Sep_2025_KG": 390,
        "Apr_Sep_2026_KG": 6,
        "Validation_Notes": "Confirmed from user-provided TradeStat result",
    },
    {
        "HS_Code": "71101990",
        "Trade_Type": "Imports",
        "Sep_2025_KG": 16,
        "Sep_2026_KG": 163,
        "Apr_Sep_2025_KG": 225,
        "Apr_Sep_2026_KG": 288,
        "Validation_Notes": "Confirmed from user-provided TradeStat result",
    },
    {
        "HS_Code": "71101990",
        "Trade_Type": "Exports",
        "Sep_2025_KG": 6,
        "Sep_2026_KG": 12,
        "Apr_Sep_2025_KG": 120,
        "Apr_Sep_2026_KG": 76,
        "Validation_Notes": "Confirmed from user-provided TradeStat result",
    },
]

columns = [
    "HS_Code",
    "Trade_Type",
    "Sep_2025_KG",
    "Sep_2026_KG",
    "Apr_Sep_2025_KG",
    "Apr_Sep_2026_KG",
    "Validation_Notes",
]

df = pd.DataFrame(records, columns=columns)

df["Report_Date"] = REPORT_DATE
df["Unit"] = "KGS"
df["2025_Status"] = "Revised Final"
df["2026_Status"] = "Final"
df["Source"] = SOURCE
df["Source_URL"] = SOURCE_URL

# ------------------------------------------------------------
# Calculate net imports only when both quantities are present.
# Net imports = Imports - Exports.
# ------------------------------------------------------------

net_records = []

periods = [
    ("Sep_2025_KG", "Net_Imports_Sep_2025_KG"),
    ("Sep_2026_KG", "Net_Imports_Sep_2026_KG"),
    ("Apr_Sep_2025_KG", "Net_Imports_Apr_Sep_2025_KG"),
    ("Apr_Sep_2026_KG", "Net_Imports_Apr_Sep_2026_KG"),
]

for code in df["HS_Code"].unique():

    code_data = df[df["HS_Code"] == code]

    imp = code_data[code_data["Trade_Type"] == "Imports"]
    exp = code_data[code_data["Trade_Type"] == "Exports"]

    if imp.empty or exp.empty:
        continue

    imp = imp.iloc[0]
    exp = exp.iloc[0]

    export_values = exp[
        [period[0] for period in periods]
    ]

    if export_values.isna().all():
        calculation_status = "Pending - no export results"
    elif export_values.isna().any():
        calculation_status = (
            "Partially calculated - export data incomplete"
        )
    else:
        calculation_status = "Calculated - all periods available"

    row = {
        "HS_Code": code,
        "Net_Imports_Sep_2025_KG": None,
        "Net_Imports_Sep_2026_KG": None,
        "Net_Imports_Apr_Sep_2025_KG": None,
        "Net_Imports_Apr_Sep_2026_KG": None,
        "Calculation_Status": calculation_status,
    }

    for import_col, output_col in periods:

        import_value = imp[import_col]
        export_value = exp[import_col]

        if pd.notna(import_value) and pd.notna(export_value):
            row[output_col] = import_value - export_value

    net_records.append(row)

net_df = pd.DataFrame(net_records)

# ------------------------------------------------------------
# Quality checks
# ------------------------------------------------------------

checks = []

def add_check(name, condition):
    checks.append({
        "Check": name,
        "Status": "PASS" if condition else "FAIL",
    })


expected_codes = {
    "71101111",
    "71101119",
    "71101121",
    "71101129",
    "71101910",
    "71101990",
}

add_check(
    "Expected six platinum HS codes",
    set(df["HS_Code"].unique()) == expected_codes,
)

add_check(
    "Expected twelve trade records",
    len(df) == 12,
)

add_check(
    "No duplicate HS code and trade type",
    not df.duplicated(["HS_Code", "Trade_Type"]).any(),
)

add_check(
    "All units are KGS",
    (df["Unit"] == "KGS").all(),
)

add_check(
    "2025 reporting status recorded",
    (df["2025_Status"] == "Revised Final").all(),
)

add_check(
    "2026 reporting status recorded",
    (df["2026_Status"] == "Final").all(),
)

no_result_export = df[
    (df["HS_Code"] == "71101129")
    & (df["Trade_Type"] == "Exports")
]

add_check(
    "No-result export not converted to zero",
    len(no_result_export) == 1
    and no_result_export[
        ["Sep_2025_KG", "Sep_2026_KG",
         "Apr_Sep_2025_KG", "Apr_Sep_2026_KG"]
    ].isna().all(axis=None),
)

uncertain_exports = df[
    (df["HS_Code"].isin(["71101119", "71101121"]))
    & (df["Trade_Type"] == "Exports")
]

add_check(
    "Uncertain export values preserved as missing",
    uncertain_exports["Sep_2026_KG"].isna().all(),
)

add_check(
    "Source and report date recorded",
    (df["Report_Date"] == REPORT_DATE).all()
    and (df["Source"] == SOURCE).all(),
)

quality_df = pd.DataFrame(checks)

# ------------------------------------------------------------
# Save output files
# ------------------------------------------------------------

registry_path = OUTPUT_DIR / "70_india_platinum_trade_registry.csv"
net_path = OUTPUT_DIR / "70_india_platinum_net_imports.csv"
quality_path = OUTPUT_DIR / "70_india_platinum_trade_quality_report.csv"
summary_path = OUTPUT_DIR / "70_india_platinum_trade_summary.txt"

df.to_csv(registry_path, index=False)
net_df.to_csv(net_path, index=False)
quality_df.to_csv(quality_path, index=False)

# ------------------------------------------------------------
# Summary report
# ------------------------------------------------------------

passed = (quality_df["Status"] == "PASS").sum()
failed = (quality_df["Status"] == "FAIL").sum()

summary = f"""
TASK 77 - INDIA PLATINUM TRADE DATA VALIDATION
============================================================
Report date: {REPORT_DATE}
Source: {SOURCE}
Unit: Kilograms (KGS)
2025 status: Revised Final
2026 status: Final

Unique platinum HS codes: {df["HS_Code"].nunique()}
Trade records: {len(df)}
Quality checks passed: {passed}
Quality checks failed: {failed}

IMPORTANT LIMITATIONS
------------------------------------------------------------
1. Figures are based on portal results supplied by the user.
2. HS 71101119 export September 2026 quantity is unclear.
3. HS 71101121 export September 2026 quantity is unclear.
4. HS 71101129 exports returned no results.
5. No-result records are not treated as zero.
6. Net imports are calculated only where both quantities exist.
7. Trade quantities are not equivalent to domestic consumption.
8. April 2026 tariff-code/unit change warning must be retained.
9. Export column alignment requires final review for two codes.

NET IMPORT CALCULATION
------------------------------------------------------------
Net imports = Reported imports - Reported exports.

Negative values indicate reported exports exceeded imports
for the corresponding period. They do not represent negative
domestic consumption or total domestic supply.

CALCULATION STATUS
------------------------------------------------------------
{net_df[["HS_Code", "Calculation_Status"]].to_string(index=False)}

DATA QUALITY RESULTS
------------------------------------------------------------
{quality_df.to_string(index=False)}
"""

summary_path.write_text(summary.strip(), encoding="utf-8")

# ------------------------------------------------------------
# Display results
# ------------------------------------------------------------

print("\nTASK 77 - INDIA PLATINUM TRADE DATA VALIDATION")
print("=" * 60)

print("\nTRADE REGISTRY")
print(df.to_string(index=False))

print("\nNET IMPORTS")
print(net_df.to_string(index=False))

print("\nQUALITY REPORT")
print(quality_df.to_string(index=False))

print(f"\nQUALITY CHECKS PASSED: {passed}")
print(f"QUALITY CHECKS FAILED: {failed}")

print("\nOUTPUT FILES")
print(registry_path)
print(net_path)
print(quality_path)
print(summary_path)

if failed:
    raise SystemExit("\nVALIDATION FAILED. Review quality checks.")

print("\nTASK 77 SCRIPT EXECUTION COMPLETED SUCCESSFULLY.")