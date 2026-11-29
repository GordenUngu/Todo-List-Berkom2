import os
import time
import datetime
import json
from colorama import init, Fore, Style

# CONSTANTS
TASK_FILE = "data.txt"

C_BORDER = Fore.BLUE + Style.BRIGHT
C_HEADER = Fore.MAGENTA + Style.BRIGHT
C_JUDUL = Fore.CYAN + Style.BRIGHT
C_PROMPT = Fore.YELLOW + Style.BRIGHT
C_SUKSES = Fore.GREEN + Style.BRIGHT
C_ERROR = Fore.RED + Style.BRIGHT
C_WARN = Fore.YELLOW + Style.BRIGHT
C_TEKS = Fore.WHITE

BANNER = [
    "████████╗ ██████╗ ██████╗  ██████╗     ██╗     ██╗███████╗████████╗",
    "╚══██╔══╝██╔═══██╗██╔══██╗██╔═══██╗    ██║     ██║██╔════╝╚══██╔══╝",
    "   ██║   ██║   ██║██║  ██║██║   ██║    ██║     ██║███████╗   ██║   ",
    "   ██║   ██║   ██║██║  ██║██║   ██║    ██║     ██║╚════██║   ██║   ",
    "   ██║   ╚██████╔╝██████╔╝╚██████╔╝    ███████╗██║███████║   ██║   ",
    "   ╚═╝    ╚═════╝ ╚═════╝  ╚═════╝     ╚══════╝╚═╝╚══════╝   ╚═╝   ",
]
WARNA_BANNER = [Fore.CYAN, Fore.CYAN, Fore.BLUE, Fore.BLUE, Fore.MAGENTA, Fore.MAGENTA]
# -----

# MODULE Utility
def clear_terminal():
    time.sleep(0.25)
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    for i in range(len(BANNER)):
        print(WARNA_BANNER[i] + Style.BRIGHT + BANNER[i])
    print(C_BORDER + "═" * len(BANNER[0]))
    print(Fore.WHITE + Style.DIM + "Berpikir Komputasional - Aplikasi Manajemen Tugas".center(len(BANNER[0])))
    print()

def print_line(n):
    print(C_BORDER + "─" * n)

def print_judul(teks):
    lebar = len(teks) + 2
    print(C_BORDER + "╔" + "═" * lebar + "╗")
    print(C_BORDER + "║ " + C_JUDUL + teks + C_BORDER + " ║")
    print(C_BORDER + "╚" + "═" * lebar + "╝")

def print_sukses(teks):
    print(C_SUKSES + "[ OK ] " + Fore.GREEN + teks)

def print_error(teks):
    print(C_ERROR + "[ !! ] " + Fore.RED + teks)

def print_info(teks):
    print(Fore.CYAN + "[ i ] " + C_TEKS + teks)

def ask(teks):
    # print dan input dipisah supaya warna prompt tetap tampil di semua terminal
    print(C_PROMPT + teks, end="")
    return input()

def pause():
    ask("[ENTER] untuk lanjut.")

def print_menu(judul, daftar):
    # daftar = list of (kode, label); lebar kotak mengikuti teks terpanjang
    terpanjang = len(judul)
    for kode, label in daftar:
        panjang = len(f"[{kode}] {label}")
        if panjang > terpanjang:
            terpanjang = panjang

    print(C_BORDER + "┌" + "─" * (terpanjang + 2) + "┐")
    print(C_BORDER + "│ " + C_HEADER + judul.center(terpanjang) + C_BORDER + " │")
    print(C_BORDER + "├" + "─" * (terpanjang + 2) + "┤")
    for kode, label in daftar:
        sisa = terpanjang - len(f"[{kode}] {label}")
        warna_kode = Fore.RED + Style.BRIGHT if kode == "0" else Fore.CYAN + Style.BRIGHT
        print(C_BORDER + "│ " + warna_kode + f"[{kode}] " + C_TEKS + label + " " * sisa + C_BORDER + " │")
    print(C_BORDER + "└" + "─" * (terpanjang + 2) + "┘")

def main_menu():
    print_menu("MENU UTAMA", [
        ("1", "Add Task"),
        ("2", "Edit Task"),
        ("3", "View Tasks"),
        ("4", "Delete Task"),
        ("0", "Exit Program"),
    ])

def menu_edit_task():
    print_menu("MENU EDIT", [
        ("1", "Edit Nama"),
        ("2", "Edit Deadline"),
        ("3", "Edit Lama Kerja"),
        ("4", "Edit Status"),
        ("5", "Back"),
        ("0", "Exit Edit Menu"),
    ])

def menu_edit_status():
    print_menu("PILIH STATUS", [
        ("1", "ACTIVE"),
        ("2", "DONE"),
        ("3", "DEACTIVE"),
    ])

def menu_sorting():
    print_menu("URUTKAN TUGAS", [
        ("1", "Deadline terdekat"),
        ("2", "Lama kerja tersingkat"),
        ("3", "Lama kerja terlama"),
    ])
# -----

# MODULE Tabel
# Setiap sel berupa tuple (teks, warna).
# Lebar kolom k:  w_k = max( len(header_k), max_i len(sel_ik) )
def hitung_lebar_kolom(headers: list, rows: list) -> list:
    lebar = []
    for k in range(len(headers)):
        terpanjang = len(headers[k])
        for baris in rows:
            if len(baris[k][0]) > terpanjang:
                terpanjang = len(baris[k][0])
        lebar.append(terpanjang)
    return lebar

def garis_tabel(lebar: list, kiri: str, tengah: str, kanan: str) -> str:
    isi = ""
    for k in range(len(lebar)):
        isi += "─" * (lebar[k] + 2)
        if k < len(lebar) - 1:
            isi += tengah
    return C_BORDER + kiri + isi + kanan

def print_table(headers: list, rows: list) -> None:
    lebar = hitung_lebar_kolom(headers, rows)

    print(garis_tabel(lebar, "┌", "┬", "┐"))

    baris_header = C_BORDER + "│"
    for k in range(len(headers)):
        baris_header += " " + C_HEADER + headers[k].center(lebar[k]) + " " + C_BORDER + "│"
    print(baris_header)

    print(garis_tabel(lebar, "├", "┼", "┤"))

    for baris in rows:
        teks_baris = C_BORDER + "│"
        for k in range(len(baris)):
            teks, warna = baris[k]
            teks_baris += " " + warna + teks.ljust(lebar[k]) + " " + C_BORDER + "│"
        print(teks_baris)

    print(garis_tabel(lebar, "└", "┴", "┘"))

def warna_status(status: str) -> str:
    if status == "ACTIVE":
        return Fore.GREEN + Style.BRIGHT
    elif status == "DONE":
        return Fore.CYAN + Style.BRIGHT
    return Fore.RED + Style.BRIGHT

def warna_sisa_hari(sisa_hari: int) -> str:
    if sisa_hari <= 3:
        return Fore.RED + Style.BRIGHT
    elif sisa_hari <= 7:
        return Fore.YELLOW + Style.BRIGHT
    return Fore.GREEN
# -----

# MODULE Notifikasi
def tanggal_valid(deadline_str: str) -> bool:
    if len(deadline_str) != 10:
        return False
    try:
        datetime.date.fromisoformat(deadline_str)
        return True
    except ValueError:
        return False

def lama_kerja_valid(lama_str: str) -> bool:
    return lama_str.isdigit() and int(lama_str) > 0

def hitung_sisa_hari(deadline_str: str):
    if not tanggal_valid(deadline_str):
        return None
    hari_ini = datetime.date.today()
    deadline = datetime.date.fromisoformat(deadline_str)
    selisih = deadline - hari_ini
    return selisih.days

def tampilkan_notifikasi() -> None:
    tasks = load_tasks()

    ada_notif = False
    rows = []

    print_judul("NOTIFIKASI TUGAS (RENTANG 7 HARI)")

    for task in tasks:
        if task["status"] != "ACTIVE":
            continue
        sisa_hari = hitung_sisa_hari(task["deadline"])

        if sisa_hari is None:
            ada_notif = True
            rows.append([
                (task["nama"], C_TEKS),
                (task["deadline"], C_ERROR),
                ("DEADLINE TIDAK VALID", C_ERROR),
            ])
            continue

        durasi = int(task["lama_kerja"])

        if sisa_hari <= 7 or sisa_hari <= durasi:
            ada_notif = True
            if sisa_hari < 0:
                teks_sisa = f"LEWAT {abs(sisa_hari)} hari"
            else:
                teks_sisa = f"{sisa_hari} hari"
            rows.append([
                (task["nama"], C_TEKS),
                (task["deadline"], C_TEKS),
                (teks_sisa, warna_sisa_hari(sisa_hari)),
            ])

    if ada_notif:
        print_table(["Nama Tugas", "Deadline", "Sisa"], rows)
    else:
        print_sukses("Tidak ada tugas mendesak.")
        print_line(15)
# -----

# MODULE Sorting
def sort_tasks(tasks: list[dict], mode: str = "deadline_asc") -> list[dict]:
    list_tasks = list(tasks)
    jumlah_task = len(list_tasks)

    for i in range(jumlah_task):
        for j in range(i+1, jumlah_task):
            task_A = list_tasks[i]
            task_B = list_tasks[j]

            durasi_A = int(task_A["lama_kerja"])
            durasi_B = int(task_B["lama_kerja"])

            deadline_A = task_A["deadline"]
            deadline_B = task_B["deadline"]

            switch = False

            if mode == "durasi_asc":
                if durasi_B < durasi_A:
                    switch = True
                elif durasi_B == durasi_A and deadline_B < deadline_A:
                    switch = True
            elif mode == "durasi_desc":
                if durasi_B > durasi_A:
                    switch = True
                elif durasi_B == durasi_A and deadline_B < deadline_A:
                    switch = True
            elif mode == "deadline_asc":
                if deadline_B < deadline_A:
                    switch = True
                elif deadline_B == deadline_A and durasi_B < durasi_A:
                    switch = True

            if switch:
                list_tasks[i], list_tasks[j] = list_tasks[j], list_tasks[i]

    return list_tasks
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
def add_task(nama: str, deadline: str, lama_kerja: str, status: str = "ACTIVE") -> bool:
    if not tanggal_valid(deadline) or not lama_kerja_valid(lama_kerja):
        return False

    task = {
        "nama": nama,
        "deadline": deadline,
        "lama_kerja": lama_kerja,
        "status": status,
    }

    with open(TASK_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(task, ensure_ascii=False) + "\n")
    return True

def input_add_task() -> None:
    clear_terminal()
    print_judul("TAMBAH TUGAS")

    nama = ask("Masukkan nama tugas: ")

    deadline = ask("Masukkan deadline tugas [YYYY-MM-DD]: ").strip()
    if not tanggal_valid(deadline):
        print_error("Deadline tidak valid! Tugas TIDAK ditambahkan.")
        pause()
        return

    lama_kerja = ask("Masukkan lama kerja tugas [Hari]: ").strip()
    if not lama_kerja_valid(lama_kerja):
        print_error("Lama kerja tidak valid! Tugas TIDAK ditambahkan.")
        pause()
        return

    add_task(nama, deadline, lama_kerja)
    print_sukses(f"Tugas {nama} berhasil DITAMBAHKAN!")
    time.sleep(0.8)
# -----

# MODULE Delete Task
def delete_task(task_idx: int, tasks: list[dict]):
    tasks.pop(task_idx)
    save_tasks(tasks)

def input_delete():
    view_tasks(2)

    task_idx = int(ask("Masukkan index tugas yang akan dihapus: "))
    tasks = sort_tasks(load_tasks())

    nama = tasks[task_idx-1]["nama"]

    delete_task(task_idx-1, tasks)

    print_sukses(f"Tugas {nama} berhasil DIHAPUS!")
# -----

# MODULE View Tasks
def view_tasks(cat: int) -> None:
    clear_terminal()

    all_tasks = load_tasks()
    if not all_tasks:
        print_info("Belum ada tugas tersimpan.")
        return

    if cat == 1:
        menu_sorting()

        user_choice = int(ask("Pilih opsi pengurutan: "))
        mode = "deadline_asc"

        clear_terminal()

        if user_choice == 1:
            mode = "deadline_asc"
        elif user_choice == 2:
            mode = "durasi_asc"
        elif user_choice == 3:
            mode = "durasi_desc"

        sorted_tasks = sort_tasks(all_tasks, mode)
    elif cat == 2:
        sorted_tasks = sort_tasks(all_tasks)

    print_judul("DAFTAR TUGAS")

    rows = []
    for idx, task in enumerate(sorted_tasks, start=1):
        sisa_hari = hitung_sisa_hari(task["deadline"])
        if sisa_hari is None:
            warna_deadline = C_ERROR
        elif task["status"] == "ACTIVE":
            warna_deadline = warna_sisa_hari(sisa_hari)
        else:
            warna_deadline = Fore.WHITE + Style.DIM
        rows.append([
            (str(idx), Fore.CYAN + Style.BRIGHT),
            (task["nama"], C_TEKS),
            (task["deadline"], warna_deadline),
            (f"{task['lama_kerja']} hari", C_TEKS),
            (task["status"], warna_status(task["status"])),
        ])

    print_table(["No", "Nama Tugas", "Deadline", "Lama Kerja", "Status"], rows)
# -----

# MODULE Edit Task
def edit_status(task_idx: int, tasks: list[dict]) -> None:
    menu_edit_status()

    user_choice = int(ask("Masukkan pilihan status baru: "))

    new_status = tasks[task_idx]["status"]

    if user_choice == 1:
        new_status = "ACTIVE"
    elif user_choice == 2:
        new_status = "DONE"
    elif user_choice == 3:
        new_status = "DEACTIVE"

    tasks[task_idx]["status"] = new_status
    save_tasks(tasks)

def edit_lama_kerja(task_idx: int, tasks: list[dict]) -> bool:
    new_lama_kerja = ask("Masukkan lama kerja tugas baru: ").strip()
    if not lama_kerja_valid(new_lama_kerja):
        return False

    tasks[task_idx]["lama_kerja"] = new_lama_kerja
    save_tasks(tasks)
    return True

def edit_deadline(task_idx: int, tasks: list[dict]) -> bool:
    new_deadline = ask("Masukkan deadline tugas baru [YYYY-MM-DD]: ").strip()
    if not tanggal_valid(new_deadline):
        return False

    tasks[task_idx]["deadline"] = new_deadline
    save_tasks(tasks)
    return True

def edit_name(task_idx: int, tasks: list[dict]) -> None:
    new_name = ask("Masukkan nama tugas baru: ")

    tasks[task_idx]["nama"] = new_name
    save_tasks(tasks)

def input_edit_task():
    loop = True
    task_idx = 0

    while(loop):
        view_tasks(2)

        if task_idx == 0:
            task_idx = int(ask("Masukkan index tugas [0 untuk EXIT]: "))
            if task_idx == 0:
                loop = False
                continue
            view_tasks(2)

        print(C_TEKS + "Index Tugas Target: " + C_JUDUL + f"[{task_idx}]")
        menu_edit_task()
        user_choice = int(ask("Masukkan pilihan fitur: "))

        tasks = sort_tasks(load_tasks())

        if user_choice == 1:
            edit_name(task_idx - 1, tasks)
            print_sukses("Edit nama SUKSES!")
            pause()
        elif user_choice == 2:
            if edit_deadline(task_idx - 1, tasks):
                print_sukses("Edit deadline SUKSES!")
            else:
                print_error("Deadline tidak valid! Deadline TIDAK diubah.")
            pause()
        elif user_choice == 3:
            if edit_lama_kerja(task_idx - 1, tasks):
                print_sukses("Edit lama kerja SUKSES!")
            else:
                print_error("Lama kerja tidak valid! Lama kerja TIDAK diubah.")
            pause()
        elif user_choice == 4:
            edit_status(task_idx - 1, tasks)
            print_sukses("Edit status tugas SUKSES!")
            pause()
        elif user_choice == 5:
            task_idx = 0
        elif user_choice == 0:
            loop = False
# ------

# MAIN PROGRAM
def main_loop():
    loop = True
    tampilkan_notif = True

    while(loop):
        clear_terminal()
        
        if tampilkan_notif:
            tampilkan_notifikasi()
            tampilkan_notif = False

        main_menu()

        user_choice = int(input("Masukkan opsi pilihan fitur: "))

        if user_choice == 1:
            input_add_task()
        elif user_choice == 2:
            input_edit_task()
        elif user_choice == 3:
            view_tasks(1)
            pause()
        elif user_choice == 4:
            input_delete()
            pause()
        elif user_choice == 0:
            loop = False

if __name__ == "__main__":
    main_loop()