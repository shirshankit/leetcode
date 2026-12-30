WITH ExamCounts AS (
    SELECT
        student_id,
        subject_name,
        COUNT(*) AS attended_exams
    FROM Examinations
    GROUP BY student_id, subject_name
)
SELECT
    s.student_id,
    s.student_name,
    sub.subject_name,
    COALESCE(e.attended_exams, 0) AS attended_exams
FROM Students AS s
CROSS JOIN Subjects AS sub
LEFT JOIN ExamCounts AS e
  ON s.student_id = e.student_id
 AND sub.subject_name = e.subject_name
ORDER BY s.student_id, sub.subject_name;