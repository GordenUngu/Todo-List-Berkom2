import os
import time
import datetime

# MODULE Utility
def main_menu():
    print("[1] Add Task")
    print("[2] Edit Task")
    print("[3] View Tasks")
    print("[4] Delete Task")
    print("[0] Exit Program")

def clear_terminal():
    time.sleep(0.25)
    os.system('cls' if os.name == 'nt' else 'clear')

def pause():
    pass

def print_line():
    pass
# -----

# MODULE Add Task
def add_task():
    pass
# -----

# MODULE Delete Task
def delete_task():
    pass
# -----

# MODULE View Tasks
def view_tasks():
    pass
# -----

# MODULE Edit Task
def edit_status():
    pass

def edit_weight():
    pass

def edit_deadline():
    pass

def edit_name():
    pass

def edit_task():
    pass
# ------ 

# MAIN PROGRAM
def main_loop():
    loop = True

    while(loop):
        clear_terminal()
        main_menu()

        user_choice = int(input("Masukkan opsi pilihan fitur: "))

        if user_choice == 1:
            pass
        elif user_choice == 2:
            pass
        elif user_choice == 3:
            pass
        elif user_choice == 4:
            pass
        elif user_choice == 0:
            loop = False




if __name__ == "__main__":
    main_loop()