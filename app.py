import utils.constants as constants
import utils.app_exception as app_exception 
import utils.input_reader as input_reader
import Services.input_service as input_service
import Services.employee_service as employee_service
import utils.app_factory as Factory


class EmployeeApp:
    
    __emp_service = Factory.Factory.get_instance(employee_service.EmployeeServices)
    __input_service = input_service.InputService()

    def __init__(self):
        print(constants.application_messages["Main_Menu_Welcome_Message"])

    def show_menu(self) -> None:
        for i, menu_item in enumerate(constants.main_menu_options, start=1):
            print(f"{i}. {menu_item}")

    def run(self) -> None:
        while True:
            self.show_menu()

            try:
                choice = input_reader.InputReader.get_numeric_input(constants.application_messages["Input_Message"])
            except app_exception.ApplicationException as e:
                print(e)
                continue

            self.handle_choice(choice)

    def handle_choice(self, choice: int) -> None:
        match choice:
            case 1:
                self.add_employee()
            case 2:
                self.view_employee()
            case 3:
                self.delete_employee()
            case 4:
                print("Exiting the system. Goodbye!")
                exit()
            case _:
                print(constants.input_validation_messages["Invalid_Input"])


    def add_employee(self):
        new_employee = self.__input_service.gather_employee_details()
        self.__emp_service.add_employee(new_employee)
        print("\nEmployee added successfully.\n")

    def view_employee(self):
        emp_Id = input_reader.InputReader.get_numeric_input("Enter Employee Id: \t");
        employee = self.__emp_service.get_employee_by_id(emp_Id)
        
        if( employee == None ):
            print(f"\nNo Employee Found with {emp_Id}")
        else:
            for key, value in employee.__dict__.items():
                print(f"{key}: {value}")

        print("\n")

    def delete_employee(self):
        emp_Id = input_reader.InputReader.get_numeric_input("Enter Employee Id: \t");
        isCompleted = self.__emp_service.delete_employee_id(emp_Id)
        if( isCompleted ):
            print("\nEmployee Deleted")
        else:
            print(f"\nNo Employee Found with {emp_Id}")

if __name__ == "__main__":
    app = EmployeeApp()
    app.run()
