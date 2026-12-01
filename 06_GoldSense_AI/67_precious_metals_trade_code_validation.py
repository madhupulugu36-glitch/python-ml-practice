
from pathlib import Path
import pandas as pd

# ============================================================
# GOLDSENSE AI - TASK 76
# STEP 9: PRECIOUS METALS TRADE-CODE VALIDATION
# ============================================================

PROJECT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = PROJECT_DIR / "outputs" / "industry_research"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "67_precious_metals_trade_code_registry.csv"
QUALITY_FILE = OUTPUT_DIR / "67_precious_metals_trade_code_quality_report.csv"
SUMMARY_FILE = OUTPUT_DIR / "67_precious_metals_trade_code_summary.txt"

# ------------------------------------------------------------
# 1. CANDIDATE INDIAN CUSTOMS / HS HEADINGS
# ------------------------------------------------------------

records = [
    {
        "Trade_Code": "7108",
        "Metal": "Gold",
        "Description": "Gold, including unwrought, semi-manufactured forms and powder",
        "Product_Category": "Bullion and intermediate metal",
        "Code_Level": "HS heading",
        "Trade_Use": "Gold imports and exports",
        "Metal_Specificity": "Gold-specific heading",
        "Geographic_Scope": "India",
        "Evidence_URL": "https://indiacode.ecourtsindia.com/customs-tariff/chapter/71/",
        "Validation_Status": "Candidate heading identified - current 8-digit tariff items pending",
        "Limitations": "Separate tariff items are required for unwrought, powder and semi-manufactured forms"
    },
    {
        "Trade_Code": "7110",
        "Metal": "Platinum and other PGMs",
        "Description": "Platinum, palladium, rhodium, iridium, osmium and ruthenium",
        "Product_Category": "Bullion and intermediate metal",
        "Code_Level": "HS heading",
        "Trade_Use": "PGM imports and exports",
        "Metal_Specificity": "PGM-group heading",
        "Geographic_Scope": "India",
        "Evidence_URL": "https://indiacode.ecourtsindia.com/customs-tariff/chapter/71/",
        "Validation_Status": "Candidate heading identified - individual metal tariff items pending",
        "Limitations": "Do not treat all heading 7110 quantities as platinum-only trade"
    },
    {
        "Trade_Code": "7113",
        "Metal": "Gold and other precious metals",
        "Description": "Articles of jewellery and parts thereof of precious metal",
        "Product_Category": "Jewellery",
        "Code_Level": "HS heading",
        "Trade_Use": "Precious-metal jewellery imports and exports",
        "Metal_Specificity": "Metal separation requires subheading and tariff-item review",
        "Geographic_Scope": "India",
        "Evidence_URL": "https://indiacode.ecourtsindia.com/customs-tariff/chapter/71/",
        "Validation_Status": "Candidate heading identified - metal-specific tariff items pending",
        "Limitations": "Do not assume the heading alone separates gold and platinum jewellery"
    },
    {
        "Trade_Code": "7112",
        "Metal": "Precious metals including gold and PGMs",
        "Description": "Waste and scrap of precious metal or metal clad with precious metal",
        "Product_Category": "Scrap and recycling",
        "Code_Level": "HS heading",
        "Trade_Use": "Precious-metal scrap imports and exports",
        "Metal_Specificity": "Mixed precious-metal heading",
        "Geographic_Scope": "India",
        "Evidence_URL": "https://indiacode.ecourtsindia.com/customs-tariff/chapter/71/",
        "Validation_Status": "Candidate heading identified - detailed tariff items pending",
        "Limitations": "Mixed scrap cannot be treated as pure gold or pure platinum recovery"
    }
]

trade_df = pd.DataFrame(records)

# ------------------------------------------------------------
# 2. OFFICIAL POLICY UPDATE REFERENCES
# ------------------------------------------------------------

policy_records = [
    {
        "Notification_ID": "DGFT-24-2026-27",
        "Date": "2026-07-22",
        "Schedule": "ITC HS Schedule I - Import Policy",
        "Description": "Amendments aligned with Finance Act 2026",
        "Official_URL": "https://egazette.gov.in/WriteReadData/2026/274921.pdf",
        "Use": "Check current import policy and tariff-item amendments"
    },
    {
        "Notification_ID": "DGFT-26-2026-27",
        "Date": "2026-07-27",
        "Schedule": "ITC HS Schedule II - Export Policy",
        "Description": "Export policy schedule amendments aligned with Finance Act 2026",
        "Official_URL": "https://apeda.gov.in/sites/default/files/dgft_notifications/26_2026_27_Notification.pdf",
        "Use": "Check current export policy and tariff-item amendments"
    }
]

policy_df = pd.DataFrame(policy_records)

# ------------------------------------------------------------
# 3. QUALITY CHECKS
# ------------------------------------------------------------

checks = []

def add_check(name, passed, details):
    checks.append({
        "Check_Name": name,
        "Status": "PASS" if passed else "FAIL",
        "Details": str(details)
    })

add_check(
    "Four candidate trade headings recorded",
    len(trade_df) == 4,
    f"Headings: {len(trade_df)}"
)

add_check(
    "Unique trade-code records",
    trade_df["Trade_Code"].is_unique,
    f"Unique codes: {trade_df['Trade_Code'].nunique()}"
)

add_check(
    "All records have metal classifications",
    trade_df["Metal"].notna().all(),
    "Metal classifications present"
)

add_check(
    "All records have limitations",
    trade_df["Limitations"].notna().all(),
    "Limitations recorded"
)

add_check(
    "PGM grouping limitation recorded",
    "platinum-only" in trade_df.loc[
        trade_df["Trade_Code"] == "7110",
        "Limitations"
    ].iloc[0],
    "PGM grouping distinguished from platinum-only trade"
)

add_check(
    "Jewellery metal separation limitation recorded",
    "gold and platinum" in trade_df.loc[
        trade_df["Trade_Code"] == "7113",
        "Limitations"
    ].iloc[0],
    "Jewellery metal separation limitation recorded"
)

add_check(
    "Two 2026 DGFT policy notifications recorded",
    len(policy_df) == 2,
    f"Notifications: {len(policy_df)}"
)

add_check(
    "All codes marked as candidate pending detailed validation",
    trade_df["Validation_Status"].str.contains(
        "pending",
        case=False
    ).all(),
    "No heading incorrectly marked fully validated"
)

quality_df = pd.DataFrame(checks)

# ------------------------------------------------------------
# 4. SAVE OUTPUTS
# ------------------------------------------------------------

trade_df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

policy_df.to_csv(
    OUTPUT_DIR / "67_dgft_policy_notification_registry.csv",
    index=False,
    encoding="utf-8-sig"
)

quality_df.to_csv(
    QUALITY_FILE,
    index=False,
    encoding="utf-8-sig"
)

all_passed = (quality_df["Status"] == "PASS").all()

summary = [
    "GOLDSENSE AI - TASK 76",
    "PRECIOUS METALS TRADE-CODE VALIDATION",
    "=" * 65,
    "",
    f"Candidate trade headings: {len(trade_df)}",
    f"DGFT policy notifications: {len(policy_df)}",
    "",
    "CANDIDATE HEADINGS:",
    "7108 - Gold",
    "7110 - Platinum-group metals",
    "7113 - Precious-metal jewellery",
    "7112 - Precious-metal waste and scrap",
    "",
    "IMPORTANT LIMITATIONS:",
    "1. These are candidate HS headings, not a completed 8-digit code list.",
    "2. Heading 7110 includes multiple platinum-group metals.",
    "3. Jewellery metal separation requires tariff-item review.",
    "4. Scrap quantities do not directly measure recovered metal.",
    "5. Check the latest DGFT import and export schedules before analysis.",
    "6. Trade quantities are not equivalent to domestic consumption.",
    "",
    "QUALITY CHECKS:"
]

for _, row in quality_df.iterrows():
    summary.append(
        f"{row['Check_Name']}: {row['Status']} - {row['Details']}"
    )

summary += [
    "",
    f"ALL CHECKS PASSED: {all_passed}",
    "",
    "NEXT: Verify current 8-digit Indian tariff items and trade units."
]

SUMMARY_FILE.write_text(
    "\n".join(summary),
    encoding="utf-8"
)

# ------------------------------------------------------------
# 5. DISPLAY RESULTS
# ------------------------------------------------------------

print("=" * 65)
print("GOLDSENSE AI - TASK 76")
print("PRECIOUS METALS TRADE-CODE VALIDATION")
print("=" * 65)

print("\nCANDIDATE TRADE HEADINGS:")
print(
    trade_df[
        [
            "Trade_Code",
            "Metal",
            "Product_Category",
            "Metal_Specificity",
            "Validation_Status"
        ]
    ].to_string(index=False)
)

print("\nDGFT POLICY NOTIFICATIONS:")
print(policy_df.to_string(index=False))

print("\nQUALITY CHECKS:")
print(quality_df.to_string(index=False))

print(f"\nALL CHECKS PASSED: {all_passed}")

print("\nOUTPUT FILES:")
print(OUTPUT_FILE)
print(OUTPUT_DIR / "67_dgft_policy_notification_registry.csv")
print(QUALITY_FILE)
print(SUMMARY_FILE)

print("\nTASK 76 - TRADE-CODE REGISTRY GENERATED")