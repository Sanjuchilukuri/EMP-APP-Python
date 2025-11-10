import Models.Employee as emp
import utils.input_reader as input_reader

class InputService:

    @staticmethod
    def gather_employee_details() -> emp.Employee:
        new_employee = emp.Employee("","","","")

        new_employee.first_name =  input_reader.InputReader.get_string_input("Enter Employee First Name : \t")
        new_employee.last_name = input_reader.InputReader.get_string_input("Enter Employee Last Name : \t")
        new_employee.role = input_reader.InputReader.get_string_input("Enter Employee Role : \t")
        new_employee.department = input_reader.InputReader.get_string_input("Enter Employee Department : \t")

        return new_employee
