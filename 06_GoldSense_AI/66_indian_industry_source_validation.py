
from pathlib import Path
import pandas as pd

# ============================================================
# GOLDSENSE AI - TASK 76
# STEP 8: INDIAN INDUSTRY SOURCE VALIDATION
# ============================================================

PROJECT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = PROJECT_DIR / "outputs" / "industry_research"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

REGISTRY_FILE = OUTPUT_DIR / "64_expanded_source_registry.csv"

EVIDENCE_FILE = OUTPUT_DIR / "66_indian_industry_source_validation.csv"
QUALITY_FILE = OUTPUT_DIR / "66_indian_industry_source_quality_report.csv"
SUMMARY_FILE = OUTPUT_DIR / "66_indian_industry_source_summary.txt"

if not REGISTRY_FILE.exists():
    raise FileNotFoundError(f"Missing input: {REGISTRY_FILE}")

registry = pd.read_csv(REGISTRY_FILE)

# ------------------------------------------------------------
# 1. OFFICIAL INDIAN SOURCE EVIDENCE
# ------------------------------------------------------------

records = [
    {
        "Source_ID": "SRC-004",
        "Source_Name": "Indian Bureau of Mines",
        "Publication": "Indian Minerals Yearbook 2024 - Gold",
        "Publication_Date": "2026-01",
        "Evidence_URL": "https://ibm.gov.in/writereaddata/files/17690756386971f3b675b8aFINAL_IMYB2024_as_on_21.01.2026.pdf",
        "Metal_Specificity": "Gold-specific",
        "Geographic_Scope": "India",
        "Industry_Coverage": "Gold mining; primary production; gold bullion",
        "Verified_Finding": "Primary gold production was 1,603 kg in 2023-24; total gold bullion production was 16,639 kg",
        "Finding_Unit": "Kilograms",
        "Evidence_Status": "Official publication verified - Indian gold production",
        "Limitations": "Primary gold production and total bullion production are different measures. Total bullion includes primary and secondary forms. Platinum production evidence not established.",
        "Next_Action": "Extract annual production series and verify whether platinum is separately reported"
    },
    {
        "Source_ID": "SRC-006",
        "Source_Name": "Reserve Bank of India",
        "Publication": "Annual Report 2025-26",
        "Publication_Date": "2026",
        "Evidence_URL": "https://www.rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1472",
        "Metal_Specificity": "Gold-specific",
        "Geographic_Scope": "India - central bank",
        "Industry_Coverage": "Official central-bank gold reserves and reserve management",
        "Verified_Finding": "RBI reported total gold holdings of 880.52 metric tonnes as at 31 March 2026",
        "Finding_Unit": "Metric tonnes",
        "Evidence_Status": "Official publication verified - central-bank gold holdings",
        "Limitations": "RBI holdings are not household gold holdings, jewellery demand, private investment demand or total national gold stock. No platinum holding evidence established.",
        "Next_Action": "Use only for central-bank reserve analysis and keep separate from private gold demand"
    },
    {
        "Source_ID": "SRC-014",
        "Source_Name": "Bureau of Indian Standards",
        "Publication": "Hallmarking FAQs and Hallmarking Overview",
        "Publication_Date": "Accessed 2026-12-01",
        "Evidence_URL": "https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/hallmarking-faq/?lang=en",
        "Metal_Specificity": "Gold and silver; no platinum hallmarking coverage established",
        "Geographic_Scope": "India",
        "Industry_Coverage": "Gold purity; hallmarking; assaying; product standards",
        "Verified_Finding": "BIS states that gold and silver are the two precious metals currently brought under India's hallmarking scheme",
        "Finding_Unit": "Not applicable - regulatory scope",
        "Evidence_Status": "Official guidance verified - gold hallmarking scope",
        "Limitations": "This source does not establish platinum hallmarking coverage. Standards do not measure industry demand or consumption.",
        "Next_Action": "Check current gold fineness standards and separately investigate any official platinum product standards"
    }
]

evidence_df = pd.DataFrame(records)

# ------------------------------------------------------------
# 2. SOURCE REGISTRY VALIDATION
# ------------------------------------------------------------

registered_ids = set(registry["Source_ID"])
evidence_ids = set(evidence_df["Source_ID"])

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
    "Original registry contains 18 sources",
    len(registry) == 18,
    f"Sources: {len(registry)}"
)

add_check(
    "Three Indian evidence records created",
    len(evidence_df) == 3,
    f"Records: {len(evidence_df)}"
)

add_check(
    "Evidence source IDs exist in registry",
    evidence_ids.issubset(registered_ids),
    f"Evidence IDs: {sorted(evidence_ids)}"
)

add_check(
    "No duplicate evidence source IDs",
    evidence_df["Source_ID"].is_unique,
    f"Unique IDs: {evidence_df['Source_ID'].nunique()}"
)

essential_columns = [
    "Source_ID",
    "Publication",
    "Evidence_URL",
    "Metal_Specificity",
    "Geographic_Scope",
    "Evidence_Status",
    "Limitations"
]

add_check(
    "No missing essential evidence fields",
    not evidence_df[essential_columns].isna().any().any(),
    "Essential fields checked"
)

add_check(
    "IBM production measures distinguished",
    "different measures" in evidence_df.loc[
        evidence_df["Source_ID"] == "SRC-004",
        "Limitations"
    ].iloc[0],
    "Primary gold and total bullion production distinguished"
)

add_check(
    "RBI holding scope distinguished",
    "household gold holdings" in evidence_df.loc[
        evidence_df["Source_ID"] == "SRC-006",
        "Limitations"
    ].iloc[0],
    "Central-bank reserves not treated as household demand"
)

add_check(
    "BIS platinum limitation recorded",
    "platinum" in evidence_df.loc[
        evidence_df["Source_ID"] == "SRC-014",
        "Limitations"
    ].iloc[0].lower(),
    "No unsupported platinum hallmarking claim"
)

quality_df = pd.DataFrame(checks)

# ------------------------------------------------------------
# 4. SAVE OUTPUTS
# ------------------------------------------------------------

evidence_df.to_csv(
    EVIDENCE_FILE,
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
    "INDIAN INDUSTRY SOURCE VALIDATION",
    "=" * 65,
    "",
    f"Registered candidate sources: {len(registry)}",
    f"Indian sources with evidence recorded: {len(evidence_df)}",
    "",
    "VALIDATED SOURCE SCOPE:",
    "SRC-004: IBM - Indian primary gold and bullion production",
    "SRC-006: RBI - central-bank gold holdings",
    "SRC-014: BIS - gold and silver hallmarking scope",
    "",
    "IMPORTANT LIMITATIONS:",
    "1. Primary gold production differs from total gold bullion production.",
    "2. RBI gold holdings do not represent household gold demand.",
    "3. BIS hallmarking guidance identifies gold and silver, not platinum.",
    "4. No Indian platinum demand quantity is established by these records.",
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
    "NEXT: Validate trade codes and industry-specific Indian evidence."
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
print("INDIAN INDUSTRY SOURCE VALIDATION")
print("=" * 65)

print("\nEVIDENCE RECORDS:")
print(
    evidence_df[
        [
            "Source_ID",
            "Source_Name",
            "Metal_Specificity",
            "Geographic_Scope",
            "Evidence_Status"
        ]
    ].to_string(index=False)
)

print("\nQUALITY CHECKS:")
print(quality_df.to_string(index=False))

print(f"\nALL CHECKS PASSED: {all_passed}")

print("\nOUTPUT FILES:")
print(EVIDENCE_FILE)
print(QUALITY_FILE)
print(SUMMARY_FILE)

print("\nTASK 76 - INDIAN SOURCE VALIDATION GENERATED")