CREATE OR REPLACE FUNCTION get_employee_count()
RETURNS INTEGER
LANGUAGE SQL
AS $$ SELECT COUNT(*)::INTEGER FROM employees; $$;

CREATE OR REPLACE PROCEDURE give_salary_increment(p_employee_id INTEGER, p_amount NUMERIC)
LANGUAGE SQL
AS $$ UPDATE employees SET salary = salary + p_amount WHERE id = p_employee_id; $$;

-- Run: SELECT get_employee_count();
-- Run: CALL give_salary_increment(1, 1000);
