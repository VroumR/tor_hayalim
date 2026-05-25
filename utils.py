import json


AVAILABLE_DUTIES= ["callof","toran","toran_koma","hatan_bereshit","taroutzhameshkomot"]

def find_soldier_by_id(soldier_id) -> bool:
    with open("data.json", "r") as f:
        data = json.load(f)
    
    for soldier in data:
        if soldier["soldier_id"] == soldier_id : 
            return True 
        
    return False
    
    
def is_duty_exist_in_list(duty_name):
    return duty_name.strip().lower() in AVAILABLE_DUTIES

def not_shabat_kodesh(day) -> bool:
    valid_day = ("sunday","monday", "tuesday","wednesday","thursday")
    return day.lower() in valid_day

def soldier_has_duty_by_day(soldier_id , day ) -> bool :
    with open("data.json" , "r") as f: 
        data = json.load(f)

    for soldier in data :
        if soldier["soldier_id"] == soldier_id :
            for duty in soldier.get("duties") or [] :                
                if duty.get("day") == day:
                    return True 
    return False

def is_valid_name(name) -> bool : 
    flag = True
    for l in name:
        if  l  not in "qwertyuiopasdfghjklzxcvbnm ":
            flag = False 
            break 
    return flag


def is_duty_available(duty_name) -> bool:
    with open("data.json" , "r") as f: 
        data = json.load(f)

    for soldier in data  :
        for duty in soldier.get("duties") or []:
            if duty.get("name") == duty_name:
                return False 
    return True 



def soldier_has_this_duty( soldier_id , duty_name ) -> bool:
    with open("data.json", "r") as f :
        data = json.load(f)


    for soldier in data : 
        if soldier["soldier_id"] == soldier_id:
            for duty in soldier.get("duties") or []:
                if duty["name"] == duty_name :
                    return True

            return False 

    
        
   

def is_valid_status(status) -> bool :
    valid_status =["pending", "completed", "missed"]
    return status.strip().lower() in valid_status

def is_valid_id(soldier_id) -> bool : #bodek id by len 
    return len(str(soldier_id)) == 9 
 

