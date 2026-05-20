def find_soldier_by_id(id) -> bool:
    pass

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
 
