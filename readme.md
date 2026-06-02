# Encephrom Technical Task — Vidish Worah

## Setup & Running

### Prerequisites
1.Python 3.9+
2. pip

### Install Dependencies
pip install -r requirements.txt

### Run Task A1
python task_a1.py

### Run Task A2
python task_a2.py

### Files Included
1. task_a1.py
2. task_a2.py
3. queries.sql
4. requirements.txt
5. README.md

---

# Section A — Python

## A1 — Data Processing

### Approach

For this task, I filtered students who submitted their assignments and scored above 70, then sorted them by score in descending order. I calculated average scores separately for Python and Java students, identified the highest-scoring student who did not submit, assigned grades based on score ranges, and generated a grade distribution summary.

### Output
--- Students who submitted and scored above 70 (sorted by score) ---
Vikram Rao: 95
Rahul Verma: 91
Deepa Nair: 88
Priya Sharma: 82
Meera Krishnan: 79
Arjun Patel: 73

--- Average scores by language ---
Python average: 74.2
Java average: 73.2

--- Highest scorer who did not submit ---
Sneha Joshi: 55

--- Submitted students with grades ---
{'name': 'Priya Sharma', 'score': 82, 'language': 'Python', 'submitted': True, 'grade': 'B'}
{'name': 'Rahul Verma', 'score': 91, 'language': 'Java', 'submitted': True, 'grade': 'A'}
{'name': 'Ananya Singh', 'score': 67, 'language': 'Python', 'submitted': True, 'grade': 'C'}
{'name': 'Deepa Nair', 'score': 88, 'language': 'Python', 'submitted': True, 'grade': 'A'}
{'name': 'Arjun Patel', 'score': 73, 'language': 'Java', 'submitted': True, 'grade': 'B'}
{'name': 'Vikram Rao', 'score': 95, 'language': 'Java', 'submitted': True, 'grade': 'A'}
{'name': 'Meera Krishnan', 'score': 79, 'language': 'Python', 'submitted': True, 'grade': 'B'}
{'name': 'Rohan Gupta', 'score': 62, 'language': 'Java', 'submitted': True, 'grade': 'C'}

--- Grade distribution ---
Grade A: 3
Grade B: 3
Grade C: 2

---

## A2 — API Call

### Approach

I used the requests library to fetch data from the JSONPlaceholder API. The solution is divided into functions for fetching posts, counting posts per user, identifying the top contributor, retrieving user details, and finding posts whose titles contain the word "qui". Error handling was implemented using try-except blocks to ensure the program exits gracefully if an API request fails.

### Output
--- Posts per user (sorted by count) ---
User 1: 10 posts
User 2: 10 posts
User 3: 10 posts
User 4: 10 posts
User 5: 10 posts
User 6: 10 posts
User 7: 10 posts
User 8: 10 posts
User 9: 10 posts
User 10: 10 posts

--- Top contributor ---
Name: Leanne Graham
Email: Sincere@april.biz
Company: Romaguera-Crona
Posts: 10

--- Posts with 'qui' in title ---
Count: 33
Titles:
 - qui est esse
 - ea molestias quasi exercitationem repellat qui ipsa sit aut
 - dolorem eum magni eos aperiam quia
 - optio molestias id quia eum
 - et ea vero quia laudantium autem
 - in quibusdam tempore odit est dolorem
 - adipisci placeat illum aut reiciendis qui
 - asperiores ea ipsam voluptatibus modi minima quia sint
 - dolor sint quo a velit explicabo quia nam
 - rem alias distinctio quo quis
 - est et quae odit qui non
 - delectus ullam et corporis nulla voluptas sequi
 - ullam ut quidem id aut vel consequuntur
 - doloremque illum aliquid sunt
 - qui explicabo molestiae dolorem
 - quibusdam cumque rem aut deserunt
 - repellendus qui recusandae incidunt voluptates tenetur qui omnis exercitationem
 - soluta aliquam aperiam consequatur illo quis voluptas
 - qui enim et consequuntur quia animi quis voluptate quibusdam
 - sit asperiores ipsam eveniet odio non quia
 - qui et at rerum necessitatibus
 - qui commodi dolor at maiores et quis id accusantium
 - consequatur placeat omnis quisquam quia reprehenderit fugit veritatis facere
 - beatae enim quia vel
 - aliquid eos sed fuga est maxime repellendus
 - odio quis facere architecto reiciendis optio
 - consequuntur deleniti eos quia temporibus ab aliquid at
 - pariatur consequatur quia magnam autem omnis non amet
 - placeat quia et porro iste
 - nostrum quis quasi placeat
 - sint soluta et vel magnam aut ut sed qui
 - qui qui voluptates illo iste minima
 - quaerat velit veniam amet cupiditate aut numquam ut sequi

### AI Tools Used

I used ChatGPT for guidance on code structure, debugging, and understanding the requirements. All code was reviewed, understood, and tested before submission.


# Section B — SQL

## Query B1

Returns the name and email of students who joined within the last 30 days, ordered by most recent join date.
-- query B1
SELECT
    name,
    email
FROM students
WHERE joined_at >= NOW() - INTERVAL '30 days'
ORDER BY joined_at DESC;

## Query B2

Returns category-wise enrolment statistics including total enrolments, completed enrolments, average score, and completion rate.

-- query B2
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

## Query B3

Returns students enrolled in more than two courses who have not completed any courses.

-- query B3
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

## Query B4 (CTE Version)

Returns the top three students by total score across completed courses.

-- query B4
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


# Section C — Java Code Reading

## C1 — What generateReport does

The method appears to coordinate the report generation process by collecting data, processing it, and producing a final report output.

## C2 — The performance problem

The likely performance issue is repeatedly performing expensive operations such as database queries or API calls inside loops, which can significantly increase execution time as the dataset grows.

## C3 — What isActiveUser does

The method checks whether a user satisfies the required conditions to be considered active and returns a boolean result.

## C4 — What .orElse(false) does

`.orElse(false)` returns the value stored in an Optional if it exists; otherwise, it returns `false`.

# What I Found Challenging

The API task was the most challenging part because it required working with external data, organizing the solution into reusable functions, and implementing proper error handling. I spent additional time testing edge cases to ensure the script behaved correctly when requests failed.


# What I Would Do Differently With More Time

With more time, I would add unit tests, improve logging, separate utility functions into dedicated modules, and provide more comprehensive documentation. I would also add validation and additional error handling for unexpected API responses.

# Time Taken

Approximately 2–3 hours, including coding, testing, debugging, and documentation.
