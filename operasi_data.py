def input_nim(label="NIM"):
    while True:
        nim = input(f"{label} (angka saja): ").strip()
        if nim == "":
            print("Error: NIM tidak boleh kosong.")
        elif not nim.isdigit():
            print("Error: NIM harus berupa angka saja (tanpa huruf, spasi, atau simbol).")
        else:
            return nim


def input_nilai(label):
    while True:
        teks = input(f"{label} (0-100): ").strip()
        try:
            nilai = float(teks)
            if 0 <= nilai <= 100:
                return nilai
            print("Error: Nilai harus berada di rentang 0 sampai 100.")
        except ValueError:
            print("Error: Input harus berupa angka.")


def nim_sudah_ada(data, nim):
    for mhs in data:
        if mhs[0] == nim:
            return True
    return False


def hitung_na(mhs):
    return (0.1 * mhs[2]) + (0.2 * mhs[3]) + (0.3 * mhs[4]) + (0.4 * mhs[5])


def konversi_grade(na):
    if na >= 85:
        return "A"
    elif na >= 75:
        return "B"
    elif na >= 65:
        return "C"
    elif na >= 50:
        return "D"
    return "E"


def status_lulus(na):
    return "Lulus" if na >= 65 else "Tidak Lulus"


def cetak_header_tabel():
    print("-" * 88)
    print(
        f"{'No':<4} {'NIM':<12} {'Nama':<20} {'Hadir':>6} {'Tugas':>6} "
        f"{'UTS':>6} {'UAS':>6} {'NA':>7} {'Grd':>4} {'Status':<12}"
    )
    print("-" * 88)


def cetak_baris_mahasiswa(no, mhs):
    na = hitung_na(mhs)
    grade = konversi_grade(na)
    status = status_lulus(na)
    print(
        f"{no:<4} {mhs[0]:<12} {mhs[1]:<20} {mhs[2]:>6.1f} {mhs[3]:>6.1f} "
        f"{mhs[4]:>6.1f} {mhs[5]:>6.1f} {na:>7.2f} {grade:>4} {status:<12}"
    )


def tampilkan_daftar(data, judul="Daftar Data Mahasiswa"):
    print(f"\n=== {judul} ===")
    if len(data) == 0:
        print("Belum ada data mahasiswa.")
        return

    cetak_header_tabel()
    for i in range(len(data)):
        cetak_baris_mahasiswa(i + 1, data[i])
    print("-" * 88)


def tambah_mahasiswa(data):
    print("\n=== Tambah Data Mahasiswa ===")
    while True:
        nim = input_nim("NIM")
        if nim_sudah_ada(data, nim):
            print("Error: NIM sudah terdaftar, gunakan NIM lain.")
        else:
            break

    while True:
        nama = input("Nama: ").strip()
        if nama == "":
            print("Error: Nama tidak boleh kosong.")
        else:
            break

    kehadiran = input_nilai("Nilai Kehadiran")
    tugas = input_nilai("Nilai Tugas")
    uts = input_nilai("Nilai UTS")
    uas = input_nilai("Nilai UAS")

    data.append([nim, nama, kehadiran, tugas, uts, uas])
    print(f"Berhasil menambahkan mahasiswa '{nama}' (NIM: {nim}).")


def ubah_nilai(data, fungsi_cari_nim):
    print("\n=== Ubah Nilai Mahasiswa ===")
    if len(data) == 0:
        print("Belum ada data mahasiswa.")
        return

    nim = input_nim("Masukkan NIM mahasiswa yang akan diubah")
    idx, perbandingan = fungsi_cari_nim(data, nim)
    if idx == -1:
        print(f"Mahasiswa dengan NIM '{nim}' tidak ditemukan ({perbandingan} perbandingan).")
        return

    mhs = data[idx]
    print(f"Data ditemukan: {mhs[1]} (NIM: {mhs[0]})")
    print(f"Nilai saat ini -> Hadir: {mhs[2]}, Tugas: {mhs[3]}, UTS: {mhs[4]}, UAS: {mhs[5]}")

    mhs[2] = input_nilai("Nilai Kehadiran Baru")
    mhs[3] = input_nilai("Nilai Tugas Baru")
    mhs[4] = input_nilai("Nilai UTS Baru")
    mhs[5] = input_nilai("Nilai UAS Baru")

    print(f"Nilai untuk '{mhs[1]}' berhasil diperbarui.")


def hapus_mahasiswa(data, fungsi_cari_nim):
    print("\n=== Hapus Data Mahasiswa ===")
    if len(data) == 0:
        print("Belum ada data mahasiswa.")
        return

    nim = input_nim("Masukkan NIM mahasiswa yang akan dihapus")
    idx, perbandingan = fungsi_cari_nim(data, nim)
    if idx == -1:
        print(f"Mahasiswa dengan NIM '{nim}' tidak ditemukan ({perbandingan} perbandingan).")
        return

    mhs = data[idx]
    konfirmasi = input(f"Yakin hapus '{mhs[1]}' (NIM: {mhs[0]})? (y/n): ").strip().lower()
    if konfirmasi == "y":
        data.pop(idx)
        print("Data mahasiswa berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def filter_kelulusan(data, cari_lulus=True):
    judul = "Mahasiswa yang Lulus" if cari_lulus else "Mahasiswa yang Tidak Lulus"
    hasil = []
    for mhs in data:
        na = hitung_na(mhs)
        if cari_lulus and na >= 65:
            hasil.append(mhs)
        elif not cari_lulus and na < 65:
            hasil.append(mhs)
    tampilkan_daftar(hasil, judul)