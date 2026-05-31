# Data Sources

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
