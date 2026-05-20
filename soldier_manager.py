from utils import is_valid_id , is_valid_name
import json




def add_soldier(soldier_id : int, name: str) -> None:

    with open("data.json", "r") as f: 
        data = json.load(f)

    single_soldier={
        "soldier_id" : soldier_id,
        "name" : name 

    }

    data.append(single_soldier)

    with open("data.json","w" ) as f :
        json.dump(data, f ,indent =4)


   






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



    