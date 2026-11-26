--Ex1
CREATE TABLE countries (
    country_id VARCHAR(10) PRIMARY KEY,
    country_name VARCHAR(50),
    region_id DECIMAL(10, 0)
);

--Ex2
CREATE TABLE jobs (
    job_id VARCHAR(10) PRIMARY KEY,
    job_title VARCHAR(30) NOT NULL,
    min_salary INT,
    max_salary INT,
    CHECK (max_salary <= 25000)
);

--Ex3
CREATE TABLE countries (
    country_id INT PRIMARY KEY,
    country_name VARCHAR(50) NOT NULL,
    region_id INT,
    CHECK (country_name IN ("China", "Italy", "India"))
);

--Ex4
CREATE TABLE countries (
    country_id INT PRIMARY KEY,
    country_name VARCHAR(50) NOT NULL,
    region_id INT
);

--Ex5
CREATE TABLE jobs (
    job_id VARCHAR(10) PRIMARY KEY,
    job_title VARCHAR(30) DEFAULT '',
    min_salary INT DEFAULT 8000,
    max_salary INT DEFAULT NULL
);

--Ex6
CREATE TABLE countries (
    country_id INT PRIMARY KEY,
    country_name VARCHAR(50) NOT NULL,
    region_id INT
);

--Ex7
CREATE TABLE countries (
    country_id SERIAL PRIMARY KEY,
    country_name VARCHAR(50) NOT NULL,
    region_id INT
);

--Ex8
CREATE TABLE job_history (
    employee_id VARCHAR(10) PRIMARY KEY,
    job_id VARCHAR(10),
    department_id INT,
    start_date DATE,
    end_date DATE,
    FOREIGN KEY (job_id) REFERENCES jobs(job_id)
);

--Ex9
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    first_name VARCHAR(20),
    last_name VARCHAR(20),
    email VARCHAR(50),
    phone_number VARCHAR(20),
    hire_date DATE,
    job_id INT,
    salary INT,
    commission VARCHAR(30),
    manager_id DECIMAL(6, 0),
    department_id DECIMAL(4, 0),

    FOREIGN KEY (department_id, manager_id) 
    REFERENCES departments(department_id, manager_id)
);

--Ex10
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    first_name VARCHAR(20),
    last_name VARCHAR(20),
    email VARCHAR(50),
    phone_number VARCHAR(20),
    hire_date DATE,
    job_id VARCHAR(10),
    salary INT,
    commission VARCHAR(30),
    manager_id DECIMAL(6, 0),
    department_id DECIMAL(4, 0),

    FOREIGN KEY (department_id) REFERENCES departments(department_id),
    FOREIGN KEY (job_id) REFERENCES jobs(job_id)
);

--Ex11
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    first_name VARCHAR(20),
    last_name VARCHAR(20),
    job_id INT,
    salary INT,

    FOREIGN KEY (job_id) REFERENCES jobs(job_id)
    ON UPDATE CASCADE
    ON DELETE RESTRICT
);

--Ex12
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    first_name VARCHAR(20),
    last_name VARCHAR(20),
    job_id INT,
    salary INT,

    FOREIGN KEY (job_id) REFERENCES jobs(job_id)
    ON UPDATE RESTRICT
    ON DELETE CASCADE
);

--Ex13
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    first_name VARCHAR(20),
    last_name VARCHAR(20),
    job_id INT,
    salary INT,

    FOREIGN KEY (job_id) REFERENCES jobs(job_id)
    ON UPDATE SET NULL
    ON DELETE SET NULL 
);

/*
In ex 11, 12, 13, the job_id type in the table is INT(11),
but since I'm using PostgreSQL, this would create a syntax error,
so should I use INT as in this file, 
or keep it explicit as INT(11) according to the requirements?
*/

--Test
CREATE TABLE departments (
    department_id DECIMAL(4, 0),
    department_name VARCHAR(30) NOT NULL,
    manager_id DECIMAL(6, 0),
    location_id DECIMAL(4, 0),
    PRIMARY KEY (department_id, manager_id)
);

CREATE TABLE departments (
    department_id DECIMAL(4, 0) PRIMARY KEY,
    department_name VARCHAR(30) NOT NULL,
    manager_id DECIMAL(6, 0),
    location_id DECIMAL(4, 0)
);

SELECT table_name 
FROM information_schema.tables
WHERE table_schema = 'public';

SELECT *
FROM countries

DROP TABLE job_history;
DROP SCHEMA public CASCADE;
CREATE SCHEMA public;