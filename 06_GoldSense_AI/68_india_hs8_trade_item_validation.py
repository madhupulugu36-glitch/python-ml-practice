
from pathlib import Path
import pandas as pd

# ============================================================
# GOLDSENSE AI - TASK 76
# INDIA 8-DIGIT PRECIOUS METALS TRADE ITEM VALIDATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs" / "industry_research"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Official source references
FINANCE_ACT_SOURCE = (
    "https://egazette.gov.in/WriteReadData/2025/262125.pdf"
)

DGFT_2026_SOURCE = (
    "https://egazette.gov.in/WriteReadData/2026/274921.pdf"
)

FTP_SOURCE = (
    "https://content.dgft.gov.in/Website/dgftprod/"
    "3efb8bbf-d873-4b8b-9c3a-cefce347f797/"
    "Notification%2008%20eng_0001.pdf"
)

# Candidate items. Statuses distinguish documented tariff
# descriptions from items requiring further verification.
records = [
    {
        "Trade_Code": "71081100",
        "Metal": "Gold",
        "Description": "Gold in powder form",
        "Product_Category": "Bullion and intermediate metal",
        "Code_Level": "8-digit tariff item",
        "Metal_Specificity": "Gold-specific",
        "Evidence_Source": "Indian Customs Tariff / Chapter 71",
        "Evidence_URL": FINANCE_ACT_SOURCE,
        "Validation_Status": "Candidate - current tariff schedule confirmation pending",
        "Limitations": "Confirm current tariff description, unit and policy status."
    },
    {
        "Trade_Code": "71081200",
        "Metal": "Gold",
        "Description": "Gold in unwrought forms",
        "Product_Category": "Bullion and intermediate metal",
        "Code_Level": "8-digit tariff item",
        "Metal_Specificity": "Gold-specific",
        "Evidence_Source": "Indian Customs Tariff / Chapter 71",
        "Evidence_URL": FINANCE_ACT_SOURCE,
        "Validation_Status": "Candidate - current tariff schedule confirmation pending",
        "Limitations": "Confirm current tariff description, unit and policy status."
    },
    {
        "Trade_Code": "71081310",
        "Metal": "Gold",
        "Description": "Semi-manufactured gold containing 99.5% or more gold",
        "Product_Category": "Semi-manufactured metal",
        "Code_Level": "8-digit tariff item",
        "Metal_Specificity": "Gold-specific",
        "Evidence_Source": "Finance Act 2025 tariff amendment",
        "Evidence_URL": FINANCE_ACT_SOURCE,
        "Validation_Status": "Official tariff amendment identified - current schedule check pending",
        "Limitations": "Confirm whether subsequent amendments changed the item."
    },
    {
        "Trade_Code": "71081390",
        "Metal": "Gold",
        "Description": "Other semi-manufactured gold",
        "Product_Category": "Semi-manufactured metal",
        "Code_Level": "8-digit tariff item",
        "Metal_Specificity": "Gold-specific",
        "Evidence_Source": "Finance Act 2025 tariff amendment",
        "Evidence_URL": FINANCE_ACT_SOURCE,
        "Validation_Status": "Official tariff amendment identified - current schedule check pending",
        "Limitations": "Confirm whether subsequent amendments changed the item."
    },
    {
        "Trade_Code": "71101111",
        "Metal": "Platinum",
        "Description": "Unwrought platinum containing 99.0% or more platinum",
        "Product_Category": "Bullion and intermediate metal",
        "Code_Level": "8-digit tariff item",
        "Metal_Specificity": "Platinum-specific",
        "Evidence_Source": "Finance Act 2025 tariff amendment",
        "Evidence_URL": FINANCE_ACT_SOURCE,
        "Validation_Status": "Official tariff description identified - current schedule check pending",
        "Limitations": "Verify current tariff schedule and import/export policy."
    },
    {
        "Trade_Code": "71101119",
        "Metal": "Platinum",
        "Description": "Other unwrought platinum",
        "Product_Category": "Bullion and intermediate metal",
        "Code_Level": "8-digit tariff item",
        "Metal_Specificity": "Platinum-specific",
        "Evidence_Source": "Finance Act 2025 tariff amendment",
        "Evidence_URL": FINANCE_ACT_SOURCE,
        "Validation_Status": "Official tariff description identified - current schedule check pending",
        "Limitations": "Verify current tariff schedule and import/export policy."
    },
    {
        "Trade_Code": "71101121",
        "Metal": "Platinum",
        "Description": "Platinum powder containing 99.0% or more platinum",
        "Product_Category": "Intermediate metal",
        "Code_Level": "8-digit tariff item",
        "Metal_Specificity": "Platinum-specific",
        "Evidence_Source": "Finance Act 2025 tariff amendment",
        "Evidence_URL": FINANCE_ACT_SOURCE,
        "Validation_Status": "Official tariff description identified - current schedule check pending",
        "Limitations": "Verify current tariff schedule and import/export policy."
    },
    {
        "Trade_Code": "71101129",
        "Metal": "Platinum",
        "Description": "Other platinum powder",
        "Product_Category": "Intermediate metal",
        "Code_Level": "8-digit tariff item",
        "Metal_Specificity": "Platinum-specific",
        "Evidence_Source": "Finance Act 2025 tariff amendment",
        "Evidence_URL": FINANCE_ACT_SOURCE,
        "Validation_Status": "Official tariff description identified - current schedule check pending",
        "Limitations": "Verify current tariff schedule and import/export policy."
    },
    {
        "Trade_Code": "71101910",
        "Metal": "Platinum",
        "Description": "Other platinum forms containing 99.0% or more platinum",
        "Product_Category": "Semi-manufactured metal",
        "Code_Level": "8-digit tariff item",
        "Metal_Specificity": "Platinum-specific",
        "Evidence_Source": "Finance Act 2025 tariff amendment",
        "Evidence_URL": FINANCE_ACT_SOURCE,
        "Validation_Status": "Official tariff description identified - current schedule check pending",
        "Limitations": "Verify current tariff schedule and import/export policy."
    },
    {
        "Trade_Code": "71101990",
        "Metal": "Platinum",
        "Description": "Other platinum forms",
        "Product_Category": "Semi-manufactured metal",
        "Code_Level": "8-digit tariff item",
        "Metal_Specificity": "Platinum-specific",
        "Evidence_Source": "Finance Act 2025 tariff amendment",
        "Evidence_URL": FINANCE_ACT_SOURCE,
        "Validation_Status": "Official tariff description identified - current schedule check pending",
        "Limitations": "Verify current tariff schedule and import/export policy."
    },
    {
        "Trade_Code": "7113",
        "Metal": "Gold and platinum - separation pending",
        "Description": "Precious-metal jewellery and parts",
        "Product_Category": "Jewellery",
        "Code_Level": "4-digit HS heading",
        "Metal_Specificity": "Metal-specific tariff items not yet validated",
        "Evidence_Source": "Indian Customs Tariff / Chapter 71",
        "Evidence_URL": FTP_SOURCE,
        "Validation_Status": "Candidate heading - detailed jewellery items pending",
        "Limitations": "Do not combine gold and platinum jewellery without item-level evidence."
    },
    {
        "Trade_Code": "7112",
        "Metal": "Gold, platinum and other precious metals",
        "Description": "Precious-metal waste and scrap",
        "Product_Category": "Scrap and recycling",
        "Code_Level": "4-digit HS heading",
        "Metal_Specificity": "Metal-specific tariff items not yet validated",
        "Evidence_Source": "Indian Customs Tariff / Chapter 71",
        "Evidence_URL": FTP_SOURCE,
        "Validation_Status": "Candidate heading - detailed scrap items pending",
        "Limitations": "Mixed precious-metal scrap cannot be treated as pure gold or platinum."
    }
]

df = pd.DataFrame(records)

# Preserve trade codes as strings.
df["Trade_Code"] = df["Trade_Code"].astype(str)

# Quality checks
checks = []

def add_check(name, condition, details):
    checks.append({
        "Check_Name": name,
        "Status": "PASS" if condition else "FAIL",
        "Details": str(details)
    })

add_check(
    "Trade item records created",
    len(df) >= 10,
    f"Records: {len(df)}"
)

add_check(
    "Trade codes unique",
    df["Trade_Code"].is_unique,
    f"Unique codes: {df['Trade_Code'].nunique()}"
)

add_check(
    "Gold-specific items recorded",
    (df["Metal"] == "Gold").sum() >= 4,
    f"Gold records: {(df['Metal'] == 'Gold').sum()}"
)

add_check(
    "Platinum-specific items recorded",
    (df["Metal"] == "Platinum").sum() >= 6,
    f"Platinum records: {(df['Metal'] == 'Platinum').sum()}"
)

add_check(
    "PGM grouping not treated as platinum",
    not df["Metal"].str.contains(
        "Platinum and other PGMs",
        case=False,
        regex=False
    ).any(),
    "Platinum-specific items kept separate"
)

add_check(
    "Jewellery limitation recorded",
    df.loc[df["Trade_Code"] == "7113", "Limitations"].str.contains(
        "Do not combine"
    ).all(),
    "Jewellery metal separation pending"
)

add_check(
    "Scrap limitation recorded",
    df.loc[df["Trade_Code"] == "7112", "Limitations"].str.contains(
        "Mixed precious-metal scrap"
    ).all(),
    "Mixed scrap not classified as pure metal"
)

add_check(
    "Official source URLs recorded",
    df["Evidence_URL"].notna().all()
    and df["Evidence_URL"].str.startswith("https://").all(),
    "HTTPS evidence references present"
)

quality = pd.DataFrame(checks)

# Save outputs
registry_path = OUTPUT_DIR / "68_india_hs8_trade_item_registry.csv"
quality_path = OUTPUT_DIR / "68_india_hs8_trade_item_quality_report.csv"
summary_path = OUTPUT_DIR / "68_india_hs8_trade_item_summary.txt"

df.to_csv(registry_path, index=False)
quality.to_csv(quality_path, index=False)

summary = [
    "GOLDSENSE AI - TASK 76",
    "INDIA 8-DIGIT TRADE ITEM VALIDATION",
    "=" * 60,
    f"Total records: {len(df)}",
    f"Gold-specific records: {(df['Metal'] == 'Gold').sum()}",
    f"Platinum-specific records: {(df['Metal'] == 'Platinum').sum()}",
    "Jewellery detailed items: Pending",
    "Scrap detailed items: Pending",
    f"Quality checks passed: {(quality['Status'] == 'PASS').sum()}",
    f"Quality checks failed: {(quality['Status'] == 'FAIL').sum()}",
    "",
    "IMPORTANT:",
    "Candidate tariff descriptions require confirmation against",
    "the current Indian tariff schedule and applicable policy.",
    "Do not use candidate records as verified trade statistics.",
]

summary_path.write_text("\n".join(summary), encoding="utf-8")

print("=" * 65)
print("GOLDSENSE AI - TASK 76")
print("INDIA 8-DIGIT TRADE ITEM VALIDATION")
print("=" * 65)

print("\nTRADE ITEM REGISTRY:")
print(df[
    ["Trade_Code", "Metal", "Description", "Code_Level",
     "Metal_Specificity", "Validation_Status"]
].to_string(index=False))

print("\nQUALITY CHECKS:")
print(quality.to_string(index=False))

print("\nALL CHECKS PASSED:", (quality["Status"] == "PASS").all())

print("\nOUTPUT FILES:")
print(registry_path.resolve())
print(quality_path.resolve())
print(summary_path.resolve())

print("\nTASK 76 - TRADE ITEM REGISTRY GENERATED")