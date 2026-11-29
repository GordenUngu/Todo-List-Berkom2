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

def menu_edit_task():
    print("[1] Edit Nama")
    print("[2] Edit Deadline")
    print("[3] Edit Lama Kerja")
    print("[4] Edit Status")
    print("[5] Back")
    print("[0] Exit Edit Menu")


def menu_edit_status():
    print("[1] ACTIVE")
    print("[2] DONE")
    print("[3] DEACTIVE")

def clear_terminal():
    time.sleep(0.25)
    os.system('cls' if os.name == 'nt' else 'clear')

def pause():
    input("[ENTER] untuk lanjut.")

def print_line(n):
    print("-"*n)
# -----

# MODULE Date
def get_today_str() -> str:
    return datetime.date.today().isoformat()
# -----

# MODULE File Handler
def load_tasks() -> list[dict]:
    tasks = []
    with open(TASK_FILE,"r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()
            if clean_line:
                tasks.append(json.loads(clean_line))
    return tasks

def save_tasks(tasks: list[dict]) -> list[dict]:
    with open(TASK_FILE, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(json.dumps(task, ensure_ascii=False) + "\n")
# -----

# MODULE Add Task
def add_task(nama: str, deadline: str, lama_kerja: str, status: str = "ACTIVE") -> None:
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
def delete_task(task_idx: int, tasks: list[dict]):

    tasks.pop(task_idx)
    with open(TASK_FILE, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(json.dumps(task, ensure_ascii=False) + "\n")

def input_delete():
    view_tasks()

    task_idx = int(input("Masukkan index tugas yang akan dihapus: "))
    tasks = load_tasks()

    nama = tasks[task_idx-1]["nama"]
    
    delete_task(task_idx-1, tasks)

    print(f"Tugas {nama} berhasil DIHAPUS!")
# -----

# MODULE View Tasks
def view_tasks() -> None:
    clear_terminal()

    all_tasks = load_tasks()
    if not all_tasks:
        print("Belum ada tugas tersimpan.")
        return

    for idx, task in enumerate(all_tasks, start=1):
        print(f"{idx}. {task['nama']} | {task['deadline']} | {task['lama_kerja']} | {task['status']}")
# -----

# MODULE Edit Task
def edit_status(task_idx: int, tasks: list[dict]) -> None:
    menu_edit_status()

    user_choice = int(input("Masukkan pilihan status baru: "))

    new_status = ""

    if user_choice == 1:
        new_status = "ACTIVE"
    elif user_choice == 2:
        new_status = "DONE"
    elif user_choice == 3:
        new_status = "DEACTIVE"

    tasks[task_idx]["status"] = new_status
    save_tasks(tasks)

def edit_lama_kerja(task_idx: int, tasks: list[dict]) -> None:
    new_lama_kerja = input("Masukkan lama kerja tugas baru: ")

    tasks[task_idx]["lama_kerja"] = new_lama_kerja
    save_tasks(tasks)

def edit_deadline(task_idx: int, tasks: list[dict]) -> None:
    new_deadline = input("Masukkan deadline tugas baru: ")

    tasks[task_idx]["deadline"] = new_deadline
    save_tasks(tasks)

def edit_name(task_idx: int, tasks: list[dict]) -> None:
    new_name = input("Masukkan nama tugas baru: ")

    tasks[task_idx]["nama"] = new_name
    save_tasks(tasks)

def input_edit_task():
    loop = True
    task_idx = 0

    while(loop):
        view_tasks()

        if task_idx == 0:
            task_idx = int(input("Masukkan index tugas [0 untuk EXIT]: "))
            if task_idx == 0:
                loop = False
                continue

        view_tasks()
        print(f"Index Tugas Target: [{task_idx}]")
        menu_edit_task()
        user_choice = int(input("Masukkan pilihan fitur: "))

        tasks = load_tasks()

        if user_choice == 1:
            edit_name(task_idx - 1, tasks)
            print("Edit nama SUKSES!")
            pause()
        elif user_choice == 2:
            edit_deadline(task_idx - 1, tasks)
            print("Edit deadline SUKSES!")
            pause()
        elif user_choice == 3:
            edit_lama_kerja(task_idx - 1, tasks)
            print("Edit lama kerja SUKSES!")
            pause()
        elif user_choice == 4:
            edit_status(task_idx - 1, tasks)
            print("Edit status tugas SUKSES!")
            pause()
        elif user_choice == 5:
            task_idx = 0
        elif user_choice == 0:
            loop = False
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
            input_edit_task()
        elif user_choice == 3:
            view_tasks()
            pause()
        elif user_choice == 4:
            input_delete()
            pause()
        elif user_choice == 0:
            loop = False

if __name__ == "__main__":
    main_loop()