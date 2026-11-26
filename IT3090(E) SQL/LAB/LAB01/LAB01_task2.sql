--Ex1
INSERT INTO countries (country_id, country_name, region_id) 
VALUES 
('01', 'India', '1001'),
('02', 'UK', '1003'),
('03', 'USA', '1007');

--Ex2
INSERT INTO countries (country_id, country_name) 
VALUES 
('04', 'Vietnam');

--Ex3
CREATE TABLE country_new AS
SELECT * FROM countries;

--Ex4
INSERT INTO countries (country_id, country_name)
VALUES ('05', 'Italy');

--Ex5
INSERT INTO countries (country_id, country_name, region_id) 
VALUES 
('06', 'Uruguay', '1002'),
('07', 'Ireland', '1003'),
('08', 'Canada', '1007');

--Ex6
INSERT INTO countries
SELECT * FROM country_new;

--Ex7
INSERT INTO jobs(job_id, job_title, min_salary, max_salary)
VALUES ('E0001', 'Electrical Engineer', 2500, 9000)

--Ex10 (Since there are no ex 8 and ex 9)
CREATE TABLE countries_clone (
    country_id SERIAL PRIMARY KEY,
    country_name VARCHAR(50) DEFAULT 'N/A',
    region_id VARCHAR(10)
);

INSERT INTO countries_clone (country_name, region_id)
VALUES 
('Vietnam', '0001'),
('Singapore', '0010');

--Ex11
INSERT INTO countries_clone (region_id)
VALUES ('0003')

--Ex12
INSERT INTO job_history (employee_id, job_id, department_id, start_date, end_date)
VALUES ('C0001', 'E0001', 10, '1999-01-10', '2005-06-19')

--Ex13
INSERT INTO employees (employee_id, first_name, last_name, email, phone_number, hire_date, job_id, salary, commission, manager_id, department_id)
VALUES (1001, 'Son', 'Nguyen', 'son@gmail.com', '09800xxx', '2026-04-30', 10, 9000, 'Manager', 1, 1)

--Ex14
INSERT INTO employees (employee_id, first_name, last_name, email, phone_number, hire_date, job_id, salary, commission, manager_id, department_id)
VALUES (1001, 'Son', 'Nguyen', 'son@gmail.com', '09800xxx', '2026-04-30', 'E0001', 9000, 'Manager', 1, 1)

--Test
SELECT * FROM employees
SELECT * FROM job_history
INSERT INTO country_new (country_id, country_name)
VALUES ('05', 'OMG')

DROP TABLE countries_clone

INSERT INTO departments(department_id, department_name, manager_id, location_id)
VALUES (0001, 'Head', 0001, 0001)