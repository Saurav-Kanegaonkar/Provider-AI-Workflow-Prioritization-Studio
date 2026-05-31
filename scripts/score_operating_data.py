import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "analysis" / "outputs"
ANALYSIS = ROOT / "analysis"
DATA.mkdir(exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)


WORKFLOWS = [
    {
        "workflow_id": "WF001",
        "workflow_name": "Specialty referral routing",
        "domain": "Member access",
        "primary_persona": "Network medical group coordinator",
        "problem": "Initial specialist visits require too many manual checks across eligibility, network, and referral notes.",
        "member_access_impact": 94,
        "provider_burden": 86,
        "quality_gap": 77,
        "ai_fit": 84,
        "data_readiness": 78,
        "regulatory_risk": 43,
        "stakeholder_alignment": 91,
        "delivery_effort": 61,
        "recommendation": "Pilot referral copilot for cardiology and dermatology request triage.",
    },
    {
        "workflow_id": "WF002",
        "workflow_name": "Prior authorization status resolution",
        "domain": "Provider service",
        "primary_persona": "Provider office staff",
        "problem": "Provider offices call for authorization status because portal status language does not map to next actions.",
        "member_access_impact": 88,
        "provider_burden": 91,
        "quality_gap": 65,
        "ai_fit": 81,
        "data_readiness": 73,
        "regulatory_risk": 52,
        "stakeholder_alignment": 87,
        "delivery_effort": 68,
        "recommendation": "Ship a status explainer with suggested next action and escalation guardrails.",
    },
    {
        "workflow_id": "WF003",
        "workflow_name": "Care gap closure outreach",
        "domain": "Quality performance",
        "primary_persona": "Value based care program manager",
        "problem": "Care gap outreach lists are not prioritized by provider capacity, member risk, and appointment availability.",
        "member_access_impact": 82,
        "provider_burden": 70,
        "quality_gap": 94,
        "ai_fit": 78,
        "data_readiness": 82,
        "regulatory_risk": 36,
        "stakeholder_alignment": 88,
        "delivery_effort": 56,
        "recommendation": "Create a ranked care gap worklist with reason codes and provider level suppression rules.",
    },
    {
        "workflow_id": "WF004",
        "workflow_name": "Provider portal eligibility lookup",
        "domain": "Digital self service",
        "primary_persona": "Front desk scheduler",
        "problem": "Eligibility lookup works for simple cases but ambiguous dual eligible and plan transition cases trigger calls.",
        "member_access_impact": 71,
        "provider_burden": 83,
        "quality_gap": 55,
        "ai_fit": 72,
        "data_readiness": 86,
        "regulatory_risk": 38,
        "stakeholder_alignment": 74,
        "delivery_effort": 42,
        "recommendation": "Add eligibility explanation patterns and a self service exception path.",
    },
    {
        "workflow_id": "WF005",
        "workflow_name": "Post acute transition summary",
        "domain": "Care coordination",
        "primary_persona": "Care transition nurse",
        "problem": "Discharge notes are long, late, and hard to convert into provider follow up tasks.",
        "member_access_impact": 85,
        "provider_burden": 68,
        "quality_gap": 89,
        "ai_fit": 91,
        "data_readiness": 61,
        "regulatory_risk": 64,
        "stakeholder_alignment": 82,
        "delivery_effort": 79,
        "recommendation": "Prototype summarization only after source document timeliness and consent controls are confirmed.",
    },
    {
        "workflow_id": "WF006",
        "workflow_name": "Risk adjustment document chase",
        "domain": "Provider documentation",
        "primary_persona": "Provider relations specialist",
        "problem": "Chart request campaigns create provider fatigue because the same offices receive overlapping asks.",
        "member_access_impact": 52,
        "provider_burden": 88,
        "quality_gap": 73,
        "ai_fit": 69,
        "data_readiness": 76,
        "regulatory_risk": 71,
        "stakeholder_alignment": 66,
        "delivery_effort": 64,
        "recommendation": "Consolidate request logic before adding automation to outreach copy or routing.",
    },
    {
        "workflow_id": "WF007",
        "workflow_name": "Network escalation triage",
        "domain": "Network management",
        "primary_persona": "Network account manager",
        "problem": "Escalations arrive through email, tickets, and market calls with no shared severity rubric.",
        "member_access_impact": 79,
        "provider_burden": 75,
        "quality_gap": 62,
        "ai_fit": 74,
        "data_readiness": 69,
        "regulatory_risk": 48,
        "stakeholder_alignment": 84,
        "delivery_effort": 51,
        "recommendation": "Introduce an intake classifier and weekly severity review before automating follow up.",
    },
    {
        "workflow_id": "WF008",
        "workflow_name": "Quality measure attestation",
        "domain": "Stars and quality",
        "primary_persona": "Quality operations analyst",
        "problem": "Measure evidence is captured in inconsistent formats across delegated groups and provider portals.",
        "member_access_impact": 66,
        "provider_burden": 72,
        "quality_gap": 92,
        "ai_fit": 73,
        "data_readiness": 67,
        "regulatory_risk": 58,
        "stakeholder_alignment": 79,
        "delivery_effort": 66,
        "recommendation": "Standardize evidence templates and validation checks before any extraction assistant.",
    },
    {
        "workflow_id": "WF009",
        "workflow_name": "Appointment slot availability triage",
        "domain": "Access operations",
        "primary_persona": "Market development lead",
        "problem": "Provider directory access signals do not reveal where appointment slots are actually constrained.",
        "member_access_impact": 92,
        "provider_burden": 63,
        "quality_gap": 68,
        "ai_fit": 77,
        "data_readiness": 57,
        "regulatory_risk": 49,
        "stakeholder_alignment": 85,
        "delivery_effort": 72,
        "recommendation": "Run discovery on slot inventory feeds and manual callback loops before sizing a product build.",
    },
]


EVIDENCE_TYPES = [
    ("Provider interview", 0.30),
    ("Provider service ticket", 0.24),
    ("Workflow observation", 0.18),
    ("Quality operations request", 0.16),
    ("Data quality signal", 0.12),
]


STORIES = [
    {
        "story_id": "US-101",
        "epic": "Referral copilot intake",
        "persona": "Provider office staff",
        "story": "As provider office staff, I need to see whether a referral can move forward without another call so that I can schedule the member faster.",
        "acceptance": "Given an eligible member and an in network specialty, the experience shows the next action, required document status, and escalation reason when blocked.",
        "test_case": "Validate cardiology and dermatology scenarios for eligible, missing document, and out of network combinations.",
        "dependency": "Eligibility, provider directory, referral note extract",
        "priority": "Must",
    },
    {
        "story_id": "US-102",
        "epic": "Referral copilot intake",
        "persona": "Network management",
        "story": "As a network manager, I need to see which medical groups generate repeated referral friction so that I can target enablement and contract follow up.",
        "acceptance": "Given seven days of referral events, the view groups friction by medical group, specialty, blocked reason, and aging band.",
        "test_case": "Confirm totals reconcile to raw event counts and protected member fields are not exposed.",
        "dependency": "Referral event feed, group roster, specialty taxonomy",
        "priority": "Must",
    },
    {
        "story_id": "US-103",
        "epic": "AI next action explanation",
        "persona": "Provider relations specialist",
        "story": "As a provider relations specialist, I need AI suggested explanations to be evidence linked so that I can trust and edit the message before sharing it.",
        "acceptance": "Every suggested explanation shows source fields, confidence, excluded fields, and a human approval step.",
        "test_case": "Force low confidence, missing source, and conflicting source scenarios and confirm the assistant withholds the answer.",
        "dependency": "Governed prompt template, source citation layer, audit log",
        "priority": "Must",
    },
    {
        "story_id": "US-104",
        "epic": "Release measurement",
        "persona": "Product owner",
        "story": "As a product owner, I need a release measurement pack so that I can prove whether provider calls, cycle time, and member access improved.",
        "acceptance": "The release view compares pre and post metrics for call deflection, referral cycle time, escalation rate, and exception rework.",
        "test_case": "Confirm baseline windows, pilot cohorts, and exclusion rules are visible before signoff.",
        "dependency": "Contact center reason codes, referral timestamps, pilot cohort registry",
        "priority": "Should",
    },
]


RELEASES = [
    {
        "phase": "Discovery sprint",
        "weeks": "1 to 2",
        "goal": "Validate referral pain, source system coverage, and no automation zones.",
        "exit_criteria": "Eight provider interviews, source map signed, risk controls reviewed.",
        "owner": "Product owner",
        "status": "Ready",
    },
    {
        "phase": "Pilot build",
        "weeks": "3 to 6",
        "goal": "Build next action logic, PRD stories, and measurement events for two specialties.",
        "exit_criteria": "Acceptance tests passed, support runbook drafted, training preview approved.",
        "owner": "IT delivery lead",
        "status": "Needs data contract",
    },
    {
        "phase": "Market pilot",
        "weeks": "7 to 10",
        "goal": "Run with selected groups and compare baseline to pilot outcomes.",
        "exit_criteria": "Call deflection above 12 percent and no increase in access complaints.",
        "owner": "Network management",
        "status": "Sequenced",
    },
    {
        "phase": "Scaled rollout",
        "weeks": "11 to 14",
        "goal": "Expand to additional specialties with governance review and stakeholder comms.",
        "exit_criteria": "Quality, compliance, provider leadership, and service teams sign launch checklist.",
        "owner": "Provider leadership",
        "status": "Guardrailed",
    },
]


QUALITY_CHECKS = [
    ("Q001", "Referral timestamps complete", "Referral feed", 96.4, "Pass", "Cycle time can be measured for pilot specialties."),
    ("Q002", "Provider directory specialty aligned", "Provider directory", 88.2, "Watch", "Directory taxonomy needs normalization before scale."),
    ("Q003", "Eligibility reason code present", "Eligibility service", 91.7, "Watch", "Dual eligible exceptions need manual review."),
    ("Q004", "Call reason code usable", "Contact center", 83.5, "Fail", "Provider service calls need reason code cleanup before ROI readout."),
    ("Q005", "AI prompt source citation present", "Prototype prompt log", 99.1, "Pass", "Every generated next action must show source fields."),
]


def score_workflow(row):
    return round(
        row["member_access_impact"] * 0.22
        + row["provider_burden"] * 0.18
        + row["quality_gap"] * 0.16
        + row["ai_fit"] * 0.14
        + row["data_readiness"] * 0.12
        + row["stakeholder_alignment"] * 0.10
        - row["regulatory_risk"] * 0.05
        - row["delivery_effort"] * 0.03,
        1,
    )


def write_csv(path, rows, fieldnames):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


for workflow in WORKFLOWS:
    workflow["priority_score"] = score_workflow(workflow)
    workflow["decision"] = "Build now" if workflow["priority_score"] >= 68 else "Discover" if workflow["priority_score"] >= 62 else "Watch"

priority = sorted(WORKFLOWS, key=lambda row: row["priority_score"], reverse=True)

evidence_rows = []
for workflow in WORKFLOWS:
    base = workflow["member_access_impact"] + workflow["provider_burden"] + workflow["quality_gap"]
    for index, (signal_type, weight) in enumerate(EVIDENCE_TYPES, start=1):
        volume = round(base * weight + index * 3)
        evidence_rows.append(
            {
                "evidence_id": f"{workflow['workflow_id']}-{index}",
                "workflow_id": workflow["workflow_id"],
                "signal_type": signal_type,
                "signal_volume": volume,
                "severity": round((workflow["provider_burden"] * 0.45 + workflow["member_access_impact"] * 0.35 + workflow["quality_gap"] * 0.20) / 10, 1),
                "insight": f"{signal_type} confirms friction in {workflow['workflow_name'].lower()}.",
            }
        )

write_csv(DATA / "workflow_candidates.csv", priority, list(priority[0].keys()))
write_csv(DATA / "provider_evidence.csv", evidence_rows, list(evidence_rows[0].keys()))
write_csv(DATA / "prd_story_map.csv", STORIES, list(STORIES[0].keys()))
write_csv(DATA / "release_plan.csv", RELEASES, list(RELEASES[0].keys()))
write_csv(
    DATA / "data_quality_checks.csv",
    [
        {
            "check_id": check_id,
            "check_name": check_name,
            "source": source,
            "pass_rate": pass_rate,
            "status": status,
            "decision_use": decision_use,
        }
        for check_id, check_name, source, pass_rate, status, decision_use in QUALITY_CHECKS
    ],
    ["check_id", "check_name", "source", "pass_rate", "status", "decision_use"],
)

write_csv(OUT / "workflow_priority_queue.csv", priority, list(priority[0].keys()))
write_csv(OUT / "prd_story_map.csv", STORIES, list(STORIES[0].keys()))
write_csv(OUT / "release_plan.csv", RELEASES, list(RELEASES[0].keys()))
write_csv(
    OUT / "data_quality_queue.csv",
    [
        {
            "check_id": check_id,
            "check_name": check_name,
            "source": source,
            "pass_rate": pass_rate,
            "status": status,
            "decision_use": decision_use,
        }
        for check_id, check_name, source, pass_rate, status, decision_use in QUALITY_CHECKS
    ],
    ["check_id", "check_name", "source", "pass_rate", "status", "decision_use"],
)

summary = {
    "candidate_workflows": len(WORKFLOWS),
    "evidence_records": len(evidence_rows),
    "top_workflow": priority[0]["workflow_name"],
    "top_priority_score": priority[0]["priority_score"],
    "build_now_count": sum(1 for row in priority if row["decision"] == "Build now"),
    "watch_or_discover_count": sum(1 for row in priority if row["decision"] != "Build now"),
    "quality_fail_count": sum(1 for row in QUALITY_CHECKS if row[4] == "Fail"),
}
(OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")

payload = {
    "summary": summary,
    "workflows": priority,
    "evidence": evidence_rows,
    "stories": STORIES,
    "releases": RELEASES,
    "qualityChecks": [
        {
            "check_id": check_id,
            "check_name": check_name,
            "source": source,
            "pass_rate": pass_rate,
            "status": status,
            "decision_use": decision_use,
        }
        for check_id, check_name, source, pass_rate, status, decision_use in QUALITY_CHECKS
    ],
}
(OUT / "app_payload.json").write_text(json.dumps(payload, indent=2) + "\n")

(ANALYSIS / "executive_findings.md").write_text(
    f"""# Executive Findings

## What I analyzed

I modeled {summary['candidate_workflows']} Medicare Advantage provider operations workflows across member access, provider burden, quality gap, AI fit, data readiness, risk, stakeholder alignment, and delivery effort. The goal was to decide which AI-enabled provider workflow should move from discovery into a build-ready product brief.

## Findings

- Highest priority workflow: {summary['top_workflow']} with a priority score of {summary['top_priority_score']}.
- {summary['build_now_count']} workflows qualify as build-now candidates after risk and effort penalties.
- The leading opportunity is not just an automation idea. It has clear user pain, measurable access impact, stakeholder alignment, and enough source data to support a controlled pilot.
- The largest measurement gap is contact center reason-code quality, which must be fixed before making a confident ROI claim.

## Recommendation

Start with a narrow referral routing copilot pilot, pair it with human approval and source citations, and measure call deflection, referral cycle time, escalation rate, and access complaints before expanding to additional specialties.
"""
)

(ANALYSIS / "analysis_plan.md").write_text(
    """# Analysis Plan

## Objective

Prioritize AI-enabled provider workflow opportunities and translate the top candidate into PRD-ready stories, acceptance criteria, release gates, and measurement requirements.

## Method

1. Score each workflow across access impact, provider burden, quality gap, AI fit, data readiness, stakeholder alignment, regulatory risk, and delivery effort.
2. Validate the top queue against synthetic provider interviews, service tickets, workflow observations, quality requests, and data quality signals.
3. Convert the winning candidate into user stories, acceptance criteria, dependencies, and test cases.
4. Gate release decisions on source data quality, operational readiness, human approval, and measurable provider and member outcomes.

## Outcome Metrics

- Provider call deflection.
- Referral cycle time.
- Escalation rate.
- Access complaint rate.
- Rework caused by missing or inconsistent source data.
"""
)

(ANALYSIS / "sql_checks.sql").write_text(
    """-- SQL checks mirror the synthetic CSV outputs in this public portfolio artifact.

-- Highest priority workflow candidates
select
  workflow_id,
  workflow_name,
  priority_score,
  decision
from workflow_priority_queue
order by priority_score desc;

-- Data quality gates that block release confidence
select
  check_id,
  check_name,
  source,
  pass_rate,
  status
from data_quality_queue
where status <> 'Pass';

-- PRD stories with dependencies
select
  story_id,
  epic,
  priority,
  dependency
from prd_story_map
where priority in ('Must', 'Should');
"""
)

(DATA / "README.md").write_text(
    """# Data Sources

All datasets are deterministic synthetic data for a public portfolio artifact. They do not represent real members, providers, plans, claims, authorizations, referrals, quality records, support tickets, employees, source systems, or company performance.

The data is modeled on common Medicare Advantage provider operations patterns: referral routing, prior authorization status questions, care gap closure, provider portal eligibility lookup, care transition summaries, documentation campaigns, network escalations, quality measure attestation, and appointment access triage.

## Files

- `workflow_candidates.csv`: AI-enabled provider workflow opportunities with product scoring inputs.
- `provider_evidence.csv`: Synthetic interview, ticket, observation, quality, and data quality signals.
- `prd_story_map.csv`: User stories, acceptance criteria, dependencies, and test cases for the top workflow.
- `release_plan.csv`: Discovery, pilot, rollout, and governance phases.
- `data_quality_checks.csv`: Source readiness checks that gate release confidence.

## Generation

Run `python3 scripts/score_operating_data.py` from the project root to regenerate the CSVs, analysis outputs, and application payload.
"""
)

(ROOT / "data_dictionary.md").write_text(
    """# Data Dictionary

## workflow_candidates.csv

- `workflow_id`: Stable workflow identifier.
- `workflow_name`: Provider operation or product workflow.
- `domain`: Business area the workflow supports.
- `primary_persona`: Main user or stakeholder.
- `problem`: Product discovery problem statement.
- `member_access_impact`: Synthetic 0 to 100 estimate of access impact.
- `provider_burden`: Synthetic 0 to 100 estimate of provider administrative burden.
- `quality_gap`: Synthetic 0 to 100 estimate of quality performance relevance.
- `ai_fit`: Synthetic 0 to 100 estimate of AI suitability.
- `data_readiness`: Synthetic 0 to 100 estimate of source data readiness.
- `regulatory_risk`: Synthetic 0 to 100 estimate of compliance and safety risk.
- `stakeholder_alignment`: Synthetic 0 to 100 estimate of cross-functional alignment.
- `delivery_effort`: Synthetic 0 to 100 estimate of build and change effort.
- `priority_score`: Weighted product priority score.
- `decision`: Build now, Discover, or Watch.
- `recommendation`: Product next step.

## provider_evidence.csv

Synthetic discovery signals that support the priority queue.

## prd_story_map.csv

Build-ready user stories, acceptance criteria, test cases, dependencies, and priority.

## release_plan.csv

Release phase, timing, goal, exit criteria, owner, and status.

## data_quality_checks.csv

Data quality checks used as release gates.
"""
)

(ROOT / "STATUS.md").write_text(
    """# Status

- Status: upgraded through the Portfolio Artifact Upgrade Workflow.
- Safe to link as a provider AI workflow product ownership portfolio artifact after changes are pushed.
- README uses company-domain language and does not name the target company.
- Synthetic data is clearly labeled and reproducible.
"""
)

print(f"Generated {summary['candidate_workflows']} workflow candidates and {summary['evidence_records']} evidence records.")
print(f"Top workflow: {summary['top_workflow']} ({summary['top_priority_score']})")
