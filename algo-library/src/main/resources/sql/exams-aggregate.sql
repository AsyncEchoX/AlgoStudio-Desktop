SELECT s.student_id, s.student_name, c.subject_name,
       COALESCE(t.n, 0) AS attended_exams
FROM Students AS s
CROSS JOIN Subjects AS c
LEFT JOIN (
    SELECT student_id, subject_name, COUNT(*) AS n
    FROM Examinations
    GROUP BY student_id, subject_name
) AS t ON t.student_id = s.student_id
      AND t.subject_name = c.subject_name
ORDER BY s.student_id, c.subject_name;
