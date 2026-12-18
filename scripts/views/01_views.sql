CREATE OR REPLACE VIEW employee_department_view AS
SELECT e.id, e.employee_name, e.salary, d.department_name
FROM employees e
LEFT JOIN departments d ON e.department_id = d.id;

CREATE MATERIALIZED VIEW IF NOT EXISTS department_salary_summary AS
SELECT department_id, COUNT(*) AS employee_count, AVG(salary) AS average_salary
FROM employees GROUP BY department_id;

-- Refresh after underlying data changes:
-- REFRESH MATERIALIZED VIEW department_salary_summary;
