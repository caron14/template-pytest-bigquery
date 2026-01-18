CREATE OR REPLACE TABLE `{project}.{dataset}.q2_out` AS
SELECT
  id,
  user_id,
  event_ts,
  value,
  status,
  "negative_value" AS anomaly_type
FROM `{project}.{dataset}.input_table`
WHERE value < 0;
