-- 1. Stored procedure to print “Hello World”
CREATE PROCEDURE PrintHelloWorld
AS
BEGIN
    PRINT 'Hello World';
END;
GO

EXEC PrintHelloWorld;

-- 2. Return all employees first and last names
-- whose yearly salary is above 5000
CREATE PROCEDURE GetEmployeesYearlySalaryAbove5000
AS
BEGIN
    SELECT first_name, last_name
    FROM employees
    WHERE salary * 12 > 5000;
END;
GO

EXEC GetEmployeesYearlySalaryAbove5000;

-- 3. Accept a number and return employees
-- whose salary is above or equal to that number
CREATE PROCEDURE GetEmployeesSalaryAbove
    @Salary DECIMAL(10, 2)
AS
BEGIN
    SELECT first_name, last_name, salary
    FROM employees
    WHERE salary >= @Salary;
END;
GO

EXEC GetEmployeesSalaryAbove @Salary = 5000;