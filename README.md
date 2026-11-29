# Todo-List-Berkom2

# Panduan dan Penjelasan Tiap Modul
# Notifikasi
1. panggil fungsi tampilkan_notifikasi()
2. set ada_notif = false terlebih dahulu
3. print judul "NOTIFIKASI TUGAS (RENTANG 7 HARI)"
4. looping untuk setiap task di tasks(daftar tugas)
5. jika status tugas bukanlah ACTIVE maka continue(skip)
6. jika status tugas = ACTIVE maka hitung sisa hari dari hari ini hingga deadline dengan memanggil fungsi hitung_sisa_hari(deadline)
7. ambil tanggal hari ini dengan datetime.date.today() dan assign ke variable hari_ini
8. ubah format deadline dari string dengan datetime.date.fromisoformat(deadline_str)
9. hitung selisih hari dengan deadline - hari ini
10. kembalikan nilai selisih dalam format tanggal dan assign ke variable sisa_hari di fungsi tampilkan_notifikasi()
11. ambil durasi tugas pada looping ke-n dengan task["lama_kerja"] dan ubah tipe datanya menjadi integer
12. jika sisa hari kurang dari sama dengan 7 atau ternyata sisa hari kurang dari durasi lama kerja maka aktifkan notifikasi dengan set ada_notif = True
13. print "nama tugas - deadline - sisa {sisa_hari} hari"
14. jika tidak ada notif (ada_notif tetap False) maka print("Tidak ada tugas mendesak.")
15. print garis pembatas dengan memanggil fungsi print_line(n)

# MAIN
- set loop = true biar programnya jalan terus
- set tampilkan_notif = true biar muncul notifikasinya
- looping:
1. clear terminal dulu
2. tampilin notif kalau baru pertama run dengan memanggil fungsi tampilkan_notifikasi()
3. tampilin main menu:
[1] add task
[2] edit task
[3] view tasks
[4] delete task
[0] exit program
4. ambil user input
5. kalau 1 masuk ke add task, 2 masuk ke edit task, 3 ke view task, 4 ke delete task
6. kalau 0 berarti set loop = false

# Add task
1. panggil fungsi input_add_task()
2. clear terminal dulu
3. ambil input nama tugas, deadline, dan lama kerja
4. panggil fungsi add_task dengan argument nama, deadline, lama kerja 
5. buat dictionary isinya nama, deadline, lama_kerja, dan status
6. set status default = ACTIVE
7. buka file txt Json dan gunakan mode append lalu tulis property tugas dengan format Json:
{"nama": "nama tugas", "deadline": "YYYY-MM-DD", "lama_kerja": "x", "status": "ACTIVE/DEACTIVE"}

# File handler
- fungsi load_taks() -> buat meload semua tugas di tiap line di txt JSON dalam sbeuah list
1. deklarasikan dan inisialisasikan variable tasks sbeagai list kosong
2. buka file dengan "with" dan mode read
3. looping untuk tiap line di file
4. ubah setiap line menjadi line yang tanpa whitespace dengan line.strip()
5. append clean line ke tasks
- fungsi save_tasks() -> buat menyimpan perubahan yang dibuat
1. buka file dengan "with" dan mode write
2. looping untuk tiap task di tasks dan tulis tiap tugas di list tasks

# Sorting
1. ambil seluruh tugas yang ada di txt Json dan assign ke sebuah list
2. cari jumlah tugas dengan menggunakan len(list_tasks)
3. looping untuk semua tugas dengan metode bubble sort yang bergantung pada mode sorting yang ada di argument pemanggilan
4. kembalikan list tugas yang sudah diurutkan

# view task
1. clear terminal dahulu
2. load semua tugas dengan memanggil fungsi load_tasks dan assign ke variable all_tasks
3. cek apakah ada setidaknya 1 tugas
4. jika tidak ada tugas, print "belum ada tugas" dan akhiri pemanggilan fungsi
5. cek kategori pemanggilan, 1=pemanggilan dari pengguna (pengguna memang ingin melihat list tugas dengan tipe sorting pilihan pengguna) atau 2=pemanggilan system (pemanggilan engan tipe sorting default berdasarkan deadline)
6a. jika cat(kategori) = 1, panggil fungsi menu_sorting():
[1] Deadline terdekat
[2] Lama kerja tersingkat
[3] Lama kerja terlama
7a. deklarasikan variable mode sebagai string kosong
8a. ambil user input yakni pilihan tipe sorting
9a. jika pilihan user adalah 1 maka mode = "deadline_asc", 2 maka mode = "durasi_asc", 3 maka mode = "durasi_desc"
10a. urutkan tugas berdasarkan pilihan user dengan memanggil fungsi sort_tasks() dengan argument all_tasks(list seluruh tugas) dan modenya lalu assign ke variable sorted_tasks
6b. jika cat(kategori) = 2, langusng urutkan tugas dengan memanggil fungsi sort_tasks() dengan argument all_tasks serta mode default "deadline_asc"
11. looping untuk semua tugas di all_tasks, print dengan format idx. |nama|deadline|lama_kerja|status

# Edit task
1. panggil fungsi input_edit_task
2. set loop = True agar menu edit tugas selalu berjalan hingga pengguna ingin berhenti mengedit tugas
3. set index tugas target = 0 sebagai index inisial sebelum user mulai mengedit
4. looping:
- panggil fungsi view_tasks dengan argument 2 karena merupakan pemanggilan dari system
- cek apakah index tugas = 0, jika iya berarti user belum memasukkan index tugas yang ditarget, jika != 0 maka user sudah memasukkan index target sebelumnya. 
~ jika task_idx = 0 maka kita perlu mengambil index tugas yang ditarget user atau jika user ingin keluar dari menu edit maka masukkan input 0
~ panggil fungsi view_tasks(2)
- print "Index Tugas Target: task_idx"
- panggil fungsi menu_edit_task():
[1] Edit nama
[2] Edit deadline
[3] edit lama kerja
[4] edit status
[5] back -> ganti index tugas target
[0] exit edit menu
- kalau pilihan antara 1-4, tinggal panggil fungsi edit yang beraitan:
1 -> edit_name(task_idx - 1, tasks)
2 -> edit_deadline(sama)
3 -> edit_lama_kerja(sama)
4 -> edit_status(sama)
- untuk edit status, ada perbedaan dari 1-3 karena hanya ada 3 status yakni "ACTIVE", "DONE", dan "DEACTIVE"
- untuk pemanggilan 1-4 setelah selesai edit selalu print "Edit x SUKSES!"
- lalu panggil fungsi pause() untuk menunggu user menekan ENTER sebelum Kembali ke menu sebelumnya
- kalau pilihan = 5, maka set task_idx = 0 agar user bisa mengganti index tugas target
- kalau pilihan = 0, maka set loop = False

# Delete task
1. panggil fungsi input_delete()
2. ambil input index tugas yang ingin dihapus
3. load tugas tugas dengan memanggil fungsi load_tasks
4. sebelum hapus, simpan nama tugas yang akan dihapus terlebih dahulu untuk nanti diprint
5. panggil fungsi delete_task(task_idx - 1, tasks)
6. gunakan .pop untuk menghapus tugas dari list tugsa
7. buka file txt Json dan gunakan mode write dan tulis txt berdasarkan tasks(list tugas)
8. print "Tugas {nama} berhasil DIHAPUS!"