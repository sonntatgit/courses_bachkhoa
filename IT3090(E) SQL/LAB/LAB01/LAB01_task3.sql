--Ex1
UPDATE employees
SET email = 'not available';

--Ex2
UPDATE employees
SET 
email = 'not available',
commission_pct = 0.1;

--Ex3
UPDATE employees
SET 
email = 'not available',
commission_pct = 0.1
WHERE department_id = 110;

--Ex4
UPDATE employees
SET email = 'not available'
WHERE department_id = 80
AND commission < 0.2;

--Ex5
UPDATE employees e
SET email = 'not available'
FROM departments d
WHERE e.department_id = d.department_id
AND d.department_name = 'Accounting';

--Ex6
UPDATE employees
SET salary = 8000
WHERE employee_id = 105
AND salary < 5000;

--Ex7
UPDATE employees
SET job_id = 'SH_CLERK'
WHERE employee_id = 118
AND department_id = 30
AND job_id NOT LIKE 'SH%';

--Ex8
UPDATE employees
SET salary = salary * 1.25
WHERE department_id = 40;
UPDATE employees
SET salary = salary * 1.15
WHERE department_id = 90;
UPDATE employees
SET salary = salary * 1.1
WHERE department_id = 110;

UPDATE employees
SET salary = salary *
    CASE 
        WHEN department_id = 40 THEN 1.25
        WHEN department_id = 90 THEN 1.15
        WHEN department_id = 110 THEN 1.10
        ELSE 1
    END;

--Ex9
UPDATE jobs
SET 
min_salary = min_salary + 2000,
max_salary = max_salary + 2000
WHERE 
job_id = 'PU_CLERK';

UPDATE employees
SET 
salary = salary * 1.2,
commission = commission * 1.1
WHERE 
job_id = 'PU_CLERK';