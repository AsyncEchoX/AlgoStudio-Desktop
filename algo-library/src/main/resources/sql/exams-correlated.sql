SELECT s.student_id, s.student_name, c.subject_name,
       (SELECT COUNT(*) FROM Examinations AS e
        WHERE e.student_id = s.student_id
          AND e.subject_name = c.subject_name) AS attended_exams
FROM Students AS s
CROSS JOIN Subjects AS c
ORDER BY s.student_id, c.subject_name;
