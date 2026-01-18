CREATE OR REPLACE TABLE `{project}.{dataset}.final_out` AS
SELECT * FROM `{project}.{dataset}.q1_out`
UNION ALL
SELECT * FROM `{project}.{dataset}.q2_out`
UNION ALL
SELECT * FROM `{project}.{dataset}.q3_out`;
