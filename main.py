import json
import time
from soldier_manager import add_soldier, get_soldier_info, remove_soldier, show_soldier_info
from duty_manager import add_duty,update_soldier_duty,remove_duty,change_status
from utils import is_valid_id, not_shabat_kodesh,AVAILABLE_DUTIES ,is_valid_status




def show_menu() -> None: 
    
    print("""
    ========================================
            TOR HAYALIM - DUTY MANAGER
    ========================================

    1. Add soldier
    2. Remove soldier
    3. Show soldier info

    ----------------------------------------

    4. Add duty to soldier
    5. Remove duty from soldier
    6. Change duty status

    ----------------------------------------

    7. Show all soldiers
    8. Show all available duties
    9. Add new duty type

    ----------------------------------------

    0. Exit

    ========================================
    """) 

def get_user_choice() -> int:
    try:
        choice = int(input("Please choose a choice : "))
    except ValueError : 
        print("Please input a number")
        return -1
    return choice


def get_id_soldier() -> str :
    correct_info = False
    while not correct_info :
        try:
            soldier_id = int(input("Enter a soldier id : "))

            if not is_valid_id(soldier_id) : 
                raise ValueError("Please enter a valid id") 
            
            correct_info = True

            return soldier_id
        
        except (ValueError, TypeError) :
            print("Invalid input please try again")

def get_day() -> str:

    day = input("enter a day").lower()
    return day

def get_duty() -> str :
    print(f"Available duties: {AVAILABLE_DUTIES}")
    duty_name = input("Please enter a duty: ").strip().lower()
    return duty_name
    

def show_all_info() -> None : 
    with open("data.json", "r") as f : 
        data = json.load(f)
        for soldier in data :
            print(soldier)

def main() -> None:
    
    while True :
        show_menu()
        choice = get_user_choice()
        if choice == 0: 
            break 
        elif choice ==1: 
            add_soldier(*get_soldier_info())
        elif choice ==2 :
            info = get_id_soldier()
            remove_soldier(info)

        elif choice ==3: 
            info = get_id_soldier()
            print(show_soldier_info(info))

        elif choice ==4:
            update_soldier_duty(get_id_soldier(),get_duty(),get_day()) 

        elif choice ==5:
            remove_duty(get_id_soldier(),get_duty())

        elif choice ==6:
            status = input("Please choose a status : 'pending', 'completed', 'missed': ").strip().lower()
            if is_valid_status(status):
                change_status(get_id_soldier(),get_duty(),status)

        elif choice ==7:
            show_all_info()

        elif choice ==8:
            print(AVAILABLE_DUTIES)

        elif choice==9:
            add_duty(input("Enter a name of duty : ")).strip().lower()

        time.sleep(2)



if __name__ == "__main__":
    main()


            






    




