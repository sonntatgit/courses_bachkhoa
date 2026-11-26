--Ex1
SELECT CONCAT(first_name, ' ', last_name) AS full_name
FROM employees
WHERE salary > (
    SELECT salary
    FROM employees
    WHERE last_name = 'Bull'
);

--Ex2
SELECT CONCAT(first_name, ' ', last_name) AS full_name
FROM employees
WHERE department_id > (
    SELECT department_id
    FROM departments
    WHERE department_name = 'IT'
);

--Ex3
SELECT CONCAT(first_name, ' ', last_name) AS full_name
FROM employees
WHERE manager_id IS NOT NULL
AND department_id IN (
    SELECT d.department_id
    FROM departments d
    JOIN locations on l.location_id = d.location_id
    WHERE l.country_id IN (
        SELECT country_id
        FROM countries
        WHERE country_id = 'US'
        OR country_name = 'United States of America'
    )
);

--Ex4
SELECT CONCAT(first_name, ' ', last_name) AS full_name
FROM employees
WHERE employee_id IN (
    SELECT DISTINCT manager_id
    FROM employees
    WHERE manager_id IS NOT NULL
);

--Ex5
SELECT CONCAT(first_name, ' ', last_name) AS full_name,
       salary
FROM employees
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
);

--Ex6
SELECT CONCAT(first_name, ' ', last_name) AS full_name,
       salary
FROM employees
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
)
AND department_id IN (
    SELECT department_id
    FROM departments
    WHERE dpeartment_name LIKE 'IT%'
);

--Ex7
SELECT first_name, last_name, salary
FROM employees
WHERE salary > (
    SELECT MAX(salary)
    FROM employees
    WHERE last_name = 'Bell'
);

--Ex8
SELECT first_name, last_name, salary
FROM employees e
WHERE salary = (
    SELECT MIN(salary)
    FROM employees
    WHERE department_id = e.department_id
);

--Ex9
SELECT first_name, last_name, salary
FROM employees
WHERE salary > (
    SELECT MAX(salary)
    FROM employees
    WHERE job_id = 'SH_CLERK'
)
ORDER BY salary ASC;

--Ex10
SELECT first_name, last_name
FROM employees
WHERE employee_id NOT IN (
    SELECT DISTINCT manager_id
    FROM employees
    WHERE manager_id IS NOT NULL
);

--Ex11
SELECT employee_id, first_name, last_name, salary
FROM employees e
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
    WHERE department_id = e.department_id
);

--Ex12
WITH NewEmployees AS (
    SELECT *, row_number() OVER (ORDER BY (SELECT NULL)) AS rn
    FROM employees
)
SELECT * FROM NewEmployees
WHERE rn % 2 == 0;

--Ex13
WITH NewEmployees AS (
    SELECT *, row_number() OVER (ORDER BY employee_id DESC) AS rn
    FROM employees
)
SELECT * FROM NewEmployees
WHERE rn == 5;

--Ex14
WITH NewEmployees AS (
    SELECT *, row_number() OVER (ORDER BY employee_id ASC) AS rn
    FROM employees
)
SELECT * FROM NewEmployees
WHERE rn == 4;

--Ex15
SELECT employee_id
FROM employees
ORDER BY employee_id ASC
WHERE employee_id NOT IN (
    SELECT employee_id
    FROM employees
    ORDER BY employee_id DESC
    LIMIT 10
);

--Ex16
SELECT department_id, department_name
FROM departments
WHERE department_id NOT IN (
    SELECT department_id
    FROM employees
    WHERE department_id IS NOT NULL
);

--Ex17
SELECT salary
FROM employees
ORDER BY salary DESC
LIMIT 3;

--Ex18
SELECT salary
FROM employees
ORDER BY salary ASC
LIMIT 3;

--Ex19
SELECT salary
FROM employees
ORDER by salary DESC  
LIMIT n;