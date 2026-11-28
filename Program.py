import os
import time
import datetime
import json

# CONSTANTS
TASK_FILE = "data.txt"
# -----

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
    input("[ENTER] untuk lanjut.")

def print_line(n):
    print("-"*n)
# -----

# MODULE Add Task
def add_task(nama: str, deadline: str, lama_kerja: str, status: str = "active") -> None:
    task = {
        "nama": nama,
        "deadline": deadline,
        "lama_kerja": lama_kerja,
        "status": status,
    }

    with open(TASK_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(task, ensure_ascii=False) + "\n")

def input_add_task() -> None:
    clear_terminal()

    nama = input("Masukkan nama tugas: ")
    deadline = input("Masukkan deadline tugas [YYYY-MM-DD]: ")
    lama_kerja = input("Masukkan lama kerja tugas [Hari]: ")

    add_task(nama, deadline, lama_kerja)
# -----

# MODULE Delete Task
def delete_task():
    pass
# -----

# MODULE View Tasks
def load_tasks() -> list[dict]:
    tasks = []
    with open(TASK_FILE,"r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()
            if clean_line:
                tasks.append(json.loads(clean_line))
    return tasks

def view_tasks() -> None:
    all_tasks = load_tasks()

    for idx, task in enumerate(all_tasks, start=1):
        print(f"{idx}. {task['nama']} | {task['deadline']} | {task['lama_kerja']} | {task['status']}")

    pause()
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
            input_add_task()
        elif user_choice == 2:
            pass
        elif user_choice == 3:
            view_tasks()
        elif user_choice == 4:
            pass
        elif user_choice == 0:
            loop = False

if __name__ == "__main__":
    main_loop()