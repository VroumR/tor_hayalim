import json
from utils import is_valid_id , is_valid_name , is_valid_status , is_duty_exist_in_list , not_shabat_kodesh, is_duty_available, soldier_has_duty_by_day, find_soldier_by_id, soldier_has_this_duty,AVAILABLE_DUTIES




def add_duty(duty_name) -> None: #extend the list of duty
    AVAILABLE_DUTIES.append(duty_name)


def update_soldier_duty(soldier_id , duty_name , day ) -> None :

    if not find_soldier_by_id(soldier_id):
        raise KeyError(f"This soldier id dosen't exist")

    if not is_duty_exist_in_list(duty_name):
        raise ValueError(f"This duty dosen't exist : {duty_name}, please add them before ")
    
    if not not_shabat_kodesh(day):
        raise ValueError("This day is not valid , ki eshmeraaa shabbbattt , tutu")
    
    if not is_duty_available(duty_name):
        raise ValueError(f"This duty : {duty_name} already take")
    
    if soldier_has_duty_by_day(soldier_id, day) :
        raise ValueError(f"This soldier has already duty this day, please come down ")
    

    with open("data.json", "r") as f :
        data = json.load(f)

    for soldier in data: 
        if soldier["soldier_id"]== soldier_id :
            new_duty = {
            "name": duty_name,
            "day" : day,
           "status" : "pending"}
            soldier["duties"] = (soldier.get("duties") or []) + [new_duty]

    
    with open("data.json" ,"w") as f :
        json.dump(data , f , indent= 4)
        print("Add the duty successfully")




def change_status(soldier_id, duty_name, new_status) -> None:
    if not find_soldier_by_id(soldier_id):
        raise KeyError("This soldier id doesn't exist")

    if not is_duty_exist_in_list(duty_name):
        raise ValueError(f"This duty doesn't exist: {duty_name}, please add it before")

    if not is_valid_status(new_status):
        raise ValueError("This status is not valid")

    with open("data.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    for soldier in data:
        if soldier["soldier_id"] == soldier_id:

            for duty in soldier["duties"]:
                if duty["name"] == duty_name:
                    duty["status"] = new_status

                    with open("data.json", "w", encoding="utf-8") as f:
                        json.dump(data, f, indent=4)

                    print("Status changed successfully")
                    return

            print("This duty was not found for this soldier")
            return




def remove_duty(soldier_id , duty_name) -> None :
    if not find_soldier_by_id(soldier_id):
        raise KeyError(f"This soldier id dosen't exist")

    if not is_duty_exist_in_list(duty_name):
        raise ValueError(f"This duty dosen't exist : {duty_name}, please add them before ")
    
    if not soldier_has_this_duty(soldier_id,duty_name):
        raise KeyError("This soldier dont't have this duty")
    
    with open("data.json", "r") as f :
        data = json.load(f)

    for soldier in data :
        if soldier["soldier_id"] == soldier_id :
            for duty in soldier["duties"] : 
                if duty["name"] == duty_name :
                    soldier["duties"].remove(duty)
                    print("Remove Duty successffully")
                    break 
                    
            

    
    with open("data.json", "w") as f : 
        json.dump(data , f , indent=4)
                



    
    







    

    
   

    