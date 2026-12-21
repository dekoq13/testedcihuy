# Sistem Pengolahan Nilai Mahasiswa (CLI - Python 3)

Tugas Besar Ujian Akhir Semester (UAS) mata kuliah **Algoritma dan Pemrograman 1** (4 SKS) — Program Studi Teknik Informatika, Universitas Teknologi Bandung (Kelas TIF RP 26F, Dosen: Erryck Norrys, S.Kom.).

Aplikasi berbasis CLI (*Command Line Interface*) ini dibangun menggunakan pendekatan **pemrograman prosedural** (tanpa OOP, tanpa *library* pihak ketiga, dan menyimpan data di memori menggunakan *nested list*) untuk mengelola data mahasiswa, menghitung nilai akhir otomatis, melakukan pencarian manual, mengurutkan nilai dengan algoritma mandiri, menyaring kelulusan, serta menampilkan statistik kelas.

## Daftar Anggota Kelompok

| No | Nama Lengkap | NIM | Peran / Kontribusi |
| :- | :--- | :--- | :--- |
| 1 | Alif Fadillah Sidiq | - | Arsitektur utama, CRUD & validasi (`operasi_data.py`), integrasi CLI |
| 2 | - | - | Algoritma searching & sorting (`algoritma.py`) |
| 3 | - | - | Perhitungan statistik (`statistik.py`), dokumentasi `/docs` |

## Fitur Utama

- **Manajemen Data (CRUD):** Tambah data (validasi NIM unik & rentang nilai `0–100`), tampilkan seluruh data, ubah nilai, dan hapus data.
- **Perhitungan Nilai Akhir Otomatis:** Menggunakan rumus `NA = (0.1 * Kehadiran) + (0.2 * Tugas) + (0.3 * UTS) + (0.4 * UAS)`, konversi huruf (`A`–`E`), dan status kelulusan (`NA >= 65`).
- **Pencarian Manual:**
  - *Linear Search* berdasarkan NIM beserta jumlah perbandingan.
  - Pencarian nama / kata kunci (*case-insensitive*) secara manual.
- **Pengurutan Manual:** *Insertion Sort* (ascending & descending) pada salinan *nested list* tanpa `.sort()` atau `sorted()`.
- **Statistik Kelas:** Jumlah mahasiswa, rata-rata, nilai tertinggi & terendah (beserta nama), jumlah lulus/tidak lulus, dan distribusi grade `A–E` tanpa `sum()`, `max()`, atau `min()`.
- **Filter Kelulusan:** Tampilkan daftar mahasiswa yang lulus dan tidak lulus.

## Struktur Repository
## Struktur Repository

├── main.py              # Menu utama (loop 1-10) dan orkestrasi CLI
├── operasi_data.py      # Validasi, perhitungan NA/grade/status, dan CRUD
├── algoritma.py         # Linear Search, pencarian nama, dan Insertion Sort
├── statistik.py         # Perhitungan dan tampilan statistik manual
├── README.md
└── docs/
    └── laporan.md       # Penjelasan fitur, analisis algoritma, & kontribusi

## Cara Menjalankan / Clone Project
## 1. Clone repository:
git clone <URL_REPOSITORY_KELOMPOK>
cd <NAMA_FOLDER_PROJECT>
## 2. Pastikan Python 3 sudah terpasang (tidak perlu instalasi package tambahan).
Jalankan aplikasi:
python3 main.py

![Screenshot Menu Utama](https://github.com/dekoq13/testedcihuy/blob/093fac34dae0096ed7580e37a59f662cea7bc8f8/Screenshot.png)
![ss ke 2](https://github.com/dekoq13/testedcihuy/blob/396df0f062fec45b1941edd45d77778a77add067/Screenshot2.png)
