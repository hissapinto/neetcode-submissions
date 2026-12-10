-- Write your query below
WITH raking AS ( -- Cria uma tabela temporária
    SELECT student_id,
        exam_id,
        score,
        -- row cria uma nova coluna numerando todas as linha
        -- Partition reinicia a numeraçao do row baseado em alguma métrica
        ROW_NUMBER() OVER (PARTITION BY student_id ORDER BY score DESC, exam_id ASC) as r
    FROM exam_results
)
SELECT student_id, exam_id, score
FROM raking
WHERE r = 1;