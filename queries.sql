-- Query B1
-- Return name and email of students who joined in the last 30 days

SELECT
    name,
    email
FROM students
WHERE joined_at >= NOW() - INTERVAL '30 days'
ORDER BY joined_at DESC;

-- Query B2
-- Category-wise enrolment statistics

SELECT
    c.category,
    COUNT(e.id) AS total_enrolments,

    COUNT(
        CASE
            WHEN e.completed = TRUE THEN 1
        END
    ) AS completed_enrolments,

    ROUND(
        AVG(
            CASE
                WHEN e.completed = TRUE THEN e.score
            END
        ),
        1
    ) AS average_score,

    ROUND(
        (
            COUNT(
                CASE
                    WHEN e.completed = TRUE THEN 1
                END
            )::NUMERIC
            /
            COUNT(e.id)
        ) * 100,
        1
    ) AS completion_rate

FROM courses c
JOIN enrolments e
ON c.id = e.course_id

GROUP BY c.category

HAVING COUNT(e.id) >= 5

ORDER BY completion_rate DESC;

-- Query B3
-- Students enrolled in more than 2 courses
-- and completed none of them

SELECT
    s.name,
    s.email,
    s.city,
    COUNT(e.id) AS enrolment_count

FROM students s
JOIN enrolments e
ON s.id = e.student_id

GROUP BY
    s.id,
    s.name,
    s.email,
    s.city

HAVING
    COUNT(e.id) > 2
    AND
    COUNT(
        CASE
            WHEN e.completed = TRUE THEN 1
        END
    ) = 0

ORDER BY enrolment_count DESC;

-- Query B4 (CTE)
-- Top 3 students by total score across completed courses

WITH student_scores AS (

    SELECT
        s.name,
        SUM(e.score) AS total_score,
        COUNT(e.id) AS courses_completed

    FROM students s

    JOIN enrolments e
    ON s.id = e.student_id

    WHERE e.completed = TRUE

    GROUP BY
        s.id,
        s.name
)

SELECT
    name,
    total_score,
    courses_completed

FROM student_scores

ORDER BY total_score DESC

LIMIT 3;