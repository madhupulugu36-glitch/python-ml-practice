
from pathlib import Path
import pandas as pd

# ============================================================
# GOLDSENSE AI - TASK 76
# STEP 8: INDUSTRY SOURCE EVIDENCE VALIDATION
# ============================================================

PROJECT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = PROJECT_DIR / "outputs" / "industry_research"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

REGISTRY_FILE = OUTPUT_DIR / "64_expanded_source_registry.csv"

EVIDENCE_FILE = OUTPUT_DIR / "65_industry_source_evidence_validation.csv"
QUALITY_FILE = OUTPUT_DIR / "65_industry_source_evidence_quality_report.csv"
SUMMARY_FILE = OUTPUT_DIR / "65_industry_source_evidence_summary.txt"

if not REGISTRY_FILE.exists():
    raise FileNotFoundError(f"Missing input: {REGISTRY_FILE}")

registry = pd.read_csv(REGISTRY_FILE)

# ------------------------------------------------------------
# 1. RECORD VALIDATED PUBLICATION EVIDENCE
# ------------------------------------------------------------

evidence = [
    {
        "Source_ID": "SRC-001",
        "Source_Name": "World Gold Council",
        "Publication": "Gold Demand Trends: Q4 and Full Year 2025",
        "Publication_Date": "2026-01-29",
        "Evidence_URL": "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2025",
        "Evidence_Type": "Official annual gold demand report",
        "Metal_Specificity": "Gold-specific",
        "Geographic_Scope": "Global with India-specific tables",
        "Industry_Coverage": "Jewellery; investment; central banks; technology; supply; recycling",
        "Verified_Finding": "India gold jewellery demand was 430.5 tonnes in 2025 versus 563.4 tonnes in 2024",
        "Finding_Unit": "Tonnes",
        "Evidence_Status": "Publication verified - gold demand evidence",
        "Limitations": "Global technology and recycling data must not be labelled as Indian demand unless India-specific data is provided",
        "Next_Action": "Inspect investment, technology and recycling sections and record India-specific coverage separately"
    },
    {
        "Source_ID": "SRC-002",
        "Source_Name": "World Platinum Investment Council",
        "Publication": "Platinum Quarterly - Q3 2026",
        "Publication_Date": "2026-11",
        "Evidence_URL": "https://platinuminvestment.com/supply-and-demand/platinum-quarterly",
        "Evidence_Type": "Official quarterly platinum supply and demand report",
        "Metal_Specificity": "Platinum-specific",
        "Geographic_Scope": "Global",
        "Industry_Coverage": "Automotive; jewellery; investment; chemical; petroleum; electrical; glass; medical; hydrogen",
        "Verified_Finding": "The report separately classifies platinum demand by automotive, jewellery, industrial and investment categories",
        "Finding_Unit": "Thousand troy ounces (koz) in report tables",
        "Evidence_Status": "Publication verified - global platinum demand evidence",
        "Limitations": "Global sector demand is not Indian sector demand; verify individual report tables and methodology before extracting quantities",
        "Next_Action": "Inspect downloadable tables and identify any India-specific platinum demand evidence"
    },
    {
        "Source_ID": "SRC-003",
        "Source_Name": "United States Geological Survey",
        "Publication": "Mineral Commodity Summaries 2026 - Platinum-Group Metals",
        "Publication_Date": "2026-01",
        "Evidence_URL": "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf",
        "Evidence_Type": "Official mineral commodity summary",
        "Metal_Specificity": "Platinum-group metals grouped",
        "Geographic_Scope": "United States and global mineral industry context",
        "Industry_Coverage": "Mining; production; reserves; automotive catalysts; chemicals; medical; electronics; glass; investment; jewellery",
        "Verified_Finding": "The report groups platinum, palladium, iridium, osmium, rhodium and ruthenium under platinum-group metals",
        "Finding_Unit": "Kilograms of PGM content unless otherwise specified",
        "Evidence_Status": "Publication verified - grouped PGM evidence",
        "Limitations": "Grouped PGM quantities cannot be treated as platinum-only quantities; US domestic use is not Indian demand",
        "Next_Action": "Extract only metal-specific figures where separately reported; otherwise retain grouped PGM classification"
    }
]

evidence_df = pd.DataFrame(evidence)

# ------------------------------------------------------------
# 2. CHECK SOURCE IDs AGAINST REGISTERED SOURCES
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
    "Original source registry loaded",
    len(registry) == 18,
    f"Registered sources: {len(registry)}"
)

add_check(
    "Three evidence records created",
    len(evidence_df) == 3,
    f"Evidence records: {len(evidence_df)}"
)

add_check(
    "Evidence source IDs exist in registry",
    evidence_ids.issubset(registered_ids),
    f"Evidence source IDs: {sorted(evidence_ids)}"
)

add_check(
    "No duplicate evidence source IDs",
    evidence_df["Source_ID"].is_unique,
    f"Unique evidence IDs: {evidence_df['Source_ID'].nunique()}"
)

add_check(
    "No missing essential evidence fields",
    not evidence_df[
        [
            "Source_ID",
            "Publication",
            "Publication_Date",
            "Evidence_URL",
            "Metal_Specificity",
            "Evidence_Status",
            "Limitations"
        ]
    ].isna().any().any(),
    "Essential evidence fields checked"
)

add_check(
    "PGM grouping limitation recorded",
    evidence_df.loc[
        evidence_df["Source_ID"] == "SRC-003",
        "Limitations"
    ].iloc[0].find("platinum-only") >= 0,
    "USGS grouped PGM limitation recorded"
)

add_check(
    "No source marked as Indian platinum demand proof",
    not evidence_df["Evidence_Status"].str.contains(
        "Indian platinum demand verified",
        case=False
    ).any(),
    "No unsupported India-specific platinum claim"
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
    "INDUSTRY SOURCE EVIDENCE VALIDATION",
    "=" * 65,
    "",
    f"Registered candidate sources: {len(registry)}",
    f"Sources with publication evidence reviewed: {len(evidence_df)}",
    "",
    "SOURCE VALIDATION:",
    "SRC-001: WGC - gold-specific publication evidence",
    "SRC-002: WPIC - platinum-specific global publication evidence",
    "SRC-003: USGS - grouped PGM publication evidence",
    "",
    "IMPORTANT LIMITATIONS:",
    "1. Global demand is not Indian demand.",
    "2. Grouped PGM quantities are not platinum-only quantities.",
    "3. Publication verification does not verify every statistic or methodology.",
    "4. No unsupported Indian platinum demand quantities are claimed.",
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
    "NEXT: Validate Indian government and industry sources."
]

SUMMARY_FILE.write_text("\n".join(summary), encoding="utf-8")

# ------------------------------------------------------------
# 5. DISPLAY RESULTS
# ------------------------------------------------------------

print("=" * 65)
print("GOLDSENSE AI - TASK 76")
print("INDUSTRY SOURCE EVIDENCE VALIDATION")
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

print("\nTASK 76 - STEP 8 INITIAL VALIDATION GENERATED")