--Ex1
SELECT d.location_id, l.street_address, l.city, l.state_province, c.country_name
FROM departments d
JOIN locations l ON d.location_id = l.location_id
JOIN countries c ON l.country_id = c.country_id;

--Ex2
SELECT e.first_name, e.last_name, e.department_id, d.department_name
FROM employees e
JOIN departments d ON d.department_id = e.department_id;

--Ex3
SELECT e.first_name, e.last_name, j.job_title, d.department_id, d.department_name
FROM employees e
JOIN jobs j ON e.job_id = j.job_id
JOIN departments d ON e.department_id = d.department_id
JOIN locations l ON d.location_id = l.location_id
WHERE l.city = 'London';

--Ex4
SELECT e.employee_id, e.last_name AS employee_name, m.employee_id AS manager_id, m.last_name AS manager_name
FROM employees e
JOIN employees m ON e.manager_id = m.employee_id;

--Ex5
SELECT e.first_name, e.last_name, e.hire_date
FROM employees e
WHERE e.hire_date > (
        SELECT MAX(hire_date)
        FROM employees
        WHERE last_name = 'Jones'
);

--Ex6
SELECT jh.employee_id, j.job_title, DATEDIFF(jh.end_date, jh.start_date) AS days_worked
FROM job_history jh
JOIN jobs j ON jh.job_id = j.job_id
WHERE jh.department_id = 90;

--Ex7
SELECT d.department_name, CONCAT(e.first_name, ' ', e.last_name) AS manager_name, l.city
FROM departments d
JOIN employees e ON d.manager_id = e.employee_id
JOIN locations l ON d.location_id = l.location_id;

--Ex8
SELECT j.job_title, e.employee_id, CONCAT(e.first_name, ' ', e.last_name) AS employee_name, (e.salary - j.min_salary) AS salary_difference
FROM employees e
JOIN jobs j ON e.job_id = j.job_id;

--Ex9
SELECT jh.*
FROM job_history jh
JOIN employees e ON jh.employee_id = e.employee_id
WHERE e.salary > 10000;
