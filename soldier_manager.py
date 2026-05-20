from utils import is_valid_id , is_valid_name




def add_soldier() -> None:
    pass
    





def remove_soldier() -> None :
    pass

def show_soldier_info() -> dict:
    pass

def update_soldier_duty() -> None :
    pass

def get_soldier_info() -> tuple:
    correct_info = False
    while not correct_info :
        try:
            soldier_id = int(input("Enter a soldier id : "))

            if not is_valid_id(soldier_id) : 
                raise ValueError("Please enter a valid id")
            
            name = input("Enter her name :").lower()

            if not is_valid_name(name) :
                raise ValueError("Please enter a valid name : ")
            
            correct_info = True

            return soldier_id , name.title()
        
        except (ValueError, TypeError) :
            print("Invalid input please try again")


print(get_soldier_info())
    