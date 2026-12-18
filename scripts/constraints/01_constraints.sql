-- Examples: execute in pgAdmin Query Tool or through a Python cursor.
ALTER TABLE employees ADD CONSTRAINT employees_salary_nonnegative CHECK (salary >= 0);
-- Other constraints are demonstrated in the CREATE TABLE script:
-- PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL, CHECK, DEFAULT.
