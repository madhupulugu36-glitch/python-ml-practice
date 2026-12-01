
from pathlib import Path
import pandas as pd

# ============================================================
# TASK 81 - INDIA PLATINUM INDUSTRY DEMAND & USAGE ANALYSIS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs" / "industry_research" / "task81"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

REGISTER_FILE = OUTPUT_DIR / "81_india_platinum_evidence_register.csv"
QUALITY_FILE = OUTPUT_DIR / "81_india_platinum_evidence_quality_report.csv"
SUMMARY_FILE = OUTPUT_DIR / "81_india_platinum_evidence_summary.txt"

IBM_URL = (
    "https://ibm.gov.in/writereaddata/files/"
    "17690756386971f3b675b8aFINAL_IMYB2024_as_on_21.01.2026.pdf"
)

PGI_URL = "https://gjepc.org/solitaire/indias-platinum-jewellery-demand-defies-headwinds-grows-4-in-2025-pgi/"

NITI_URL = "https://www.niti.gov.in/node/2264"

# ------------------------------------------------------------
# 1. INDIA-SPECIFIC EVIDENCE REGISTER
# ------------------------------------------------------------

records = [
    {
        "Evidence_ID": "T81-001",
        "Industry": "Jewellery",
        "Metal": "Platinum",
        "Metric": "Platinum jewellery fabrication",
        "Period": "Calendar Year 2025",
        "Value": 280000,
        "Unit": "Ounces (as reported)",
        "Source_Name": "Platinum Guild International / GJEPC",
        "Source_URL": PGI_URL,
        "Source_Level": "Industry report",
        "Geographic_Scope": "India",
        "Evidence_Status": "Reported quantitative evidence",
        "Interpretation": "Indian platinum jewellery fabrication increased 4% to 280,000 troy ounces.",
        "Limitations": "Fabrication is not identical to domestic consumer demand. Exports are included in manufacturing activity."
    },
    {
        "Evidence_ID": "T81-002",
        "Industry": "Jewellery",
        "Metal": "Platinum",
        "Metric": "Domestic retail partner sales growth",
        "Period": "Calendar Year 2025",
        "Value": "10-15%",
        "Unit": "Reported growth range",
        "Source_Name": "Platinum Guild International / GJEPC",
        "Source_URL": PGI_URL,
        "Source_Level": "Industry report",
        "Geographic_Scope": "India",
        "Evidence_Status": "Reported qualitative market indicator",
        "Interpretation": "PGI retail partners reported domestic market growth.",
        "Limitations": "Partner-reported growth is not a nationwide retail-sales measurement."
    },
    {
        "Evidence_ID": "T81-003",
        "Industry": "Imports and supply",
        "Metal": "Platinum",
        "Metric": "Imports of platinum powder, unwrought and other forms",
        "Period": "Financial Year 2023-24",
        "Value": 5318,
        "Unit": "Kilograms",
        "Source_Name": "Indian Bureau of Mines - Indian Minerals Yearbook 2024",
        "Source_URL": IBM_URL,
        "Source_Level": "Government publication",
        "Geographic_Scope": "India",
        "Evidence_Status": "Reported quantitative evidence",
        "Interpretation": "IBM reports 5,318 kg of platinum powder, unwrought and other forms within imports of platinum alloys and related metals.",
        "Limitations": "This is an import measure, not domestic consumption or end-use demand."
    },
    {
        "Evidence_ID": "T81-004",
        "Industry": "Imports and supply",
        "Metal": "Other PGMs",
        "Metric": "Imports of other platinum-group metals",
        "Period": "Financial Year 2023-24",
        "Value": 5092,
        "Unit": "Kilograms",
        "Source_Name": "Indian Bureau of Mines - Indian Minerals Yearbook 2024",
        "Source_URL": IBM_URL,
        "Source_Level": "Government publication",
        "Geographic_Scope": "India",
        "Evidence_Status": "Reported quantitative evidence",
        "Interpretation": "IBM separately reports 5,092 kg of other platinum-group metals.",
        "Limitations": "Other PGMs are not platinum. Do not add this value to platinum-only imports."
    },
    {
        "Evidence_ID": "T81-005",
        "Industry": "Imports and supply",
        "Metal": "Platinum-clad base/precious metals",
        "Metric": "Imports of platinum-clad base/precious metals",
        "Period": "Financial Year 2023-24",
        "Value": 9315,
        "Unit": "Kilograms",
        "Source_Name": "Indian Bureau of Mines - Indian Minerals Yearbook 2024",
        "Source_URL": IBM_URL,
        "Source_Level": "Government publication",
        "Geographic_Scope": "India",
        "Evidence_Status": "Reported quantitative evidence",
        "Interpretation": "Imports increased 22% from 7,665 kg in FY 2022-23.",
        "Limitations": "This is a separate trade category and must not be treated as pure platinum imports."
    },
    {
        "Evidence_ID": "T81-006",
        "Industry": "Imports and supply",
        "Metal": "Platinum",
        "Metric": "Platinum powder imports",
        "Period": "Financial Year 2023-24",
        "Value": 250,
        "Unit": "Kilograms",
        "Source_Name": "Indian Bureau of Mines - Indian Minerals Yearbook 2024",
        "Source_URL": IBM_URL,
        "Source_Level": "Government publication",
        "Geographic_Scope": "India",
        "Evidence_Status": "Reported quantitative evidence",
        "Interpretation": (
            "IBM separately reports 250 kg of platinum powder imports. "
            "The relationship between this figure and the broader 5,318 kg "
            "platinum powder, unwrought and other forms category is not "
            "explicitly established in the source. Do not add the figures "
            "or assume they are nested without further classification evidence."
        ),
        "Limitations": (
        "The source does not explicitly establish whether the 250 kg "
        "is included in the 5,318 kg figure. Verify the classification "
        "before calculating combined platinum imports."
        )
    },
    {
        "Evidence_ID": "T81-007",
        "Industry": "Mineral resources",
        "Metal": "Combined PGMs",
        "Metric": "Estimated PGM resources",
        "Period": "As of 1 April 2020",
        "Value": 20.92,
        "Unit": "Tonnes",
        "Source_Name": "Indian Bureau of Mines - Indian Minerals Yearbook 2024",
        "Source_URL": IBM_URL,
        "Source_Level": "Government publication",
        "Geographic_Scope": "India",
        "Evidence_Status": "Reported resource estimate",
        "Interpretation": "Combined platinum-group-metal resources, including multiple PGM elements.",
        "Limitations": "Not platinum-only reserves, mine production or economically recoverable output."
    },
    {
        "Evidence_ID": "T81-008",
        "Industry": "Industrial and automotive",
        "Metal": "PGMs",
        "Metric": "Automotive catalysts and industrial applications",
        "Period": "General industry evidence",
        "Value": None,
        "Unit": "Not quantified",
        "Source_Name": "Indian Bureau of Mines - Indian Minerals Yearbook 2024",
        "Source_URL": IBM_URL,
        "Source_Level": "Government publication",
        "Geographic_Scope": "India",
        "Evidence_Status": "Qualitative application evidence",
        "Interpretation": "PGM applications include vehicle emission-control catalysts and industrial uses.",
        "Limitations": "PGM group applications must not be represented as platinum-only demand."
    },
    {
        "Evidence_ID": "T81-009",
        "Industry": "Electronics and medical",
        "Metal": "PGMs",
        "Metric": "Electronics, dental and medical applications",
        "Period": "General industry evidence",
        "Value": None,
        "Unit": "Not quantified",
        "Source_Name": "Indian Bureau of Mines - Indian Minerals Yearbook 2024",
        "Source_URL": IBM_URL,
        "Source_Level": "Government publication",
        "Geographic_Scope": "India",
        "Evidence_Status": "Qualitative application evidence",
        "Interpretation": "The IBM publication discusses PGM applications in electronics and medical fields.",
        "Limitations": "Individual platinum demand for electronics, dental and medical applications is not established by this record."
    },
    {
        "Evidence_ID": "T81-010",
        "Industry": "Overall demand",
        "Metal": "Platinum",
        "Metric": "India platinum demand profile",
        "Period": "Published 2025",
        "Value": None,
        "Unit": "Not quantified",
        "Source_Name": "NITI Aayog - Trade Watch",
        "Source_URL": NITI_URL,
        "Source_Level": "Government publication",
        "Geographic_Scope": "India",
        "Evidence_Status": "Qualitative demand evidence",
        "Interpretation": "NITI Aayog identifies domestic jewellery demand as a major driver of India's platinum demand.",
        "Limitations": "This statement does not provide a complete numerical industry-wise demand breakdown."
    },
    {
        "Evidence_ID": "T81-011",
        "Industry": "Automotive catalyst recycling",
        "Metal": "Platinum, palladium and rhodium",
        "Metric": "Government-supported spent autocatalyst recovery research",
        "Period": "2025",
        "Value": None,
        "Unit": "Research project - not quantified",
        "Source_Name": "Joint Advanced Technology Programme / Ministry of Mines",
        "Source_URL": "https://jnarddc.gov.in/Files/Admin/Approved%20Minutes%20of%2027th%20PERC%20meeting%20held%20on%2018-19.07.2025.pdf",
        "Source_Level": "Government project evaluation record",
        "Geographic_Scope": "India",
        "Evidence_Status": "Unverified - source URL returned 404",
        "Interpretation": "A project was recommended to develop recovery technology for platinum, palladium and rhodium from spent automobile catalytic converters.",
        "Limitations": "Project approval does not establish commercial operation, actual recovery, recovery efficiency or annual recovered metal quantity."
    },
    {
        "Evidence_ID": "T81-012",
        "Industry": "Industrial catalyst and chemical waste recycling",
        "Metal": "Platinum and other precious metals",
        "Metric": "Documented precious-metal recovery process",
        "Period": "CPCB guidance - 2016",
        "Value": None,
        "Unit": "Process evidence - not quantified",
        "Source_Name": "Central Pollution Control Board",
        "Source_URL": "https://tnpcb.gov.in/PDF/Waste_Mngt/HazardousWaste/Guidelines_and_Documents/sops/SOP44.pdf",
        "Source_Level": "Government technical guidance",
        "Geographic_Scope": "India",
        "Evidence_Status": "Qualitative recovery-process evidence",
        "Interpretation": "CPCB guidance describes recovery of platinum and other precious metals from spent catalysts and platinum-containing chemical sludge.",
        "Limitations": "A documented recovery process does not establish the number of operating facilities, actual annual recovery or platinum-specific output."
    },
    {
        "Evidence_ID": "T81-013",
        "Industry": "Hydrogen and fuel cells",
        "Metal": "Platinum",
        "Metric": "Indigenous platinum-based fuel-cell electrocatalyst development",
        "Period": "2022",
        "Value": None,
        "Unit": "Technology development - not quantified",
        "Source_Name": "Press Information Bureau / Department of Science and Technology / ARCI",
        "Source_URL": "https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=1808266&lang=2&reg=48",
        "Source_Level": "Government research and technology-transfer announcement",
        "Geographic_Scope": "India",
        "Evidence_Status": "Research and development evidence",
        "Interpretation": "ARCI developed a platinum-based electrocatalyst for fuel cells. PIB reported an industry partner was in the process of acquiring ARCI know-how for manufacturing.",
        "Limitations": "Technology development and proposed know-how transfer do not establish commercial production, platinum consumption or annual fuel-cell demand."
    },
]

df = pd.DataFrame(records)
df.to_csv(REGISTER_FILE, index=False, encoding="utf-8-sig")

# ------------------------------------------------------------
# 2. DATA QUALITY CHECKS
# ------------------------------------------------------------

checks = []

def add_check(name, condition, details):
    checks.append({
        "Check": name,
        "Status": "PASS" if condition else "FAIL",
        "Details": details
    })

add_check(
    "Unique evidence IDs",
    df["Evidence_ID"].is_unique,
    f"{df['Evidence_ID'].nunique()} unique IDs"
)

add_check(
    "All source names recorded",
    df["Source_Name"].notna().all(),
    "Every record has a source name"
)

add_check(
    "All source URLs recorded",
    df["Source_URL"].notna().all(),
    "Every record has a source URL"
)

add_check(
    "India geographic scope",
    (df["Geographic_Scope"] == "India").all(),
    "All records identify India as geographic scope"
)

add_check(
    "No unsupported numeric values",
    df.loc[df["Evidence_Status"].str.contains("Qualitative"), "Value"].isna().all(),
    "Qualitative records do not contain invented numeric values"
)

add_check(
    "PGM group distinguished from platinum",
    df.loc[df["Metal"] == "Other PGMs", "Value"].notna().all()
    and df.loc[df["Metal"] == "Combined PGMs", "Value"].notna().all(),
    "Other PGMs and combined PGM resources are separately classified"
)

add_check(
    "Limitations recorded",
    df["Limitations"].notna().all() and (df["Limitations"].str.len() > 0).all(),
    "Every record contains an interpretation limitation"
)

add_check(
    "No missing evidence IDs",
    df["Evidence_ID"].notna().all(),
    "All records have evidence identifiers"
)

add_check(
    "Platinum powder category overlap flagged",
    "relationship between this figure and the broader 5,318 kg" in df.loc[
        df["Evidence_ID"] == "T81-006", "Interpretation"
    ].iloc[0],
    "Relationship between 250 kg and 5,318 kg is unconfirmed"
)

add_check(
    "Three new industry evidence records present",
    {"T81-011", "T81-012", "T81-013"}.issubset(
        set(df["Evidence_ID"])
    ),
    "Automotive recycling, industrial recovery and fuel-cell R&D records exist"
)

add_check(
    "New research records contain no invented quantities",
    df.loc[
        df["Evidence_ID"].isin(["T81-011", "T81-012", "T81-013"]),
        "Value"
    ].isna().all(),
    "New research records contain no unsupported numeric values"
)

quality_df = pd.DataFrame(checks)
quality_df.to_csv(QUALITY_FILE, index=False, encoding="utf-8-sig")

# ------------------------------------------------------------
# 3. SUMMARY REPORT
# ------------------------------------------------------------

passed = (quality_df["Status"] == "PASS").sum()
failed = (quality_df["Status"] == "FAIL").sum()

summary = f"""
TASK 81 - INDIA PLATINUM INDUSTRY DEMAND & USAGE ANALYSIS
=========================================================

Report date: 2026-12-01
Evidence records: {len(df)}
India-specific records: {(df['Geographic_Scope'] == 'India').sum()}

KEY EVIDENCE

1. JEWELLERY
2025 platinum jewellery fabrication: 280,000 ounces (as reported).
Reported growth: 4%.
PGI retail partners reported domestic sales growth of 10-15%.

Important: fabrication is not identical to domestic consumption.

2. IMPORTS AND SUPPLY - FY 2023-24
Platinum powder, unwrought and other forms: 5,318 kg.
Other platinum-group metals: 5,092 kg.
Platinum-clad base/precious metals: 9,315 kg.
Platinum powder imports: 250 kg.

Important:
- The relationship between 250 kg and 5,318 kg is unconfirmed.
- Do not assume the 250 kg is included in or additional to 5,318 kg.
- Do not add overlapping categories without checking the source tables.


3. MINERAL RESOURCES
Combined PGM resources: 20.92 tonnes as of 1 April 2020.
This is not a platinum-only resource or production figure.

4. INDUSTRIAL APPLICATIONS
IBM identifies PGM applications in automotive catalysts,
electronics, medical and industrial sectors.

Platinum-specific demand by individual Indian industry
has not yet been quantified in this evidence register.

5. MEDICAL AND ELECTRONICS
Qualitative applications are recorded.
No unsupported India-specific platinum demand values added.

6. OVERALL DEMAND
NITI Aayog identifies domestic jewellery demand as a major
driver of India's platinum demand.

7. RECYCLING AND TECHNOLOGY DEVELOPMENT
- Government-supported research on spent automotive catalyst recovery.
- CPCB-documented precious-metal recovery processes.
- ARCI indigenous platinum-based fuel-cell electrocatalyst development.

Important: These records establish research and technical capabilities,
not commercial recovery volumes or measured platinum consumption.

RESEARCH LIMITATIONS
- Jewellery fabrication is not domestic retail consumption.
- Import quantities are not equivalent to final domestic demand.
- Other PGMs must not be counted as platinum.
- Combined PGM resources are not platinum-only resources.
- Imports and exports must be reconciled before calculating
  domestic supply or import dependence.
- No India-specific annual platinum recycling quantity is
  established in this initial register.
- No India-specific automotive, electronics or medical
  platinum demand quantity is established here.
- Automotive recycling projects and industrial recovery
  processes do not establish actual annual recovery volumes.
- The source URL for the government-supported automotive
  catalyst recovery project returned 404 and remains unverified.
- Fuel-cell electrocatalyst development does not establish
  commercial platinum consumption.
- Structural quality checks do not independently revalidate
  the original publications.

QUALITY CHECKS
Passed: {passed}
Failed: {failed}

Overall status: {"PASS" if failed == 0 else "REVIEW REQUIRED"}

NEXT RESEARCH AREAS
1. India automotive catalyst demand.
2. India platinum jewellery exports and domestic retail.
3. Platinum recycling and recovery.
4. Platinum-specific imports and exports by HS code.
5. Domestic exploration, resources and mine production.
6. Hydrogen, fuel cells and industrial applications.
"""

SUMMARY_FILE.write_text(summary.strip(), encoding="utf-8")

# ------------------------------------------------------------
# 4. DISPLAY RESULTS
# ------------------------------------------------------------

print("\nTASK 81 - INDIA PLATINUM INDUSTRY ANALYSIS")
print("=" * 55)

print(f"\nEvidence records: {len(df)}")
print("\nEvidence register:")
print(df[["Evidence_ID", "Industry", "Metric", "Value", "Unit"]].to_string(index=False))

print("\nQuality report:")
print(quality_df.to_string(index=False))

print(f"\nQuality checks: {passed} PASS / {failed} FAIL")

print("\nOUTPUT FILES")
print(REGISTER_FILE)
print(QUALITY_FILE)
print(SUMMARY_FILE)

print("\nTASK 81 INITIAL EVIDENCE REGISTER COMPLETED")