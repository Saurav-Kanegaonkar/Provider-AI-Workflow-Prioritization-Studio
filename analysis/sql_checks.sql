-- SQL checks mirror the synthetic CSV outputs in this public portfolio artifact.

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
