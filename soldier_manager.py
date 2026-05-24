from utils import is_valid_id , is_valid_name , find_soldier_by_id
import json




def add_soldier(soldier_id : int, name: str) -> None:

    if find_soldier_by_id(soldier_id):
        raise ValueError("This id already exist")

    with open("data.json", "r") as f: 
        data = json.load(f)

    single_soldier={
        "soldier_id" : soldier_id,
        "name" : name 

    }

    data.append(single_soldier)

    with open("data.json","w" ) as f :
        json.dump(data, f ,indent =4)


   






def remove_soldier(soldier_id) -> None :
    if not find_soldier_by_id(soldier_id):
        raise TypeError("This id not in the list")
    
    with open("data.json","r") as f : 
        data = json.load(f)

    for hayal in range(len(data)):
        if data[hayal][soldier_id] == soldier_id:
            data.pop(hayal)
            print(f"Soldier: {soldier_id} remove successfully")
            break
    with open("data.json" , "w") as f : 
        json.dump(data, f, indent= 4 )
        print("JSON file has been successfully updated in teh disk")

    

    

def show_soldier_info(soldier_id) -> dict:
    if not find_soldier_by_id(soldier_id):
        raise KeyError("This id not in the list")
    
    with open("data.json","r") as f : 
        data = json.load(f)

    for hayal in range(len(data)):
        if data[hayal][soldier_id] == soldier_id:
            return data[hayal]
    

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



    