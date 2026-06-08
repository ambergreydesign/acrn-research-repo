# ACRN/DAI Change Readiness Research

Qualitative research study for the Anthropology Careers Readiness Network (ACRN) — informing a change readiness screening tool for the Departmental Advisory Initiative (DAI), a year-long program that helps graduate anthropology departments build career readiness infrastructure.

**Researcher:** Amber Davis, MA Interaction Design | University of North Texas  
**Research team:** Jamie Allen, Geoffrey Rose, Caliopy Glaros, P.J. Magness  
**Faculty supervisor:** Dr. Susan Squires  
**Study type:** Qualitative — semi-structured interviews, cross-case comparison  
**Method:** Hybrid deductive-inductive framework analysis (Ritchie & Spencer, 1994)  
**Participants:** n=5 across 3 institutions (1 stalled, 2 in-progress)  
**Conducted:** February–April 2025 via Zoom

---

## Repository Structure

```
acrn-research/
├── data/
│   └── coded_excerpts.csv        # 82 coded excerpts: participant, institution, DAI status,
│                                 # part, excerpt, primary_code, secondary_code, readiness_category, theme
├── analysis/
│   ├── codebook.md               # 29-code two-tier codebook: 17 DAI criteria + 12 inductive codes
│   ├── cross_case_findings.md    # 6 cross-case themes with supporting evidence and screening implications
│   └── analyze.py               # Python: code frequency, theme distribution, institution × theme,
│                                 # DAI criteria by status, readiness category by institution
├── findings/
│   ├── key-findings.md           # 6 findings with direct implications for the screening tool
│   └── summary.md                # Plain-language narrative for non-research audiences
├── instruments/
│   └── interview-guide.md        # 18-question guide across 6 parts with participant log
└── outputs/                      # Generated charts (PNG)
```

---

## Methodological Note

This study uses **framework analysis** — an analytic approach suited to applied research with defined policy questions (Ritchie & Spencer, 1994). The analytical framework was provided by the DAI's own 17-point departmental readiness criteria, which functioned as the a priori deductive code set. Twelve additional codes emerged inductively from the data to capture structural and historical conditions the criteria do not address.

The cross-case comparison design — one stalled engagement placed alongside two in-progress successful engagements — is the source of the study's analytical leverage. Conditions that appear in all three institutions are background. Conditions that differ between successful and stalled cases are candidates for the screening tool.

---

## Key Findings at a Glance

| Finding | Screening Implication |
|---|---|
| Faculty consensus is prerequisite, not product | Treat consensus as a binary gate, not a weighted criterion |
| Applied orientation predicts readiness; theoretical culture predicts resistance | Probe faculty *identity*, not just curriculum offerings |
| Institutional resources are structural, not supplementary | Distinguish funded, service-absorbed, and unsupported participation |
| Organizational trauma disqualifies readiness | Ask directly about leadership vacancies and involuntary reorganizations |
| Materials ambiguity amplifies resistance | Before-and-after case studies and a timeline artifact close a functional gap |
| Enrollment pressure motivates only when collectively processed | Assess whether faculty have *agreed* it's a shared problem, not just whether it's happening |

---

## Themes Developed

1. **Consensus as Prerequisite** — pre-existing faculty buy-in predicts whether engagement can begin and sustain
2. **Applied Orientation as Readiness Signal** — departmental identity (not curriculum) determines whether the premise is contested
3. **Resources Enable, Absence Blocks** — course releases and protected time are structural requirements
4. **Organizational Health Predicts Readiness** — leadership stability and relational continuity determine available capacity
5. **Materials and Clarity as Barrier** — documentation ambiguity opens surface area for faculty avoidance
6. **Enrollment Decline as Motivator** — awareness without collective processing does not generate action

---

## Readiness Screening Framework

The research supports a two-domain screening model:

**Cultural readiness** (consensus, applied orientation, faculty peer relationships, cohesion) — functions as a *threshold gate*. Departments that do not clear this threshold are unlikely to succeed regardless of structural support.

**Structural capacity** (resource commitment, protected time, designated core team, organizational stability) — functions as a *risk profile*. Departments with high cultural readiness but weak structural support can likely succeed with active coaching. Departments with both low culture and low structure should not proceed.

See [`analysis/cross_case_findings.md`](analysis/cross_case_findings.md) for the full analytical memo.

---

## Running the Analysis

```bash
cd analysis
pip3 install pandas matplotlib numpy
python3 analyze.py
# Charts saved to ../outputs/
```

### Charts generated:
- `01_code_frequency_by_tier.png` — All 29 codes ranked, colored by tier (DAI criterion vs. inductive)
- `02_theme_distribution.png` — Theme coverage across the full dataset
- `03_institution_by_theme.png` — Institution × theme matrix comparing stalled vs. in-progress
- `04_dai_criteria_by_status.png` — DAI screening criteria coverage: stalled vs. in-progress departments
- `05_readiness_category_by_institution.png` — West Chester readiness frame (Background / Faculty Attitudes / Resources / Feedback) by institution

---

## Data Notes

**Anonymization:** Participants are identified by participant ID and, where available, a pseudonym used in the original research documentation (DARA, JACOB). West Chester participants are identified by role only (Chair, Coordinator, Faculty). No surnames, institutional details beyond those already in the record, or identifying information is included.

**DAI status:** Each participant is tagged with the current engagement status of their department: `stalled` (Ozarks R2) or `in-progress` (Oregon State, West Chester). Status reflects the department's position at time of interview.

**Coded excerpts:** The `coded_excerpts.csv` was produced through hybrid coding: a priori codes were drawn from the DAI's 17-point screening criteria; inductive codes emerged from patterns across participants. Each excerpt is assigned a primary code (most prominent), an optional secondary code, a readiness category (Background / Faculty Attitudes / Resources / Feedback), and a cross-case theme.

**Readiness category:** The four categories (Background, Faculty Attitudes, Resources, Feedback) derive from the color-coded analysis frame developed in the West Chester site-visit transcripts and applied systematically across all cases.

**Raw data:** Original interview transcripts and annotated PDFs are stored in the parent directory alongside this repo.

---

## Study Design

**Research questions:**
1. What structural and cultural conditions differentiate departments that successfully engage with DAI from those that stall?
2. Which of the DAI's 17 screening criteria are most predictive of engagement success?
3. What conditions not captured by the existing criteria most explain engagement failure?

**Protocol:** 60-minute semi-structured interviews using an 18-question guide across 6 parts (Background → Feedback). See [`instruments/interview-guide.md`](instruments/interview-guide.md).

**Analysis:** Full cross-case analytical narrative in [`analysis/cross_case_findings.md`](analysis/cross_case_findings.md) | Two-tier codebook in [`analysis/codebook.md`](analysis/codebook.md) | Findings in [`findings/key-findings.md`](findings/key-findings.md)
