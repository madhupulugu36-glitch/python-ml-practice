
from pathlib import Path
import pandas as pd

# ============================================================
# GOLDSENSE AI - TASK 76
# SUPPLY-CHAIN SOURCE MAPPING
# ============================================================

PROJECT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = PROJECT_DIR / "outputs" / "industry_research"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

ACTIVITY_FILE = OUTPUT_DIR / "62_industry_supply_chain_inventory.csv"
SOURCE_FILE = OUTPUT_DIR / "63_industry_source_validation_registry.csv"

OUTPUT_FILE = OUTPUT_DIR / "64_supply_chain_source_mapping.csv"
QUALITY_FILE = OUTPUT_DIR / "64_supply_chain_source_mapping_quality_report.csv"
SUMMARY_FILE = OUTPUT_DIR / "64_supply_chain_source_mapping_summary.txt"

# ------------------------------------------------------------
# 1. LOAD INPUTS
# ------------------------------------------------------------

for file_path in [ACTIVITY_FILE, SOURCE_FILE]:
    if not file_path.exists():
        raise FileNotFoundError(f"Required input not found: {file_path}")

activities = pd.read_csv(ACTIVITY_FILE)
sources = pd.read_csv(SOURCE_FILE)

# ------------------------------------------------------------
# 2. SUPPLY-CHAIN SOURCE MAPPING
# Candidate mappings only; evidence verification is pending.
# ------------------------------------------------------------

mapping = [
    {
        "Activity_ID": "SUP-001",
        "Source_ID": "SRC-004",
        "Research_Purpose": "Indian gold and mineral production; check separate platinum reporting"
    },
    {
        "Activity_ID": "SUP-001",
        "Source_ID": "SRC-003",
        "Research_Purpose": "Global gold and platinum mineral production and reserves"
    },
    {
        "Activity_ID": "SUP-001",
        "Source_ID": "SRC-002",
        "Research_Purpose": "Platinum supply and mining context"
    },
    {
        "Activity_ID": "SUP-002",
        "Source_ID": "SRC-014",
        "Research_Purpose": "Indian precious-metal purity and product standards"
    },
    {
        "Activity_ID": "SUP-002",
        "Source_ID": "SRC-001",
        "Research_Purpose": "Gold refining and responsible supply-chain context"
    },
    {
        "Activity_ID": "SUP-002",
        "Source_ID": "SRC-002",
        "Research_Purpose": "Platinum refining and supply-chain context"
    },
    {
        "Activity_ID": "SUP-003",
        "Source_ID": "SRC-010",
        "Research_Purpose": "Indian e-waste and recycling policy; recovered metal quantities need separate evidence"
    },
    {
        "Activity_ID": "SUP-003",
        "Source_ID": "SRC-001",
        "Research_Purpose": "Gold recycling and recycled gold market estimates"
    },
    {
        "Activity_ID": "SUP-003",
        "Source_ID": "SRC-002",
        "Research_Purpose": "Platinum recycling and recovery estimates"
    },
    {
        "Activity_ID": "SUP-003",
        "Source_ID": "SRC-003",
        "Research_Purpose": "Global precious-metal recycling and supply context"
    },
    {
        "Activity_ID": "SUP-004",
        "Source_ID": "SRC-005",
        "Research_Purpose": "Indian gold and platinum import-export quantities and values"
    },
    {
        "Activity_ID": "SUP-004",
        "Source_ID": "SRC-015",
        "Research_Purpose": "Indian precious-metal trade policy and import-export rules"
    },
    {
        "Activity_ID": "SUP-004",
        "Source_ID": "SRC-001",
        "Research_Purpose": "Gold trade and market context"
    },
    {
        "Activity_ID": "SUP-004",
        "Source_ID": "SRC-002",
        "Research_Purpose": "Platinum trade and supply context"
    },
    {
        "Activity_ID": "SUP-005",
        "Source_ID": "SRC-006",
        "Research_Purpose": "Indian financial-market and official gold reserve context"
    },
    {
        "Activity_ID": "SUP-005",
        "Source_ID": "SRC-001",
        "Research_Purpose": "Indian and global gold market information"
    },
    {
        "Activity_ID": "SUP-005",
        "Source_ID": "SRC-002",
        "Research_Purpose": "Platinum bullion and investment market context"
    },
    {
        "Activity_ID": "SUP-006",
        "Source_ID": "SRC-016",
        "Research_Purpose": "Indian jewellery manufacturing and export industry"
    },
    {
        "Activity_ID": "SUP-006",
        "Source_ID": "SRC-001",
        "Research_Purpose": "Gold jewellery demand and manufacturing context"
    },
    {
        "Activity_ID": "SUP-006",
        "Source_ID": "SRC-002",
        "Research_Purpose": "Platinum jewellery demand and manufacturing context"
    },
    {
        "Activity_ID": "SUP-006",
        "Source_ID": "SRC-017",
        "Research_Purpose": "Indian gold jewellery market research"
    },
]

mapping_df = pd.DataFrame(mapping)

# ------------------------------------------------------------
# 3. ADD IBJA AS A SEPARATE CANDIDATE SOURCE
# Do not assume historical data access or permission.
# ------------------------------------------------------------

ibja = {
    "Source_ID": "SRC-018",
    "Source_Name": "India Bullion and Jewellers Association",
    "Official_URL": "https://ibja.co/",
    "Source_Type": "Indian bullion and jewellery industry association",
    "Metal_Coverage": "Gold and platinum rates; historical platinum coverage to be checked",
    "Evidence_Area": "Daily benchmark rates; bullion market; precious-metal rates",
    "Geographic_Coverage": "India",
    "India_Relevance": "High",
    "Evidence_Status": "Candidate - public rate and historical access verification pending",
    "Limitations": "Published rates do not guarantee free historical data access or reuse permission"
}

# ------------------------------------------------------------
# 4. IBJA MAPPING
# ------------------------------------------------------------

ibja_mapping = [
    {
        "Activity_ID": "SUP-002",
        "Source_ID": "SRC-018",
        "Research_Purpose": "Indian bullion rate and precious-metal refining-market context"
    },
    {
        "Activity_ID": "SUP-005",
        "Source_ID": "SRC-018",
        "Research_Purpose": "Indian gold and platinum published bullion rates"
    },
    {
        "Activity_ID": "SUP-006",
        "Source_ID": "SRC-018",
        "Research_Purpose": "Indian jewellery market benchmark-rate context"
    }
]

mapping_df = pd.concat(
    [mapping_df, pd.DataFrame(ibja_mapping)],
    ignore_index=True
)

source_df = pd.concat(
    [sources, pd.DataFrame([ibja])],
    ignore_index=True
)

# ------------------------------------------------------------
# 5. QUALITY CHECKS
# ------------------------------------------------------------

checks = []

def add_check(name, passed, details):
    checks.append({
        "Check_Name": name,
        "Status": "PASS" if passed else "FAIL",
        "Details": str(details)
    })

add_check(
    "Six supply-chain activities loaded",
    len(activities) == 6,
    f"Activities: {len(activities)}"
)

add_check(
    "Unique activity IDs",
    activities["Activity_ID"].is_unique,
    f"Unique activity IDs: {activities['Activity_ID'].nunique()}"
)

add_check(
    "Unique source IDs in expanded registry",
    source_df["Source_ID"].is_unique,
    f"Unique source IDs: {source_df['Source_ID'].nunique()}"
)

add_check(
    "All mapping activity IDs valid",
    mapping_df["Activity_ID"].isin(activities["Activity_ID"]).all(),
    f"Mapping rows: {len(mapping_df)}"
)

add_check(
    "All mapping source IDs valid",
    mapping_df["Source_ID"].isin(source_df["Source_ID"]).all(),
    "Every mapping source exists in registry"
)

add_check(
    "No duplicate activity-source pairs",
    not mapping_df.duplicated(["Activity_ID", "Source_ID"]).any(),
    f"Duplicates: {int(mapping_df.duplicated(['Activity_ID', 'Source_ID']).sum())}"
)

add_check(
    "All activities have candidate sources",
    set(activities["Activity_ID"]) == set(mapping_df["Activity_ID"]),
    f"Mapped activities: {mapping_df['Activity_ID'].nunique()}"
)

add_check(
    "IBJA source marked pending",
    source_df.loc[
        source_df["Source_ID"] == "SRC-018",
        "Evidence_Status"
    ].iloc[0].startswith("Candidate"),
    "IBJA is not labelled as verified"
)

quality_df = pd.DataFrame(checks)

# ------------------------------------------------------------
# 6. SAVE OUTPUTS
# ------------------------------------------------------------

source_df.to_csv(
    OUTPUT_DIR / "64_expanded_source_registry.csv",
    index=False,
    encoding="utf-8-sig"
)

mapping_df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

quality_df.to_csv(
    QUALITY_FILE,
    index=False,
    encoding="utf-8-sig"
)

all_passed = (quality_df["Status"] == "PASS").all()

summary_lines = [
    "GOLDSENSE AI - TASK 76",
    "SUPPLY-CHAIN SOURCE MAPPING",
    "=" * 65,
    "",
    f"Supply-chain activities: {len(activities)}",
    f"Registered candidate sources: {len(source_df)}",
    f"Supply-chain source mappings: {len(mapping_df)}",
    "",
    "IBJA is included as a candidate source only.",
    "Its public rates, historical availability and reuse permissions",
    "must be checked independently.",
    "",
    "All mappings are research candidates, not verified evidence.",
    "",
    "QUALITY CHECKS:"
]

for _, row in quality_df.iterrows():
    summary_lines.append(
        f"{row['Check_Name']}: {row['Status']} - {row['Details']}"
    )

summary_lines += [
    "",
    f"ALL STRUCTURAL CHECKS PASSED: {all_passed}",
    "",
    "Do not infer actual metal demand from general industry data.",
    "Verify source period, metal, units, methodology and geography."
]

SUMMARY_FILE.write_text(
    "\n".join(summary_lines),
    encoding="utf-8"
)

# ------------------------------------------------------------
# 7. DISPLAY RESULTS
# ------------------------------------------------------------

print("=" * 65)
print("GOLDSENSE AI - TASK 76")
print("SUPPLY-CHAIN SOURCE MAPPING")
print("=" * 65)

print(f"\nSUPPLY-CHAIN ACTIVITIES: {len(activities)}")
print(f"CANDIDATE SOURCES: {len(source_df)}")
print(f"SUPPLY-CHAIN MAPPINGS: {len(mapping_df)}")

print("\nMAPPING COUNTS BY ACTIVITY:")
print(
    mapping_df.groupby("Activity_ID")["Source_ID"]
    .nunique()
    .to_string()
)

print("\nQUALITY CHECK RESULTS:")
print(quality_df.to_string(index=False))

print(f"\nALL CHECKS PASSED: {all_passed}")

print("\nOUTPUT FILES:")
print(OUTPUT_DIR / "64_expanded_source_registry.csv")
print(OUTPUT_FILE)
print(QUALITY_FILE)
print(SUMMARY_FILE)

print("\nTASK 76 - STEP 7 REGISTRY GENERATED")