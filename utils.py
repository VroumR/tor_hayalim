import json


def find_soldier_by_id(soldier_id) -> bool:
    with open("data.json", "r") as f:
        data = json.load(f)
    
    for soldier in data:
        if soldier["soldier_id"] == soldier_id : 
            return True 
        
    return False
    
    

find_soldier_by_id(33)

def not_shabat_kodesh(day) -> bool:
    pass

def soldier_has_duty(id) -> bool :
    pass

def is_valid_name(name) -> bool : 
    flag = True
    for l in name:
        if  l  not in "qwertyuiopasdfghjklzxcvbnm ":
            flag = False 
            break 
    return flag


        
   

def is_valid_status(status) -> bool :
    pass 

def is_valid_id(soldier_id) -> bool : #bodek id by len 
    return len(str(soldier_id)) == 9 
 
