import Models.Employee as emp

class EmployeeServices:

    def __init__(self):
        self.employees : list[emp.Employee] = []

    def getNewId(self) -> int :
        return len(self.employees) + 1001

    def add_employee(self, employee : emp.Employee ) -> None:
        employee.id = self.getNewId()
        self.employees.append(employee)

    def get_employee_by_id(self, emp_id: int) -> emp.Employee | None:
        for employee in self.employees:
            if employee.id == emp_id:
                return employee
        return None
    
    def delete_employee_id( self, emp_id : int ) -> bool:
        for e in self.employees:
            if e.id == emp_id:
                self.employees.remove(e)
                return True
        return False