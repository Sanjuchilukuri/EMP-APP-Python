import utils.app_exception as app_exception
import utils.constants as constants


class InputReader:

    @staticmethod
    def get_numeric_input(message:str = "") -> int:
        try:
            while True:
                user_input  = int(input(message))
                if( user_input > 0):
                    return user_input
                else:
                    print(constants.input_validation_messages["Invalid_Input"])
        except:
            raise app_exception.ApplicationException(constants.input_validation_messages["Invalid_Input"])
        
    @staticmethod
    def get_string_input( message : str = "" ) -> str :
        try:
            while True:
                user_input = input(message)
                if( user_input.strip() != "" ):
                    return user_input
                else:
                    print(constants.input_validation_messages["Invalid_Input"])
        except:
            raise app_exception.ApplicationException(constants.input_validation_messages["Invalid_Input"])