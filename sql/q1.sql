CREATE OR REPLACE TABLE `{project}.{dataset}.q1_out` AS
SELECT
  id,
  user_id,
  event_ts,
  value,
  status,
  "missing_required" AS anomaly_type
FROM `{project}.{dataset}.input_table`
WHERE id IS NULL
  OR user_id IS NULL
  OR event_ts IS NULL;
