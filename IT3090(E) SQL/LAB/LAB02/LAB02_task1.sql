--Ex1
SELECT first_name AS "First Name", last_name AS "Last Name"
FROM employees;

--Ex2
SELECT DISTINCT department_id
FROM employees;

--Ex3
SELECT *
FROM employees
WHERE YEAR(hire_date) = 2022;

--Ex4
SELECT first_name, last_name, salary, salary * 0.15 AS PF
FROM employees;

--Ex5
SELECT first_name, last_name, salary, salary * 0.15 AS PF
FROM employees
WHERE salary * 0.15 > 10000;

--Ex6
SELECT e.*, d.*
FROM employees e
JOIN departments d
ON e.department_id = d.department_id;

--Ex7
SELECT 171 * 214 + 625 AS Result;

--Ex8
SELECT CONCAT(first_name, ' ', last_name) AS Employee_Name
FROM employees;

--Ex9
SELECT TRIM(first_name) AS first_name
FROM employees;

--Ex10
SELECT *
FROM employees
LIMIT 10;

--Ex11
SELECT first_name, last_name, ROUND(salary / 12, 2) AS monthly_salary
FROM employees;

--Ex13
SELECT first_name, last_name, ROUND(salary / 12, 2) AS monthly_salary
FROM employees
WHERE salary / 12 < 5000;

