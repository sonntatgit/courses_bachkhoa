--Ex1
SELECT REPLACE(phone_number, '124', '999') AS phone_number
FROM employees;

--Ex2
SELECT CONCAT(email, '@example.com') as email_examples
FROM employees;

--Ex3
SELECT  employee_id,
        CONCAT(first_name,' ', last_name) as full_name,
        EXTRACT(MONTH FROM hire_date) as hire_month
FROM employees;

--Ex4
SELECT  employee_id,
        LEFT(email, LENGTH(email) - 3) as email_trimmed
FROM employees;

--Ex5
SELECT *
FROM employees
WHERE first_name = UPPER(first_name);

--Ex6
SELECT RIGHT(phone_number, 4) AS last_4_chars
FROM employees;

--Ex7
SELECT SPLIT_PART(street_address, ' ', -1) as last_word
FROM locations;

--Ex8
SELECT *
FROM locations
WHERE LENGTH(street_address) = (
    SELECT MIN(LENGTH(street_address))
    FROM locations
);

--Ex9
SELECT SPLIT_PART(job_title, ' ', 1) AS first_word
FROM jobs
WHERE job_title LIKE '% %';

--Ex10
SELECT LENGTH(first_name) AS first_name_length
FROM employees
WHERE STRPOS(SUBSTRING(last_name FROM 3), 'c') > 0;

--Ex11
SELECT  first_name,
        LENGTH(first_name) AS name_length
FROM    employees
WHERE   first_name LIKE 'A%'
OR      first_name LIKE 'J%'
OR      first_name LIKE 'M%'
ORDER BY first_name;

--Ex12
SELECT  first_name,
        LPAD(salary::TEXT, 10, '$') AS "SALARY"
FROM employees;

--Ex13
SELECT  SUBSTRING(first_name, 1, 8) as trimmed_name
        REPEAT('$', FLOOR(salary / 1000)::INT) as salary_signs
FROM employees
ORDER BY salary DESC;
