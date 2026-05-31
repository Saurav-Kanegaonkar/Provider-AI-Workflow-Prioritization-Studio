# Data Dictionary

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
