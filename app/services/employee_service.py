from app.repositories import employee_repository


def create_employee(data):
    return employee_repository.create_employee(data)


def list_employees():
    return employee_repository.list_employees()


def get_employee(employee_id):
    return employee_repository.get_employee(employee_id)


def update_employee(employee_id, data):
    return employee_repository.update_employee(
        employee_id, data.model_dump(exclude_unset=True)
    )


def delete_employee(employee_id):
    return employee_repository.delete_employee(employee_id)


def search_employees(name=None, min_age=None, max_age=None, min_salary=None):
    return employee_repository.search_employees(name, min_age, max_age, min_salary)


def employee_statistics():
    return employee_repository.employee_statistics()
