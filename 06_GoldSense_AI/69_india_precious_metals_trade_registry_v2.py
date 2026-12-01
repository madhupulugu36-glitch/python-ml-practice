
from pathlib import Path
import pandas as pd

# ============================================================
# GOLDSENSE AI - TASK 76
# CORRECTED INDIAN PRECIOUS METALS TRADE REGISTRY V2
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
OUT = BASE_DIR / "outputs" / "industry_research"
OUT.mkdir(parents=True, exist_ok=True)

GAZETTE_2025 = (
    "https://egazette.gov.in/WriteReadData/2025/263255.pdf"
)
FINANCE_ACT_2025 = (
    "https://egazette.gov.in/WriteReadData/2025/262125.pdf"
)
CODE_DIRECTORY = (
    "https://egazette.gov.in/WriteReadData/2024/252993.pdf"
)
DGFT_2026 = (
    "https://content.dgft.gov.in/Website/dgftprod/"
    "4b3ce088-3baa-45ab-98e3-7e52f85c747b/"
    "Notification-chp-71-English.pdf"
)

records = [
    # GOLD
    ("71081210", "Gold", "Unwrought gold, 99.5% or more",
     "Bullion", "Gold-specific", "2025 Gazette Notification 08/2025-26",
     GAZETTE_2025, "2025 notified item; 2026 policy review required"),
    ("71081290", "Gold", "Other unwrought gold",
     "Bullion", "Gold-specific", "2025 Gazette Notification 08/2025-26",
     GAZETTE_2025, "2025 notified item; 2026 policy review required"),
    ("71081310", "Gold", "Semi-manufactured gold, 99.5% or more",
     "Semi-manufactured", "Gold-specific", "Finance Act 2025",
     FINANCE_ACT_2025, "2025 tariff item; current schedule review required"),
    ("71081390", "Gold", "Other semi-manufactured gold",
     "Semi-manufactured", "Gold-specific", "Finance Act 2025",
     FINANCE_ACT_2025, "2025 tariff item; current schedule review required"),

    # PLATINUM
    ("71101111", "Platinum", "Unwrought platinum, 99.0% or more",
     "Bullion", "Platinum-specific", "2025 Gazette Notification 08/2025-26",
     GAZETTE_2025, "2025 notified item; 2026 policy review required"),
    ("71101119", "Platinum", "Other unwrought platinum",
     "Bullion", "Platinum-specific", "2025 Gazette Notification 08/2025-26",
     GAZETTE_2025, "2026 DGFT amendment affects import-policy conditions - current policy review required"),
    ("71101121", "Platinum", "Platinum powder, 99.0% or more",
     "Powder", "Platinum-specific", "2025 Gazette Notification 08/2025-26",
     GAZETTE_2025, "2025 notified item; 2026 policy review required"),
    ("71101129", "Platinum", "Other platinum powder",
     "Powder", "Platinum-specific", "2025 Gazette Notification 08/2025-26",
     GAZETTE_2025, "2025 notified item; current schedule review required"),
    ("71101910", "Platinum", "Other platinum forms, 99.0% or more",
     "Semi-manufactured", "Platinum-specific",
     "2025 Gazette Notification 08/2025-26",
     GAZETTE_2025, "2025 notified item; current schedule review required"),
    ("71101990", "Platinum", "Other platinum forms",
     "Semi-manufactured", "Platinum-specific",
     "2025 Gazette Notification 08/2025-26",
     GAZETTE_2025, "2025 notified item; current schedule review required"),

    # SCRAP
    ("71129100", "Gold", "Gold waste and scrap",
     "Scrap", "Gold tariff item",
     "Government tariff-code directory", CODE_DIRECTORY,
     "Confirm current tariff description and unit before trade extraction"),
    ("71129200", "Platinum and other PGMs",
     "Platinum-group precious-metal waste and scrap",
     "Scrap", "PGM-group tariff item",
     "Government tariff-code directory", CODE_DIRECTORY,
     "Do not treat all quantities as platinum-only"),

    # JEWELLERY AND OTHER ARTICLES
    ("7113", "Gold and other precious metals",
     "Precious-metal jewellery and parts",
     "Jewellery", "Metal separation not established",
     "HS Chapter 71", FINANCE_ACT_2025,
     "Detailed tariff items do not automatically identify platinum separately"),
    ("7114", "Gold and other precious metals",
     "Goldsmiths' and silversmiths' articles",
     "Other articles", "Metal separation not established",
     "HS Chapter 71", FINANCE_ACT_2025,
     "Metal-specific item descriptions require separate verification - current tariff review required"),
    ("7115", "Precious metals",
     "Other articles of precious metal",
     "Other articles", "Metal separation not established",
     "HS Chapter 71", FINANCE_ACT_2025,
     "Do not assume all entries represent platinum articles"),
]

columns = [
    "Trade_Code", "Metal", "Description", "Product_Category",
    "Metal_Specificity", "Evidence_Source", "Evidence_URL",
    "Validation_Status"
]

df = pd.DataFrame(records, columns=columns)
df["Trade_Code"] = df["Trade_Code"].astype(str)

# Separate policy-change log: policy is not the same as tariff description.
policy_events = pd.DataFrame([
    {
        "Notification": "DGFT Notification 08/2025-26",
        "Date": "2025-05-19",
        "Scope": "Chapter 71 import policy",
        "Finding": "New gold and platinum tariff items and import-policy entries notified",
        "URL": GAZETTE_2025,
        "Status": "Historical notification recorded"
    },
    {
        "Notification": "DGFT Notification 03/2026-27",
        "Date": "2026-04-02",
        "Scope": "Chapter 71 import policy conditions",
        "Finding": "Subsequent amendments to selected Chapter 71 import-policy conditions",
        "URL": DGFT_2026,
        "Status": "Current consolidated policy verification pending"
    }
])

checks = []

def check(name, passed, details):
    checks.append({
        "Check_Name": name,
        "Status": "PASS" if passed else "FAIL",
        "Details": str(details)
    })

check("Registry contains records", len(df) >= 14, len(df))
check("Trade codes are unique", df["Trade_Code"].is_unique,
      df["Trade_Code"].nunique())
check("Gold tariff items recorded",
      (df["Metal"] == "Gold").sum() >= 4,
      (df["Metal"] == "Gold").sum())
check("Six platinum items recorded",
      (df["Metal"] == "Platinum").sum() == 6,
      (df["Metal"] == "Platinum").sum())
check("PGM scrap is not labelled platinum-only",
      df.loc[df["Trade_Code"] == "71129200", "Metal"].iloc[0]
      == "Platinum and other PGMs", "PGM grouping preserved")
check("Jewellery separation limitation recorded",
      df.loc[df["Trade_Code"] == "7113",
             "Metal_Specificity"].iloc[0]
      == "Metal separation not established", "Limitation preserved")
check("Policy events are separate",
      len(policy_events) == 2, len(policy_events))
check("All evidence URLs use HTTPS",
      df["Evidence_URL"].str.startswith("https://").all(),
      "HTTPS URLs present")
check("No tariff item marked fully current without review",
      df["Validation_Status"].str.contains(
          "review required|verification pending|Confirm|Do not",
          case=False
      ).all(), "Current consolidated schedule still requires review")

quality = pd.DataFrame(checks)

registry_path = OUT / "69_india_precious_metals_trade_registry_v2.csv"
policy_path = OUT / "69_india_trade_policy_change_log.csv"
quality_path = OUT / "69_india_trade_registry_v2_quality_report.csv"
summary_path = OUT / "69_india_trade_registry_v2_summary.txt"

df.to_csv(registry_path, index=False)
policy_events.to_csv(policy_path, index=False)
quality.to_csv(quality_path, index=False)

summary = [
    "GOLDSENSE AI - TASK 76",
    "CORRECTED INDIAN PRECIOUS METALS TRADE REGISTRY V2",
    "=" * 65,
    f"Total registry records: {len(df)}",
    f"Gold-specific records: {(df['Metal'] == 'Gold').sum()}",
    f"Platinum-specific records: {(df['Metal'] == 'Platinum').sum()}",
    f"PGM-group records: {(df['Metal'] == 'Platinum and other PGMs').sum()}",
    f"Policy notifications recorded: {len(policy_events)}",
    f"Quality checks passed: {(quality['Status'] == 'PASS').sum()}",
    f"Quality checks failed: {(quality['Status'] == 'FAIL').sum()}",
    "",
    "IMPORTANT LIMITATIONS:",
    "2025 tariff and policy notifications are historical evidence.",
    "DGFT issued a subsequent Chapter 71 amendment in April 2026.",
    "Current consolidated policy status must be checked separately.",
    "Scrap and jewellery items need detailed description verification.",
    "Do not use this registry alone to calculate trade volumes."
]
summary_path.write_text("\n".join(summary), encoding="utf-8")

print("=" * 65)
print("GOLDSENSE AI - TASK 76")
print("CORRECTED INDIAN PRECIOUS METALS TRADE REGISTRY V2")
print("=" * 65)

print("\nREGISTRY:")
print(df[[
    "Trade_Code", "Metal", "Description",
    "Product_Category", "Metal_Specificity"
]].to_string(index=False))

print("\nPOLICY CHANGE LOG:")
print(policy_events.to_string(index=False))

print("\nQUALITY CHECKS:")
print(quality.to_string(index=False))
print("\nALL CHECKS PASSED:", (quality["Status"] == "PASS").all())

print("\nOUTPUT FILES:")
print(registry_path.resolve())
print(policy_path.resolve())
print(quality_path.resolve())
print(summary_path.resolve())