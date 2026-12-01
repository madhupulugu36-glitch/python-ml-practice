
"""
TASK 78 - PLATINUM HS-CODE TRANSITION AND PORTAL AUDIT
GoldSense AI

Uses user-observed TradeStat portal results.
Preserves Task 77 historical observations.
Does not treat missing values as zero.
"""

from pathlib import Path
from datetime import date
import pandas as pd


# ---------------------------------------------------------
# 1. PATHS
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs" / "industry_research"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

REPORT_DATE = date.today().isoformat()


# ---------------------------------------------------------
# 2. SIX HS-CODE PORTAL OBSERVATIONS
# ---------------------------------------------------------

records = [
    {
        "HS_Code": "71101111",
        "Portal_Description": (
            "CONTAINING 99.0 PERCENT OR MORE BY WEIGHT OF PLATINUM"
        ),
        "Portal_Unit": "KG",
        "Sep_2025_R": 111,
        "Sep_2026_F": 44,
        "Apr_Sep_2025_R": 798,
        "Apr_Sep_2026_F": 274,
        "Task77_Apr_Sep_2025": 798,
    },
    {
        "HS_Code": "71101119",
        "Portal_Description": (
            "OTHERS-OF-PLATINUM UNWROUGHT OR IN POWDER FORM"
        ),
        "Portal_Unit": "KGS",
        "Sep_2025_R": 17,
        "Sep_2026_F": 1,
        "Apr_Sep_2025_R": 2067,
        "Apr_Sep_2026_F": 62,
        "Task77_Apr_Sep_2025": 2067,
    },
    {
        "HS_Code": "71101121",
        "Portal_Description": (
            "CONTAINING 99.0 PERCENT OR MORE BY WEIGHT OF PLATINUM"
        ),
        "Portal_Unit": "KGS",
        "Sep_2025_R": 0,
        "Sep_2026_F": 255,
        "Apr_Sep_2025_R": 100,
        "Apr_Sep_2026_F": 1293,
        "Task77_Apr_Sep_2025": 100,
    },
    {
        "HS_Code": "71101129",
        "Portal_Description": (
            "OTHERS-OF-PLATINUM UNWROUGHT OR IN POWDER FORM"
        ),
        "Portal_Unit": "KGS",
        "Sep_2025_R": 0,
        "Sep_2026_F": 0,
        "Apr_Sep_2025_R": 107,
        "Apr_Sep_2026_F": 0,
        "Task77_Apr_Sep_2025": 170,
    },
    {
        "HS_Code": "71101910",
        "Portal_Description": (
            "CONTAINING 99.0 PERCENT OR MORE BY WEIGHT OF PLATINUM"
        ),
        "Portal_Unit": "KGS",
        "Sep_2025_R": 19,
        "Sep_2026_F": 72,
        "Apr_Sep_2025_R": 159,
        "Apr_Sep_2026_F": 169,
        "Task77_Apr_Sep_2025": 159,
    },
    {
        "HS_Code": "71101990",
        "Portal_Description": (
            "OTHERS-OF-PLATINUM IN OTHER FORMS"
        ),
        "Portal_Unit": "KGS",
        "Sep_2025_R": 16,
        "Sep_2026_F": 163,
        "Apr_Sep_2025_R": 225,
        "Apr_Sep_2026_F": 288,
        "Task77_Apr_Sep_2025": 225,
    },
]

trade_df = pd.DataFrame(records)


# ---------------------------------------------------------
# 3. UNIT NORMALIZATION
# ---------------------------------------------------------

trade_df["Normalized_Unit"] = trade_df["Portal_Unit"].str.upper()

trade_df["Unit_Equivalence"] = trade_df["Normalized_Unit"].map({
    "KG": "Kilogram",
    "KGS": "Kilogram",
})

trade_df["Task77_Unit"] = "KGS"

trade_df["Unit_Continuity_Status"] = trade_df[
    "Unit_Equivalence"
].apply(
    lambda x: (
        "Equivalent kilogram unit - observed"
        if x == "Kilogram"
        else "Pending verification"
    )
)


# ---------------------------------------------------------
# 4. TASK 77 VS TASK 78 RECONCILIATION
# ---------------------------------------------------------

trade_df["Task77_vs_Task78_Difference_KG"] = (
    trade_df["Apr_Sep_2025_R"]
    - trade_df["Task77_Apr_Sep_2025"]
)

trade_df["Historical_Reconciliation_Status"] = (
    trade_df["Task77_vs_Task78_Difference_KG"].apply(
        lambda x: (
            "Mismatch - investigation required"
            if x != 0
            else "Matches Task 77"
        )
    )
)

trade_df["Description_Comparison_Status"] = (
    "Exact portal description recorded; official schedule comparison pending"
)


# ---------------------------------------------------------
# 5. HS CLASSIFICATION TRANSITION REGISTER
# ---------------------------------------------------------

classification_df = trade_df[
    [
        "HS_Code",
        "Portal_Description",
        "Description_Comparison_Status",
        "Task77_Unit",
        "Portal_Unit",
        "Unit_Equivalence",
        "Unit_Continuity_Status",
    ]
].copy()

classification_df["Pre_April_2026_Official_Description"] = (
    "Pending official schedule verification"
)

classification_df["Post_April_2026_Official_Description"] = (
    "Pending official schedule verification"
)

classification_df["HS_Code_Continuity_Status"] = (
    "Pending official tariff schedule comparison"
)

classification_df["TradeStat_Warning"] = (
    "HS code may be dropped or reallocated; unit may change from April 2026"
)


# ---------------------------------------------------------
# 6. DGFT IMPORT POLICY REGISTER
# ---------------------------------------------------------

policy_changes = {
    "71101119": {
        "before": "Restricted",
        "after": "Free, subject to stated condition",
        "change": "Restricted to Free (conditional)",
    },
    "71101129": {
        "before": "Restricted",
        "after": "Free, subject to stated condition",
        "change": "Restricted to Free (conditional)",
    },
    "71101990": {
        "before": "Restricted",
        "after": "Free, subject to stated condition",
        "change": "Restricted to Free (conditional)",
    },
}


policy_rows = []

for hs_code in trade_df["HS_Code"]:
    if hs_code in policy_changes:
        p = policy_changes[hs_code]
        before = p["before"]
        after = p["after"]
        change = p["change"]
        status = "Verified - official DGFT Notification No. 03/2026-27"

        condition = (
            "Import of platinum alloy consisting of more than 1% gold "
            "by weight is Restricted. Exemptions: imports by 100% EOUs "
            "and SEZ units, provided goods are not sold into the DTA; "
            "and imports under Chapter 4 Gems and Jewellery export schemes."
        )
    else:
        before = "Not established in this audit"
        after = "Not established in this audit"
        change = "Pending official verification"
        status = "Pending official tariff schedule verification"
        condition = "Not assessed"

    policy_rows.append({
        "HS_Code": hs_code,
        "Before_2026_04_02": before,
        "After_2026_04_02": after,
        "Policy_Change": change,
        "Condition": condition,
        "Effective_Date": "2026-04-02",
        "Official_Source": (
            "DGFT Notification No. 03/2026-27 - "
            "https://content.dgft.gov.in/Website/dgftprod/"
            "4b3ce088-3baa-45ab-98e3-7e52f85c747b/"
            "Notification-chp-71-English.pdf"
        ),
        "Evidence_Status": status,
    })

policy_df = pd.DataFrame(policy_rows)

# ---------------------------------------------------------
# 7. DATA QUALITY CHECKS
# ---------------------------------------------------------

checks = []


def add_check(name, condition, details):
    checks.append({
        "Check": name,
        "Status": "PASS" if condition else "FAIL",
        "Details": details,
    })


add_check(
    "Exactly six platinum HS codes",
    len(trade_df) == 6,
    f"Found {len(trade_df)} codes",
)

add_check(
    "All HS codes contain eight digits",
    trade_df["HS_Code"].str.fullmatch(r"\d{8}").all(),
    "Eight-digit validation",
)

add_check(
    "No duplicate HS codes",
    trade_df["HS_Code"].is_unique,
    "Uniqueness check",
)

add_check(
    "All six portal descriptions recorded",
    trade_df["Portal_Description"].notna().all(),
    "Exact displayed descriptions preserved",
)

add_check(
    "All six portal units recorded",
    trade_df["Portal_Unit"].notna().all(),
    "KG/KGS values captured",
)

add_check(
    "All units normalize to kilograms",
    trade_df["Unit_Equivalence"].eq("Kilogram").all(),
    "KG and KGS treated as equivalent kilogram labels",
)

add_check(
    "All six trade records contain numeric quantities",
    trade_df[
        [
            "Sep_2025_R",
            "Sep_2026_F",
            "Apr_Sep_2025_R",
            "Apr_Sep_2026_F",
        ]
    ].notna().all().all(),
    "All four period values recorded for six codes",
)

add_check(
    "Task 77 comparison retained",
    trade_df["Task77_Apr_Sep_2025"].notna().all(),
    "Earlier observations preserved",
)

add_check(
    "71101129 discrepancy identified",
    trade_df.loc[
        trade_df["HS_Code"] == "71101129",
        "Historical_Reconciliation_Status",
    ].iloc[0] == "Mismatch - investigation required",
    "107 KG current portal observation versus 170 KG Task 77 record",
)

add_check(
    "Policy and trade data stored separately",
    "Policy_Change" in policy_df.columns
    and "Portal_Unit" in trade_df.columns,
    "Separate policy and quantity registers",
)

quality_df = pd.DataFrame(checks)


# ---------------------------------------------------------
# 8. SAVE OUTPUT FILES
# ---------------------------------------------------------

trade_path = OUTPUT_DIR / "71_platinum_trade_portal_observations.csv"

classification_path = (
    OUTPUT_DIR / "71_platinum_hs_classification_transition.csv"
)

policy_path = (
    OUTPUT_DIR / "71_platinum_import_policy_transition.csv"
)

quality_path = (
    OUTPUT_DIR / "71_platinum_transition_quality_report.csv"
)

summary_path = OUTPUT_DIR / "71_platinum_hs_transition_summary.txt"

trade_df.to_csv(trade_path, index=False)
classification_df.to_csv(classification_path, index=False)
policy_df.to_csv(policy_path, index=False)
quality_df.to_csv(quality_path, index=False)


# ---------------------------------------------------------
# 9. SUMMARY REPORT
# ---------------------------------------------------------

passed = (quality_df["Status"] == "PASS").sum()
failed = (quality_df["Status"] == "FAIL").sum()

mismatches = trade_df[
    trade_df["Historical_Reconciliation_Status"]
    == "Mismatch - investigation required"
]

with open(summary_path, "w", encoding="utf-8") as f:
    f.write("TASK 78 - PLATINUM HS-CODE TRANSITION AUDIT\n")
    f.write("=" * 68 + "\n")
    f.write(f"Report date: {REPORT_DATE}\n")
    f.write("TradeStat observation period: September 2025 and 2026\n")
    f.write("Cumulative period: April-September 2025 and 2026\n")
    f.write("Quantity unit: KG/KGS (kilograms)\n\n")

    f.write("1. SIX-CODE PORTAL OBSERVATIONS\n")
    f.write("-" * 68 + "\n")

    for _, row in trade_df.iterrows():
        f.write(f"\nHS Code: {row['HS_Code']}\n")
        f.write(f"Description: {row['Portal_Description']}\n")
        f.write(f"Unit: {row['Portal_Unit']}\n")
        f.write(f"Sep 2025 R: {row['Sep_2025_R']}\n")
        f.write(f"Sep 2026 F: {row['Sep_2026_F']}\n")
        f.write(f"Apr-Sep 2025 R: {row['Apr_Sep_2025_R']}\n")
        f.write(f"Apr-Sep 2026 F: {row['Apr_Sep_2026_F']}\n")

    f.write("\n\n2. HISTORICAL RECONCILIATION\n")
    f.write("-" * 68 + "\n")

    if mismatches.empty:
        f.write("No Task 77 versus Task 78 mismatches found.\n")
    else:
        for _, row in mismatches.iterrows():
            f.write(
                f"HS {row['HS_Code']}: Task 77 = "
                f"{row['Task77_Apr_Sep_2025']} KG; "
                f"Task 78 = {row['Apr_Sep_2025_R']} KG; "
                f"Difference = "
                f"{row['Task77_vs_Task78_Difference_KG']} KG.\n"
            )

    f.write(
        "\nBoth observations are preserved. "
        "Do not overwrite either value until reconciled.\n"
    )

    f.write("\n3. UNIT REVIEW\n")
    f.write("-" * 68 + "\n")
    f.write(
        "Task 77 displayed KGS. Task 78 displays KG for 71101111 "
        "and KGS for the other five codes.\n"
    )
    f.write(
        "KG and KGS are equivalent kilogram labels. "
        "No measurement-scale difference is indicated by these labels.\n"
    )
    f.write(
        "This does not independently prove that the official tariff "
        "unit remained unchanged across April 2026.\n"
    )

    f.write("\n4. CLASSIFICATION REVIEW\n")
    f.write("-" * 68 + "\n")
    f.write(
        "Exact current portal descriptions have been captured.\n"
    )
    f.write(
        "Official pre-April and post-April tariff schedule comparison "
        "is still pending.\n"
    )
    f.write(
        "Some portal descriptions omit product-form details found "
        "in the previously recorded descriptions. These differences "
        "must be checked against official schedules.\n"
    )

    f.write("\n5. IMPORT POLICY REVIEW\n")
    f.write("-" * 68 + "\n")
    f.write(
        "DGFT Notification No. 03/2026-27 is recorded separately.\n"
    )
    f.write(
        "Verified policy change: HS codes 71101119, 71101129 "
        "and 71101990 changed from Restricted to Free, subject "
        "to the stated platinum-alloy condition and applicable exemptions.\n"
    )
    f.write(
        "The other three codes (71101111, 71101121 and 71101910) "
        "remain pending verification against the applicable official "
        "tariff schedule.\n"
    )

    f.write("\n6. QUALITY CHECKS\n")
    f.write("-" * 68 + "\n")
    f.write(f"Passed: {passed}\n")
    f.write(f"Failed: {failed}\n")

    for _, row in quality_df.iterrows():
        f.write(
            f"{row['Status']} - {row['Check']}: "
            f"{row['Details']}\n"
        )

    f.write("\n7. LIMITATIONS\n")
    f.write("-" * 68 + "\n")
    f.write(
        "1. Portal results were transcribed from user-observed "
        "TradeStat screens.\n"
    )
    f.write(
        "2. The 71101129 historical discrepancy remains unresolved.\n"
    )
    f.write(
        "3. KG/KGS label equivalence does not replace official "
        "tariff-unit verification.\n"
    )
    f.write(
        "4. Official pre/post tariff descriptions remain to be "
        "compared.\n"
    )
    f.write(
        "5. Imports are not equivalent to domestic consumption "
        "or demand.\n"
    )
    f.write(
        "6. Trade values do not independently explain price changes.\n"
    )


# ---------------------------------------------------------
# 10. DISPLAY RESULTS
# ---------------------------------------------------------

print("\nTASK 78 - PLATINUM HS-CODE TRANSITION AUDIT")
print("=" * 68)

print("\nPORTAL OBSERVATIONS")
print(
    trade_df[
        [
            "HS_Code",
            "Portal_Unit",
            "Sep_2025_R",
            "Sep_2026_F",
            "Apr_Sep_2025_R",
            "Apr_Sep_2026_F",
            "Historical_Reconciliation_Status",
        ]
    ].to_string(index=False)
)

print("\nHISTORICAL DISCREPANCIES")
if mismatches.empty:
    print("No discrepancies found.")
else:
    print(
        mismatches[
            [
                "HS_Code",
                "Task77_Apr_Sep_2025",
                "Apr_Sep_2025_R",
                "Task77_vs_Task78_Difference_KG",
            ]
        ].to_string(index=False)
    )

print("\nQUALITY REPORT")
print(quality_df.to_string(index=False))

print(f"\nQUALITY CHECKS: {passed} PASS / {failed} FAIL")

print("\nOUTPUT FILES")
print(trade_path)
print(classification_path)
print(policy_path)
print(quality_path)
print(summary_path)

print("\nTask 78 portal observation audit completed.")
print("Official tariff schedule verification remains pending.")