import json
from utils import is_valid_id , is_valid_name , is_valid_status , is_duty_exist_in_list , not_shabat_kodesh, is_duty_available, soldier_has_duty,duty




def add_duty(duty_name) -> None: #extend the list of duty
    duty.append(duty_name)


def update_soldier_duty(soldier_id , duty_name , day ) -> None :

    if not is_valid_id(soldier_id):
        raise KeyError(f"This soldier id dosen't exist")

    if not is_duty_exist_in_list(duty_name):
        raise ValueError(f"This duty dosen't exist : {duty_name}, please add them before ")
    
    if not not_shabat_kodesh(day):
        raise ValueError("This day is not valid , ki eshmeraaa shabbbattt , tutu")
    
    if not is_duty_available(duty_name):
        raise ValueError(f"This duty : {duty_name} already take")
    
    if soldier_has_duty(soldier_id, day) :
        raise ValueError(f"This soldier has already duty this day, please come down ")
    

    with open("data.json", "r") as f :
        data = json.load(f)

    for soldier in data: 
        if soldier["soldier_id"]== soldier_id :
            new_duty = {
            "name": duty_name,
            "day" : day,
           "status" : "pending"}
            soldier["duties"] = soldier.get("duties") or [] + [new_duty]

    
    with open("data.json" ,"w") as f :
        json.dump(data , f , indent= 4)


update_soldier_duty(209118843,"toran","tuesday")


    

    
   

    