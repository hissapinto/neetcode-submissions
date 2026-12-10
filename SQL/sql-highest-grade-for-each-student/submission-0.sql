-- Write your query below
WITH raking AS (
    SELECT student_id,
        exam_id,
        score,
        ROW_NUMBER() OVER (PARTITION BY student_id ORDER BY score DESC, exam_id ASC) as r
    FROM exam_results
)
SELECT student_id, exam_id, score
FROM raking
WHERE r = 1;