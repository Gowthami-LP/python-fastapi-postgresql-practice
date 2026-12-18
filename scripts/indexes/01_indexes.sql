CREATE INDEX IF NOT EXISTS idx_employees_name ON employees(employee_name);
CREATE INDEX IF NOT EXISTS idx_employees_salary ON employees(salary);
-- Inspect a query plan:
EXPLAIN ANALYZE SELECT * FROM employees WHERE employee_name = 'Gowthami';
-- Remove an index:
-- DROP INDEX IF EXISTS idx_employees_name;
