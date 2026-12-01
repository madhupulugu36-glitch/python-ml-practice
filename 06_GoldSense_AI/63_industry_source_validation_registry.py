
from pathlib import Path
import pandas as pd

# ============================================================
# GOLDSENSE AI - TASK 76
# INDUSTRY SOURCE VALIDATION REGISTRY
# ============================================================

PROJECT_DIR = Path(__file__).resolve().parent

INPUT_FILE = (
    PROJECT_DIR
    / "outputs"
    / "industry_research"
    / "62_industry_identification_inventory.csv"
)

OUTPUT_DIR = PROJECT_DIR / "outputs" / "industry_research"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "63_industry_source_validation_registry.csv"
QUALITY_FILE = OUTPUT_DIR / "63_industry_source_validation_quality_report.csv"
SUMMARY_FILE = OUTPUT_DIR / "63_industry_source_validation_summary.txt"

# ------------------------------------------------------------
# 1. READ INDUSTRY INVENTORY
# ------------------------------------------------------------

if not INPUT_FILE.exists():
    raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

industries = pd.read_csv(INPUT_FILE)

# ------------------------------------------------------------
# 2. SOURCE REGISTRY
# Each source is a candidate for investigation.
# URLs and evidence availability must be verified separately.
# ------------------------------------------------------------

sources = [
    {
        "Source_ID": "SRC-001",
        "Source_Name": "World Gold Council",
        "Official_URL": "https://www.gold.org/",
        "Source_Type": "Industry research organisation",
        "Metal_Coverage": "Gold",
        "Evidence_Area": "Jewellery; investment; technology; recycling; demand",
        "Geographic_Coverage": "Global and selected country reports",
        "India_Relevance": "High",
        "Evidence_Status": "Candidate - report verification pending",
        "Limitations": "Check report period, methodology and India-specific coverage"
    },
    {
        "Source_ID": "SRC-002",
        "Source_Name": "World Platinum Investment Council",
        "Official_URL": "https://platinuminvestment.com/",
        "Source_Type": "Industry research organisation",
        "Metal_Coverage": "Platinum",
        "Evidence_Area": "Automotive; jewellery; investment; industrial demand; recycling",
        "Geographic_Coverage": "Global and selected country reports",
        "India_Relevance": "To be validated",
        "Evidence_Status": "Candidate - report verification pending",
        "Limitations": "Global platinum demand is not Indian demand; review methodology"
    },
    {
        "Source_ID": "SRC-003",
        "Source_Name": "United States Geological Survey",
        "Official_URL": "https://www.usgs.gov/",
        "Source_Type": "Government geological research agency",
        "Metal_Coverage": "Gold and platinum-group metals",
        "Evidence_Area": "Mineral production; reserves; mining; uses; trade",
        "Geographic_Coverage": "Global and country-level mineral information",
        "India_Relevance": "Medium",
        "Evidence_Status": "Candidate - publication verification pending",
        "Limitations": "Platinum-group metal statistics may combine multiple metals"
    },
    {
        "Source_ID": "SRC-004",
        "Source_Name": "Indian Bureau of Mines",
        "Official_URL": "https://ibm.gov.in/",
        "Source_Type": "Indian government mining agency",
        "Metal_Coverage": "Gold and minerals; platinum coverage to be checked",
        "Evidence_Area": "Mining; production; mineral statistics; mineral policy",
        "Geographic_Coverage": "India",
        "India_Relevance": "High",
        "Evidence_Status": "Candidate - data availability pending",
        "Limitations": "Verify whether platinum is reported separately"
    },
    {
        "Source_ID": "SRC-005",
        "Source_Name": "Directorate General of Commercial Intelligence and Statistics",
        "Official_URL": "https://www.dgciskol.gov.in/",
        "Source_Type": "Indian government trade statistics agency",
        "Metal_Coverage": "Gold and platinum trade codes to be identified",
        "Evidence_Area": "Imports; exports; trade quantities; trade values",
        "Geographic_Coverage": "India",
        "India_Relevance": "High",
        "Evidence_Status": "Candidate - HS code verification pending",
        "Limitations": "Check metal-specific HS codes, units and reporting periods"
    },
    {
        "Source_ID": "SRC-006",
        "Source_Name": "Reserve Bank of India",
        "Official_URL": "https://www.rbi.org.in/",
        "Source_Type": "Indian central bank",
        "Metal_Coverage": "Gold; platinum coverage to be checked",
        "Evidence_Area": "Gold reserves; foreign exchange; financial markets; economic data",
        "Geographic_Coverage": "India",
        "India_Relevance": "High",
        "Evidence_Status": "Candidate - relevant publication verification pending",
        "Limitations": "Do not treat central-bank gold reserves as total private investment demand"
    },
    {
        "Source_ID": "SRC-007",
        "Source_Name": "Ministry of Electronics and Information Technology",
        "Official_URL": "https://www.meity.gov.in/",
        "Source_Type": "Indian government ministry",
        "Metal_Coverage": "Gold and platinum applications to be checked",
        "Evidence_Area": "Electronics; semiconductors; manufacturing policy",
        "Geographic_Coverage": "India",
        "India_Relevance": "Medium",
        "Evidence_Status": "Candidate - metal-specific evidence pending",
        "Limitations": "General electronics policy does not establish precious-metal demand"
    },
    {
        "Source_ID": "SRC-008",
        "Source_Name": "Society of Indian Automobile Manufacturers",
        "Official_URL": "https://www.siam.in/",
        "Source_Type": "Indian automotive industry association",
        "Metal_Coverage": "Platinum application to be checked",
        "Evidence_Area": "Vehicle production; sales; automotive industry trends",
        "Geographic_Coverage": "India",
        "India_Relevance": "High",
        "Evidence_Status": "Candidate - metal-specific evidence pending",
        "Limitations": "Vehicle production figures do not directly measure platinum loading"
    },
    {
        "Source_ID": "SRC-009",
        "Source_Name": "Ministry of Chemicals and Fertilizers",
        "Official_URL": "https://chemicals.gov.in/",
        "Source_Type": "Indian government ministry",
        "Metal_Coverage": "Gold and platinum applications to be checked",
        "Evidence_Area": "Chemicals; petrochemicals; industrial policy",
        "Geographic_Coverage": "India",
        "India_Relevance": "Medium",
        "Evidence_Status": "Candidate - metal-specific evidence pending",
        "Limitations": "General chemical industry data may not identify catalyst metal consumption"
    },
    {
        "Source_ID": "SRC-010",
        "Source_Name": "Central Pollution Control Board",
        "Official_URL": "https://cpcb.nic.in/",
        "Source_Type": "Indian government environmental agency",
        "Metal_Coverage": "Gold and platinum recovery to be checked",
        "Evidence_Area": "E-waste; recycling; environmental regulation",
        "Geographic_Coverage": "India",
        "India_Relevance": "High",
        "Evidence_Status": "Candidate - recovery evidence pending",
        "Limitations": "E-waste quantities do not directly establish recovered gold or platinum quantities"
    },
    {
        "Source_ID": "SRC-011",
        "Source_Name": "Ministry of New and Renewable Energy",
        "Official_URL": "https://mnre.gov.in/",
        "Source_Type": "Indian government ministry",
        "Metal_Coverage": "Platinum application to be checked",
        "Evidence_Area": "Hydrogen; fuel cells; renewable energy policy",
        "Geographic_Coverage": "India",
        "India_Relevance": "Medium",
        "Evidence_Status": "Candidate - commercial demand verification pending",
        "Limitations": "Hydrogen policy or projects do not prove platinum demand"
    },
    {
        "Source_ID": "SRC-012",
        "Source_Name": "Defence Research and Development Organisation",
        "Official_URL": "https://www.drdo.gov.in/",
        "Source_Type": "Indian government research organisation",
        "Metal_Coverage": "Gold and platinum applications to be checked",
        "Evidence_Area": "Defence materials; electronics; advanced technologies",
        "Geographic_Coverage": "India",
        "India_Relevance": "Medium",
        "Evidence_Status": "Candidate - public evidence verification pending",
        "Limitations": "Public information may not disclose material quantities or procurement details"
    },
    {
        "Source_ID": "SRC-013",
        "Source_Name": "Indian Space Research Organisation",
        "Official_URL": "https://www.isro.gov.in/",
        "Source_Type": "Indian government space research organisation",
        "Metal_Coverage": "Gold and platinum applications to be checked",
        "Evidence_Area": "Spacecraft materials; electronics; engineering",
        "Geographic_Coverage": "India",
        "India_Relevance": "Medium",
        "Evidence_Status": "Candidate - public evidence verification pending",
        "Limitations": "Technical application evidence does not establish annual metal demand"
    },
    {
        "Source_ID": "SRC-014",
        "Source_Name": "Bureau of Indian Standards",
        "Official_URL": "https://www.bis.gov.in/",
        "Source_Type": "Indian national standards body",
        "Metal_Coverage": "Gold and platinum standards to be checked",
        "Evidence_Area": "Purity; product standards; hallmarking; quality requirements",
        "Geographic_Coverage": "India",
        "India_Relevance": "High",
        "Evidence_Status": "Candidate - relevant standard verification pending",
        "Limitations": "Standards establish specifications, not market demand"
    },
    {
        "Source_ID": "SRC-015",
        "Source_Name": "Ministry of Commerce and Industry",
        "Official_URL": "https://www.commerce.gov.in/",
        "Source_Type": "Indian government ministry",
        "Metal_Coverage": "Gold and platinum trade policy",
        "Evidence_Area": "Import policy; export policy; trade regulations",
        "Geographic_Coverage": "India",
        "India_Relevance": "High",
        "Evidence_Status": "Candidate - policy verification pending",
        "Limitations": "Policy documents do not automatically provide trade quantities"
    },
    {
        "Source_ID": "SRC-016",
        "Source_Name": "Gem and Jewellery Export Promotion Council",
        "Official_URL": "https://gjepc.org/",
        "Source_Type": "Indian industry export promotion council",
        "Metal_Coverage": "Gold and platinum jewellery",
        "Evidence_Area": "Jewellery manufacturing; exports; industry trends",
        "Geographic_Coverage": "India and international trade",
        "India_Relevance": "High",
        "Evidence_Status": "Candidate - report verification pending",
        "Limitations": "Jewellery export values do not necessarily equal metal consumption"
    },
    {
        "Source_ID": "SRC-017",
        "Source_Name": "India Gold Policy Centre",
        "Official_URL": "https://igpc.iima.ac.in/",
        "Source_Type": "Indian academic research centre",
        "Metal_Coverage": "Gold",
        "Evidence_Area": "Indian gold market; jewellery; investment; policy",
        "Geographic_Coverage": "India",
        "India_Relevance": "High",
        "Evidence_Status": "Candidate - publication verification pending",
        "Limitations": "Gold-focused research; do not use as platinum evidence"
    }
]

source_df = pd.DataFrame(sources)

# ------------------------------------------------------------
# 3. SOURCE-TO-INDUSTRY MAPPING
# Candidate mapping only; detailed evidence still pending.
# ------------------------------------------------------------

mapping = [
    ("IND-001", "SRC-001", "Gold and platinum jewellery demand"),
    ("IND-001", "SRC-002", "Platinum jewellery demand"),
    ("IND-001", "SRC-016", "Indian jewellery manufacturing and exports"),
    ("IND-001", "SRC-017", "Indian gold jewellery market"),
    ("IND-002", "SRC-001", "Gold investment demand"),
    ("IND-002", "SRC-002", "Platinum investment demand"),
    ("IND-002", "SRC-006", "Indian official gold reserves and financial context"),
    ("IND-003", "SRC-001", "Gold electronics applications"),
    ("IND-003", "SRC-002", "Platinum industrial applications"),
    ("IND-003", "SRC-007", "Indian electronics and semiconductor context"),
    ("IND-003", "SRC-003", "Global metal applications"),
    ("IND-004", "SRC-002", "Platinum automotive demand"),
    ("IND-004", "SRC-008", "Indian vehicle production and industry context"),
    ("IND-004", "SRC-003", "Global platinum automotive applications"),
    ("IND-005", "SRC-002", "Platinum chemical catalyst applications"),
    ("IND-005", "SRC-003", "Global platinum applications"),
    ("IND-005", "SRC-009", "Indian chemicals and petrochemicals context"),
    ("IND-006", "SRC-002", "Platinum glass and fiberglass applications"),
    ("IND-006", "SRC-003", "Global platinum applications"),
    ("IND-007", "SRC-001", "Gold medical and technology applications"),
    ("IND-007", "SRC-002", "Platinum medical applications"),
    ("IND-007", "SRC-003", "Global metal applications"),
    ("IND-008", "SRC-003", "Precious-metal catalyst applications"),
    ("IND-008", "SRC-009", "Indian pharmaceutical industry context"),
    ("IND-009", "SRC-002", "Platinum hydrogen and fuel-cell applications"),
    ("IND-009", "SRC-011", "Indian hydrogen policy and projects"),
    ("IND-009", "SRC-003", "Global platinum applications"),
    ("IND-010", "SRC-012", "Indian defence research context"),
    ("IND-010", "SRC-013", "Indian space research context"),
    ("IND-010", "SRC-003", "Global metal applications"),
    ("IND-011", "SRC-001", "Gold industrial applications"),
    ("IND-011", "SRC-002", "Platinum industrial applications"),
    ("IND-011", "SRC-003", "Global metal applications"),
    ("IND-011", "SRC-014", "Indian standards and material specifications"),
]

mapping_df = pd.DataFrame(
    mapping,
    columns=["Industry_ID", "Source_ID", "Research_Purpose"]
)

# ------------------------------------------------------------
# 4. QUALITY CHECKS
# ------------------------------------------------------------

checks = []

def add_check(name, passed, details):
    checks.append({
        "Check_Name": name,
        "Status": "PASS" if passed else "FAIL",
        "Details": str(details)
    })

add_check(
    "Industry inventory loaded",
    len(industries) == 11,
    f"Industry rows: {len(industries)}"
)

add_check(
    "Unique source IDs",
    source_df["Source_ID"].is_unique,
    f"Unique sources: {source_df['Source_ID'].nunique()}"
)

add_check(
    "Unique source names",
    source_df["Source_Name"].is_unique,
    f"Unique names: {source_df['Source_Name'].nunique()}"
)

add_check(
    "No missing source fields",
    not source_df.isna().any().any(),
    f"Missing cells: {int(source_df.isna().sum().sum())}"
)

add_check(
    "Valid source mapping IDs",
    mapping_df["Industry_ID"].isin(industries["Industry_ID"]).all()
    and mapping_df["Source_ID"].isin(source_df["Source_ID"]).all(),
    f"Mapping rows: {len(mapping_df)}"
)

add_check(
    "No duplicate industry-source mappings",
    not mapping_df.duplicated(["Industry_ID", "Source_ID"]).any(),
    f"Duplicate mappings: {int(mapping_df.duplicated(['Industry_ID', 'Source_ID']).sum())}"
)

add_check(
    "All industries have candidate sources",
    set(industries["Industry_ID"]) == set(mapping_df["Industry_ID"]),
    f"Mapped industries: {mapping_df['Industry_ID'].nunique()}"
)

add_check(
    "All candidate sources marked pending",
    source_df["Evidence_Status"].str.startswith("Candidate").all(),
    "No source is incorrectly labelled verified"
)

quality_df = pd.DataFrame(checks)

# ------------------------------------------------------------
# 5. SUMMARY
# ------------------------------------------------------------

summary_lines = [
    "GOLDSENSE AI - TASK 76",
    "INDUSTRY SOURCE VALIDATION REGISTRY",
    "=" * 65,
    "",
    f"Industries covered: {len(industries)}",
    f"Candidate sources registered: {len(source_df)}",
    f"Industry-source mappings: {len(mapping_df)}",
    "",
    "IMPORTANT:",
    "All registered sources are candidates, not verified evidence.",
    "Official URLs are starting points and must be checked.",
    "Source publication, date, metal coverage and methodology",
    "must be verified before using any statistic in the research.",
    "",
    "Do not treat global demand as Indian demand.",
    "Do not combine platinum with other PGMs unless the source",
    "clearly separates platinum quantities.",
    "Do not infer metal consumption from general industry output.",
    "",
    "QUALITY CHECKS:"
]

for _, row in quality_df.iterrows():
    summary_lines.append(
        f"{row['Check_Name']}: {row['Status']} - {row['Details']}"
    )

all_passed = (quality_df["Status"] == "PASS").all()
summary_lines += [
    "",
    f"ALL STRUCTURAL CHECKS PASSED: {all_passed}",
    "",
    "This registry validates structure and candidate mappings only.",
    "It does not validate the factual accuracy of industry applications."
]

# ------------------------------------------------------------
# 6. SAVE OUTPUTS
# ------------------------------------------------------------

source_df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")
mapping_df.to_csv(
    OUTPUT_DIR / "63_industry_source_mapping.csv",
    index=False,
    encoding="utf-8-sig"
)
quality_df.to_csv(QUALITY_FILE, index=False, encoding="utf-8-sig")

SUMMARY_FILE.write_text(
    "\n".join(summary_lines),
    encoding="utf-8"
)

print("=" * 65)
print("GOLDSENSE AI - TASK 76")
print("INDUSTRY SOURCE VALIDATION REGISTRY")
print("=" * 65)

print(f"\nINDUSTRIES: {len(industries)}")
print(f"CANDIDATE SOURCES: {len(source_df)}")
print(f"INDUSTRY-SOURCE MAPPINGS: {len(mapping_df)}")

print("\nSOURCE TYPE SUMMARY:")
print(source_df["Source_Type"].value_counts().to_string())

print("\nQUALITY CHECK RESULTS:")
print(quality_df.to_string(index=False))

print(f"\nALL CHECKS PASSED: {all_passed}")

print("\nOUTPUT FILES:")
print(OUTPUT_FILE)
print(OUTPUT_DIR / "63_industry_source_mapping.csv")
print(QUALITY_FILE)
print(SUMMARY_FILE)

print("\nTASK 76 - STEP 4 REGISTRY GENERATED")