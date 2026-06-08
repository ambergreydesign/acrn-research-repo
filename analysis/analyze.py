"""
ACRN/DAI Change Readiness Research: Framework Analysis Visualization
Hybrid deductive-inductive coding — n=5 participants, 3 institutions
Analyst: Amber Davis | MA Interaction Design | University of North Texas

Run from the analysis/ directory:
    python3 analyze.py

Outputs charts to ../outputs/
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import os
import warnings
warnings.filterwarnings("ignore")

BASE       = os.path.dirname(os.path.abspath(__file__))
DATA       = os.path.join(BASE, "..", "data", "coded_excerpts.csv")
OUTPUT_DIR = os.path.join(BASE, "..", "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

STATUS_COLORS = {
    "stalled":     "#D94F3D",
    "in-progress": "#5B8DB8",
}
INSTITUTION_COLORS = {
    "Ozarks R2":              "#D94F3D",
    "Oregon State University": "#82B366",
    "West Chester University": "#7B5CF5",
}
THEME_COLORS = {
    "Consensus as Prerequisite":             "#E07B54",
    "Applied Orientation as Readiness Signal": "#5B8DB8",
    "Resources Enable Absence Blocks":        "#9B7EC8",
    "Organizational Health Predicts Readiness": "#82B366",
    "Materials and Clarity as Barrier":       "#F0A500",
    "Enrollment Decline as Motivator":        "#4EADA0",
}
TIER_COLORS = {
    "DAI Criterion":  "#5B8DB8",
    "Inductive":      "#E07B54",
}

DAI_CRITERIA = {
    "alignment_of_goals", "applied_motivation", "interest_in_change",
    "considers_dai_fit", "dept_consensus", "aware_of_workload", "tracks_alumni",
    "degree_of_commitment", "dept_cohesion", "peer_relationships",
    "collaborative_instructors", "resource_commitment", "year_long_commitment",
    "sustainability_mechanisms", "designate_core_team", "time_and_space",
    "open_to_applied",
}
INDUCTIVE_CODES = {
    "faculty_resistance", "organizational_trauma", "documentation_clarity",
    "materials_gap", "engagement_structures", "time_uncertainty",
    "external_facilitation", "career_readiness_integration", "purpose_misalignment",
    "enrollment_awareness", "funding_enablement", "dept_vision",
}

plt.rcParams.update({
    "font.family":       "sans-serif",
    "axes.spines.top":   False,
    "axes.spines.right": False,
    "axes.titlesize":    13,
    "axes.labelsize":    11,
    "xtick.labelsize":   10,
    "ytick.labelsize":   10,
    "figure.dpi":        150,
})

df = pd.read_csv(DATA)

print("=" * 58)
print("ACRN/DAI — CHANGE READINESS FRAMEWORK ANALYSIS")
print("=" * 58)
print(f"\n  Total coded excerpts: {len(df)}")
print(f"  Participants: {df['participant_id'].nunique()}")
print(f"  Institutions: {df['institution'].nunique()}")
print(f"  Unique primary codes: {df['primary_code'].nunique()}")
print(f"  Themes: {df['theme'].nunique()}")
print(f"  DAI status distribution:")
for status, n in df.groupby("dai_status").size().items():
    print(f"    {status}: {n} excerpts")

print("\n── CODE FREQUENCY (primary code) ──")
code_counts = df["primary_code"].value_counts()
for code, n in code_counts.items():
    tier = "DAI" if code in DAI_CRITERIA else "IND"
    print(f"  [{tier}] {code:<35} n={n}")

print("\n── THEME FREQUENCY ──")
theme_counts = df["theme"].value_counts()
for theme, n in theme_counts.items():
    pct = n / len(df) * 100
    print(f"  {theme:<50} n={n}  ({pct:.0f}%)")

print("\n── INSTITUTION COVERAGE BY THEME ──")
it = df.groupby(["institution", "theme"]).size().unstack(fill_value=0)
print(it.to_string())

print("\n── DAI STATUS × THEME ──")
st = df.groupby(["dai_status", "theme"]).size().unstack(fill_value=0)
print(st.to_string())

print("\n── READINESS CATEGORY DISTRIBUTION ──")
rc = df["readiness_category"].value_counts()
for cat, n in rc.items():
    pct = n / len(df) * 100
    print(f"  {cat:<35} n={n}  ({pct:.0f}%)")

def save(fig, name):
    fig.savefig(os.path.join(OUTPUT_DIR, name), bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {name}")

print("\n── GENERATING CHARTS ──")

# ── Chart 1: Code frequency — colored by tier (DAI criterion vs. inductive) ───
fig, ax = plt.subplots(figsize=(11, 8))
sorted_codes = code_counts.sort_values()
colors = [TIER_COLORS["DAI Criterion"] if c in DAI_CRITERIA else TIER_COLORS["Inductive"]
          for c in sorted_codes.index]
bars = ax.barh(sorted_codes.index, sorted_codes.values, color=colors, alpha=0.85, height=0.65)
ax.set_xlabel("Number of coded excerpts")
ax.set_title("Code Frequency by Tier — ACRN/DAI Framework Analysis", fontweight="bold", pad=14)
for bar, n in zip(bars, sorted_codes.values):
    ax.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height()/2,
            str(n), va="center", fontweight="bold", fontsize=10)
ax.set_xlim(0, sorted_codes.max() * 1.3)
legend_patches = [
    mpatches.Patch(color=TIER_COLORS["DAI Criterion"], alpha=0.85, label="DAI Screening Criterion"),
    mpatches.Patch(color=TIER_COLORS["Inductive"],     alpha=0.85, label="Inductive Code"),
]
ax.legend(handles=legend_patches, loc="lower right", fontsize=9)
plt.tight_layout()
save(fig, "01_code_frequency_by_tier.png")

# ── Chart 2: Theme distribution ─────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 5))
sorted_themes = theme_counts.sort_values()
t_colors = [THEME_COLORS.get(t, "#9E9E9E") for t in sorted_themes.index]
bars = ax.barh(sorted_themes.index, sorted_themes.values, color=t_colors, alpha=0.85, height=0.55)
ax.set_xlabel("Coded excerpts per theme")
ax.set_title("Theme Distribution — Cross-Case Coverage", fontweight="bold", pad=14)
for bar, n in zip(bars, sorted_themes.values):
    pct = n / len(df) * 100
    ax.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height()/2,
            f"{n}  ({pct:.0f}%)", va="center", fontweight="bold", fontsize=9)
ax.set_xlim(0, sorted_themes.max() * 1.5)
plt.tight_layout()
save(fig, "02_theme_distribution.png")

# ── Chart 3: Institution × theme (grouped bar, coded by institution) ───────────
theme_order = list(THEME_COLORS.keys())
institutions = list(INSTITUTION_COLORS.keys())

it_full = df.groupby(["institution", "theme"]).size().unstack(fill_value=0)
for t in theme_order:
    if t not in it_full.columns:
        it_full[t] = 0

fig, ax = plt.subplots(figsize=(13, 6))
x     = np.arange(len(theme_order))
width = 0.25
short_inst = {
    "Ozarks R2":               "Ozarks R2\n(Stalled)",
    "Oregon State University":  "Oregon State\n(In-progress)",
    "West Chester University":  "West Chester\n(In-progress)",
}
for i, inst in enumerate(institutions):
    vals = [it_full.loc[inst, t] if inst in it_full.index else 0 for t in theme_order]
    ax.bar(x + i*width, vals, width, label=short_inst[inst],
           color=INSTITUTION_COLORS[inst], alpha=0.82)

ax.set_xticks(x + width)
short_labels = [
    "Consensus\nPrerequisite",
    "Applied\nOrientation",
    "Resources\nEnable/Block",
    "Org Health\nReadiness",
    "Materials &\nClarity",
    "Enrollment\nMotivator",
]
ax.set_xticklabels(short_labels, fontsize=9)
ax.set_ylabel("Coded excerpts")
ax.set_title("Institution Coverage by Theme (Stalled vs. In-progress)", fontweight="bold", pad=14)
ax.legend(fontsize=9)
plt.tight_layout()
save(fig, "03_institution_by_theme.png")

# ── Chart 4: DAI readiness criteria — stalled vs. in-progress ─────────────────
dai_df = df[df["primary_code"].isin(DAI_CRITERIA)]
dai_by_status = dai_df.groupby(["primary_code", "dai_status"]).size().unstack(fill_value=0)
if "stalled" not in dai_by_status.columns:
    dai_by_status["stalled"] = 0
if "in-progress" not in dai_by_status.columns:
    dai_by_status["in-progress"] = 0

dai_sorted = dai_by_status.sort_values("in-progress", ascending=True)

fig, ax = plt.subplots(figsize=(11, 7))
y = np.arange(len(dai_sorted))
w = 0.35
ax.barh(y - w/2, dai_sorted["stalled"],    w, color=STATUS_COLORS["stalled"],     alpha=0.85, label="Stalled (Ozarks R2)")
ax.barh(y + w/2, dai_sorted["in-progress"], w, color=STATUS_COLORS["in-progress"], alpha=0.85, label="In-progress (OSU + WCU)")
ax.set_yticks(y)
ax.set_yticklabels(dai_sorted.index, fontsize=9)
ax.set_xlabel("Coded excerpts")
ax.set_title("DAI Screening Criteria: Stalled vs. In-progress Departments", fontweight="bold", pad=14)
ax.legend(fontsize=9)
plt.tight_layout()
save(fig, "04_dai_criteria_by_status.png")

# ── Chart 5: Readiness category distribution by institution ────────────────────
rc_inst = df.groupby(["institution", "readiness_category"]).size().unstack(fill_value=0)
rc_cats = ["Background", "Faculty Attitudes", "Resources", "Feedback"]
rc_colors = ["#B0C4DE", "#E07B54", "#82B366", "#F0A500"]

fig, ax = plt.subplots(figsize=(10, 5))
x     = np.arange(len(institutions))
width = 0.18
for i, (cat, col) in enumerate(zip(rc_cats, rc_colors)):
    vals = [rc_inst.loc[inst, cat] if (inst in rc_inst.index and cat in rc_inst.columns) else 0
            for inst in institutions]
    ax.bar(x + i*width, vals, width, label=cat, color=col, alpha=0.85)

ax.set_xticks(x + width * 1.5)
inst_labels = ["Ozarks R2\n(Stalled)", "Oregon State\n(In-progress)", "West Chester\n(In-progress)"]
ax.set_xticklabels(inst_labels, fontsize=10)
ax.set_ylabel("Coded excerpts")
ax.set_title("Readiness Category Distribution by Institution", fontweight="bold", pad=14)
ax.legend(fontsize=9, title="Category")
plt.tight_layout()
save(fig, "05_readiness_category_by_institution.png")

print("\nAnalysis complete. Charts saved to ../outputs/")
