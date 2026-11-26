--Ex1
SELECT COUNT(DISTINCT job_id) AS number_of_jobs
FROM employees;

--Ex2
SELECT department_id, SUM(salary) AS total_salary
FROM employees
GROUP BY department_id;

--Ex3
SELECT job_id, MIN(salary) AS minimum_salary
FROM employees
GROUP BY job_id;

--Ex4
SELECT MAX(e.salary) AS maximum_salary
FROM employees e
JOIN jobs j ON e.job_id = j.job_id
WHERE j.job_title = 'Programmer';

--Ex5
SELECT AVG(salary) AS average_salary, COUNT(*) AS number_of_employees
FROM employees
WHERE department_id = 90;

--Ex6
SELECT MAX(salary) AS highest_salary,
       MIN(salary) AS lowest_salary,
       SUM(salary) AS total_salary,
       AVG(salary) AS average_salary
FROM employees;

--Ex7
SELECT job_id, MAX(salary) - MIN(salary) AS salary_difference
FROM employees
GROUP BY job_id;

--Ex8
SELECT manager_id, MIN(salary) AS lowest_salary
FROM employees
GROUP BY manager_id;

--Ex9
SELECT e.job_id, AVG(e.salary) AS average_salary
FROM employees e
JOIN jobs j ON e.job_id = j.job_id
WHERE j.job_title NOT LIKE 'Programmer'
GROUP BY e.job_id;

--Ex10
SELECT job_id, MAX(salary) AS maximum_salary
FROM employees
GROUP BY job_id
HAVING MAX(salary) >= 4000;

--Ex11
SELECT department_id, AVG(salary) AS average_salary
FROM employees
GROUP BY department_id
HAVING COUNT(employee_id) > 10;