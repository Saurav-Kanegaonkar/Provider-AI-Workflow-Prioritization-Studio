# Provider AI Workflow Prioritization Studio

An interactive product ownership portfolio artifact for a Medicare Advantage provider operations team. The studio turns provider workflow evidence, AI fit, data readiness, risk, effort, and stakeholder alignment into a ranked product pilot queue, then converts the top opportunity into PRD-ready user stories, acceptance criteria, release gates, and outcome measures.

## What This Project Shows

Provider-facing AI work usually fails when teams jump from a pain point to an automation idea. This artifact shows a more disciplined product owner workflow:

- Size provider and member impact before choosing a feature.
- Compare AI suitability with data readiness and regulatory risk.
- Translate a priority decision into user stories, acceptance criteria, dependencies, and test cases.
- Gate release readiness on data quality, human approval, training, and measurable outcomes.

## Screenshots

![Priority cockpit](docs/images/priority-cockpit.png)

Caption: The priority cockpit ranks AI-enabled provider workflow opportunities by access impact, provider burden, quality gap, AI fit, data readiness, risk, effort, and stakeholder alignment.

![PRD handoff](docs/images/prd-handoff.png)

Caption: The PRD handoff surface turns the top workflow into user stories, acceptance criteria, dependencies, and test cases that an agile delivery team can size.

![Release gates](docs/images/release-gates.png)

Caption: The release gate surface shows discovery, pilot, rollout, data quality, and measurement gates before scaling an AI-enabled provider workflow.

## Data Strategy

All data is deterministic synthetic data generated for a public portfolio artifact. It does not represent real members, providers, plans, claims, authorizations, referrals, quality records, support tickets, employees, source systems, or company performance.

The data is modeled on common Medicare Advantage provider operations patterns:

- Referral routing and specialty access.
- Prior authorization status questions.
- Care gap closure workflows.
- Provider portal eligibility lookup.
- Care transition summaries.
- Provider documentation campaigns.
- Network escalation triage.
- Quality measure attestation.
- Appointment access triage.

The scoring model uses weighted product inputs: member access impact, provider burden, quality gap, AI fit, data readiness, stakeholder alignment, regulatory risk, and delivery effort. The highest ranked workflow is specialty referral routing, with a priority score of 74.7.

## Files

- `index.html`: Static app shell with three artifact surfaces.
- `src/app.js`: Loads the generated application payload and renders the workflow cockpit, PRD surface, and release gates.
- `src/styles.css`: Responsive product studio styling.
- `scripts/score_operating_data.py`: Regenerates synthetic data, analysis outputs, and the app payload.
- `scripts/capture_screenshots.cjs`: Captures README screenshots.
- `data/`: Synthetic source-style datasets.
- `analysis/outputs/`: Ranked workflow queue, PRD story map, release plan, quality gates, summary, and app payload.

## Role Connection

This artifact demonstrates product ownership for AI-enabled provider workflows: discovery synthesis, prioritization, stakeholder tradeoff management, requirements definition, acceptance criteria, release planning, and outcome measurement. It is intentionally not a plain dashboard, because the core job is turning ambiguous provider problems into delivered product capabilities.

## Run Locally

```bash
npm run analyze
npm run start
```

Then open `http://localhost:4173`.

## Scope

This is a static public portfolio artifact with reproducible synthetic data and transparent scoring logic. It does not connect to live provider portals, EHRs, claims systems, authorization systems, care management platforms, contact center systems, AI services, ticketing tools, production databases, or private healthcare records. It shows how a product owner can structure the evidence, decisions, requirements, and release gates for a provider-facing AI workflow pilot.
