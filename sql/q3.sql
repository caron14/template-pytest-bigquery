CREATE OR REPLACE TABLE `{project}.{dataset}.q3_out` AS
SELECT
  id,
  user_id,
  event_ts,
  value,
  status,
  "duplicate_id" AS anomaly_type
FROM `{project}.{dataset}.input_table`
WHERE id IN (
  SELECT id
  FROM `{project}.{dataset}.input_table`
  GROUP BY id
  HAVING COUNT(*) > 1
);
