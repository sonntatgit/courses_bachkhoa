 --Ex1
SELECT first_name, hire_date
FROM employees
WHERE hire_date BETWEEN '1987-06-01' AND '1987-07-30';

--Ex2
SELECT first_name, last_name
FROM employees
WHERE EXTRACT(MONTH FROM hire_date) = 6;

--Ex3
SELECT first_name
FROM employees
WHERE EXTRACT(YEAR FROM hire_date) = 1987;

--Ex4
SELECT d.department_name,
CONCAT(e.first_name, ' ', e.last_name) AS manager_name,
e.salary
FROM departments d
JOIN employees e ON d.manager_id = e.employee_id
WHERE EXTRACT(YEAR FROM AGE(CURRENT_DATE, e.hire_date)) > 5;

--Ex5
SELECT  e.employee_id,
        e.last_name, 
        DATE_TRUNC('month',e.hire_date + INTERVAL '1 month') :: date AS first_salary_date
FROM employees e;

--Ex6
SELECT first_name,
       hire_date,
       EXTRACT(YEAR FROM AGE(CURRENT_DATE, hire_date)) AS years_of_experience
FROM employees;

--Ex7
SELECT  department_id,
        EXTRACT(YEAR FROM(hire_date)) as hire_year,
        COUNT(employee_id)
FROM employees
GROUP BY   
        department_id,
        EXTRACT(YEAR FROM(hire_date));