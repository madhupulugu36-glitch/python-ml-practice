
from pathlib import Path
import pandas as pd

# ============================================================
# GoldSense AI
# Task 76 - Indian Industry Identification and Classification
# ============================================================

PROJECT_DIR = Path(__file__).resolve().parent

OUTPUT_DIR = (
    PROJECT_DIR
    / "outputs"
    / "industry_research"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------------------
# 1. Industry identification and preliminary classification
# ------------------------------------------------------------

industries = [

    {
        "Industry_ID": "IND-001",
        "Industry": "Jewellery and Luxury",
        "Main_Category": "Consumer and Financial Demand",
        "Sub_Category": "Jewellery and Luxury Goods",
        "Gold_Application": "Ornaments, wedding jewellery, luxury goods",
        "Platinum_Application": "Jewellery, rings, luxury ornaments",
        "Gold_Relevance": "High",
        "Platinum_Relevance": "High",
        "India_Relevance": "High",
        "Demand_Type": "Consumer demand",
        "Research_Status": "Identified - source validation pending",
        "Potential_Free_Source": "World Gold Council; World Platinum Investment Council"
    },

    {
        "Industry_ID": "IND-002",
        "Industry": "Investment and Financial Markets",
        "Main_Category": "Consumer and Financial Demand",
        "Sub_Category": "Bullion and Financial Products",
        "Gold_Application": "Bars, coins, ETFs, central-bank reserves",
        "Platinum_Application": "Bars, coins, ETFs",
        "Gold_Relevance": "High",
        "Platinum_Relevance": "High",
        "India_Relevance": "High",
        "Demand_Type": "Investment demand",
        "Research_Status": "Identified - source validation pending",
        "Potential_Free_Source": "World Gold Council; World Platinum Investment Council; RBI"
    },

    {
        "Industry_ID": "IND-003",
        "Industry": "Electronics and Semiconductors",
        "Main_Category": "Industrial and Manufacturing Demand",
        "Sub_Category": "Electronics and Electrical Components",
        "Gold_Application": "Electrical connectors, bonding wires, semiconductor components",
        "Platinum_Application": "Electronic contacts, sensors and specialised components",
        "Gold_Relevance": "High",
        "Platinum_Relevance": "Medium",
        "India_Relevance": "High",
        "Demand_Type": "Industrial demand",
        "Research_Status": "Identified - application verification pending",
        "Potential_Free_Source": "World Gold Council; USGS; MeitY"
    },

    {
        "Industry_ID": "IND-004",
        "Industry": "Automotive",
        "Main_Category": "Industrial and Manufacturing Demand",
        "Sub_Category": "Vehicle Manufacturing and Emission Control",
        "Gold_Application": "Selected specialised electronics and components",
        "Platinum_Application": "Automotive catalytic converters and emission-control systems",
        "Gold_Relevance": "Low",
        "Platinum_Relevance": "High",
        "India_Relevance": "High",
        "Demand_Type": "Industrial demand",
        "Research_Status": "Identified - application verification pending",
        "Potential_Free_Source": "World Platinum Investment Council; SIAM; USGS"
    },

    {
        "Industry_ID": "IND-005",
        "Industry": "Chemicals and Petrochemicals",
        "Main_Category": "Industrial and Manufacturing Demand",
        "Sub_Category": "Chemical Processing and Catalysts",
        "Gold_Application": "Specialised catalysts and industrial chemical applications",
        "Platinum_Application": "Chemical catalysts, petroleum refining and selected chemical processes",
        "Gold_Relevance": "Low",
        "Platinum_Relevance": "High",
        "India_Relevance": "High",
        "Demand_Type": "Industrial demand",
        "Research_Status": "Identified - application verification pending",
        "Potential_Free_Source": "World Platinum Investment Council; USGS; Ministry of Chemicals"
    },

    {
        "Industry_ID": "IND-006",
        "Industry": "Glass and Fibreglass Manufacturing",
        "Main_Category": "Industrial and Manufacturing Demand",
        "Sub_Category": "Glass and High-Temperature Manufacturing",
        "Gold_Application": "Limited specialised applications requiring investigation",
        "Platinum_Application": "Glass production equipment and glass-fibre manufacturing",
        "Gold_Relevance": "Low",
        "Platinum_Relevance": "Medium",
        "India_Relevance": "Medium",
        "Demand_Type": "Industrial demand",
        "Research_Status": "Identified - India-specific use pending",
        "Potential_Free_Source": "World Platinum Investment Council; USGS; Indian glass industry publications"
    },

    {
        "Industry_ID": "IND-007",
        "Industry": "Healthcare and Medical Devices",
        "Main_Category": "Healthcare and Advanced Technology",
        "Sub_Category": "Medical and Dental Applications",
        "Gold_Application": "Dental applications, specialised medical devices",
        "Platinum_Application": "Medical devices, electrodes and pacemaker components",
        "Gold_Relevance": "Medium",
        "Platinum_Relevance": "Medium",
        "India_Relevance": "Medium",
        "Demand_Type": "Healthcare demand",
        "Research_Status": "Identified - application verification pending",
        "Potential_Free_Source": "World Gold Council; World Platinum Investment Council; USGS"
    },

    {
        "Industry_ID": "IND-008",
        "Industry": "Pharmaceuticals",
        "Main_Category": "Healthcare and Advanced Technology",
        "Sub_Category": "Medicines and Drug Manufacturing",
        "Gold_Application": "Selected specialised medical and pharmaceutical applications",
        "Platinum_Application": "Platinum-based cancer medicines and pharmaceutical applications",
        "Gold_Relevance": "Low",
        "Platinum_Relevance": "Medium",
        "India_Relevance": "High",
        "Demand_Type": "Healthcare demand",
        "Research_Status": "Identified - application verification pending",
        "Potential_Free_Source": "USGS; CDSCO; Ministry of Chemicals and Fertilizers"
    },

    {
        "Industry_ID": "IND-009",
        "Industry": "Energy and Hydrogen Technology",
        "Main_Category": "Healthcare and Advanced Technology",
        "Sub_Category": "Fuel Cells and Energy Systems",
        "Gold_Application": "Selected electrical and energy-related applications",
        "Platinum_Application": "Hydrogen fuel cells and related technologies",
        "Gold_Relevance": "Low",
        "Platinum_Relevance": "High",
        "India_Relevance": "High",
        "Demand_Type": "Industrial and energy demand",
        "Research_Status": "Identified - commercial demand verification pending",
        "Potential_Free_Source": "MNRE; World Platinum Investment Council; USGS"
    },

    {
        "Industry_ID": "IND-010",
        "Industry": "Aerospace and Defence",
        "Main_Category": "Healthcare and Advanced Technology",
        "Sub_Category": "Specialised Components and Electronics",
        "Gold_Application": "High-reliability electronics and specialised components",
        "Platinum_Application": "High-performance components and specialised applications",
        "Gold_Relevance": "Medium",
        "Platinum_Relevance": "Medium",
        "India_Relevance": "Medium",
        "Demand_Type": "Specialised industrial demand",
        "Research_Status": "Identified - application verification pending",
        "Potential_Free_Source": "DRDO; ISRO; USGS"
    },

    {
        "Industry_ID": "IND-011",
        "Industry": "Industrial Equipment and Instrumentation",
        "Main_Category": "Industrial and Manufacturing Demand",
        "Sub_Category": "Sensors, Contacts and Instruments",
        "Gold_Application": "Electrical contacts and specialised instruments",
        "Platinum_Application": "Thermocouples, sensors and industrial instruments",
        "Gold_Relevance": "Medium",
        "Platinum_Relevance": "Medium",
        "India_Relevance": "Medium",
        "Demand_Type": "Industrial demand",
        "Research_Status": "Identified - application verification pending",
        "Potential_Free_Source": "USGS; World Gold Council; World Platinum Investment Council"
    },

]

# ------------------------------------------------------------
# 2. Supply-chain classification
# ------------------------------------------------------------

supply_chain = [

    {
        "Activity_ID": "SUP-001",
        "Activity": "Mining and Extraction",
        "Category": "Supply Chain",
        "Description": "Extraction of gold and platinum-bearing ores",
        "India_Relevance": "To be validated",
        "Potential_Free_Source": "Indian Bureau of Mines; USGS"
    },

    {
        "Activity_ID": "SUP-002",
        "Activity": "Refining and Purification",
        "Category": "Supply Chain",
        "Description": "Processing, refining and purification of precious metals",
        "India_Relevance": "To be validated",
        "Potential_Free_Source": "BIS; Indian Bureau of Mines; industry publications"
    },

    {
        "Activity_ID": "SUP-003",
        "Activity": "Recycling and Recovery",
        "Category": "Supply Chain",
        "Description": "Recovery of precious metals from jewellery, scrap and industrial waste",
        "India_Relevance": "To be validated",
        "Potential_Free_Source": "CPCB; USGS; World Gold Council"
    },

    {
        "Activity_ID": "SUP-004",
        "Activity": "Imports and Exports",
        "Category": "Supply Chain",
        "Description": "International trade and domestic supply of gold and platinum",
        "India_Relevance": "High",
        "Potential_Free_Source": "DGCI&S; Ministry of Commerce and Industry"
    },

    {
        "Activity_ID": "SUP-005",
        "Activity": "Bullion Trading and Distribution",
        "Category": "Supply Chain",
        "Description": "Bullion trading, wholesale distribution and market supply",
        "India_Relevance": "High",
        "Potential_Free_Source": "RBI; IBJA; World Gold Council"
    },

    {
        "Activity_ID": "SUP-006",
        "Activity": "Jewellery Manufacturing",
        "Category": "Supply Chain",
        "Description": "Design, processing and manufacturing of gold and platinum jewellery",
        "India_Relevance": "High",
        "Potential_Free_Source": "GJEPC; World Gold Council; industry publications"
    }

]

# ------------------------------------------------------------
# 3. Create DataFrames
# ------------------------------------------------------------

industry_df = pd.DataFrame(industries)
supply_df = pd.DataFrame(supply_chain)

# ------------------------------------------------------------
# 4. Quality checks
# ------------------------------------------------------------

quality_checks = []

def add_check(name, passed, details):
    quality_checks.append({
        "Check_Name": name,
        "Status": "PASS" if passed else "FAIL",
        "Details": details
    })

add_check(
    "Industry inventory count",
    len(industry_df) == 11,
    f"Expected 11; found {len(industry_df)}"
)

add_check(
    "Unique industry IDs",
    industry_df["Industry_ID"].is_unique,
    f"Unique IDs: {industry_df['Industry_ID'].nunique()}"
)

add_check(
    "Unique supply activity IDs",
    supply_df["Activity_ID"].is_unique,
    f"Unique IDs: {supply_df['Activity_ID'].nunique()}"
)

add_check(
    "Missing industry values",
    not industry_df.isna().any().any(),
    f"Missing cells: {industry_df.isna().sum().sum()}"
)

add_check(
    "Missing supply-chain values",
    not supply_df.isna().any().any(),
    f"Missing cells: {supply_df.isna().sum().sum()}"
)

add_check(
    "Gold and platinum applications present",
    industry_df["Gold_Application"].notna().all()
    and industry_df["Platinum_Application"].notna().all(),
    "Both metal application fields populated"
)

quality_df = pd.DataFrame(quality_checks)

# ------------------------------------------------------------
# 5. Category summary
# ------------------------------------------------------------

category_summary = (
    industry_df.groupby("Main_Category")
    .agg(
        Industry_Count=("Industry_ID", "count"),
        Industries=("Industry", lambda x: "; ".join(x))
    )
    .reset_index()
)

# ------------------------------------------------------------
# 6. Export research outputs
# ------------------------------------------------------------

industry_file = (
    OUTPUT_DIR
    / "62_industry_identification_inventory.csv"
)

supply_file = (
    OUTPUT_DIR
    / "62_industry_supply_chain_inventory.csv"
)

category_file = (
    OUTPUT_DIR
    / "62_industry_category_summary.csv"
)

quality_file = (
    OUTPUT_DIR
    / "62_industry_identification_quality_report.csv"
)

industry_df.to_csv(industry_file, index=False, encoding="utf-8-sig")
supply_df.to_csv(supply_file, index=False, encoding="utf-8-sig")
category_summary.to_csv(category_file, index=False, encoding="utf-8-sig")
quality_df.to_csv(quality_file, index=False, encoding="utf-8-sig")

# ------------------------------------------------------------
# 7. Research summary report
# ------------------------------------------------------------

report_file = (
    OUTPUT_DIR
    / "62_industry_identification_summary.txt"
)

with open(report_file, "w", encoding="utf-8") as f:

    f.write("GOLDSENSE AI\n")
    f.write("TASK 76 - INDUSTRY IDENTIFICATION AND CLASSIFICATION\n")
    f.write("=" * 65 + "\n\n")

    f.write(f"Identified end-use industries: {len(industry_df)}\n")
    f.write(f"Supply-chain activities: {len(supply_df)}\n\n")

    f.write("INDUSTRY CATEGORY SUMMARY\n")
    f.write("-" * 65 + "\n")

    f.write(category_summary.to_string(index=False))
    f.write("\n\n")

    f.write("INDUSTRY INVENTORY\n")
    f.write("-" * 65 + "\n")

    for _, row in industry_df.iterrows():
        f.write(
            f"{row['Industry_ID']} | "
            f"{row['Industry']} | "
            f"{row['Main_Category']}\n"
        )

    f.write("\nRESEARCH LIMITATIONS\n")
    f.write("-" * 65 + "\n")
    f.write(
        "This is a preliminary industry identification inventory.\n"
        "Relevance levels are qualitative research priorities, "
        "not measured demand shares.\n"
        "Applications require source-level verification.\n"
        "Do not interpret global demand as Indian demand.\n"
        "Do not combine platinum with other platinum-group metals.\n"
        "No unsupported demand quantities or causal claims are made.\n"
    )

    f.write("\nQUALITY CHECKS\n")
    f.write("-" * 65 + "\n")
    f.write(quality_df.to_string(index=False))
    f.write("\n")

# ------------------------------------------------------------
# 8. Final console output
# ------------------------------------------------------------

print("=" * 65)
print("GOLDSENSE AI - TASK 76")
print("INDUSTRY IDENTIFICATION AND CLASSIFICATION")
print("=" * 65)

print("\nEND-USE INDUSTRIES:", len(industry_df))
print("SUPPLY-CHAIN ACTIVITIES:", len(supply_df))

print("\nCATEGORY SUMMARY:")
print(category_summary.to_string(index=False))

print("\nQUALITY CHECK RESULTS:")
print(quality_df.to_string(index=False))

print("\nALL CHECKS PASSED:", quality_df["Status"].eq("PASS").all())

print("\nOUTPUT FILES:")
print(industry_file)
print(supply_file)
print(category_file)
print(quality_file)
print(report_file)

print("\nTASK 76 - STEP 1 OUTPUT GENERATED")