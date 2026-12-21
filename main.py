from algoritma import cari_nama_manual, cari_nim_linear, urutkan_nilai_insertion
from operasi_data import (
    cetak_baris_mahasiswa,
    cetak_header_tabel,
    filter_kelulusan,
    hapus_mahasiswa,
    input_nim,
    tambah_mahasiswa,
    tampilkan_daftar,
    ubah_nilai,
)
from statistik import tampilkan_statistik


def menu_cari_mahasiswa(data):
    print("\n=== Cari Mahasiswa ===")
    if len(data) == 0:
        print("Belum ada data mahasiswa.")
        return

    print("1. Cari berdasarkan NIM (Linear Search)")
    print("2. Cari berdasarkan Nama / Kata Kunci")
    pilihan = input("Pilih metode (1/2): ").strip()

    if pilihan == "1":
        target = input_nim("Masukkan NIM")
        idx, perbandingan = cari_nim_linear(data, target)
        print(f"Jumlah perbandingan dilakukan: {perbandingan}")
        if idx != -1:
            cetak_header_tabel()
            cetak_baris_mahasiswa(1, data[idx])
            print("-" * 88)
        else:
            print(f"Mahasiswa dengan NIM '{target}' tidak ditemukan.")

    elif pilihan == "2":
        keyword = input("Masukkan nama atau kata kunci: ").strip()
        if keyword == "":
            print("Error: Kata kunci tidak boleh kosong.")
            return
        hasil, perbandingan = cari_nama_manual(data, keyword)
        print(f"Jumlah perbandingan dilakukan: {perbandingan}")
        if len(hasil) > 0:
            tampilkan_daftar(hasil, f"Hasil Pencarian Nama '{keyword}'")
        else:
            print(f"Tidak ada mahasiswa yang cocok dengan '{keyword}'.")
    else:
        print("Pilihan tidak valid.")


def menu_urutkan_nilai(data):
    print("\n=== Urutkan Nilai Mahasiswa (Insertion Sort) ===")
    if len(data) == 0:
        print("Belum ada data mahasiswa.")
        return

    print("1. Ascending (Kecil ke Besar)")
    print("2. Descending (Besar ke Kecil)")
    pilihan = input("Pilih urutan (1/2): ").strip()

    if pilihan == "1":
        hasil = urutkan_nilai_insertion(data, ascending=True)
        tampilkan_daftar(hasil, "Data Urut Nilai Akhir (Ascending)")
    elif pilihan == "2":
        hasil = urutkan_nilai_insertion(data, ascending=False)
        tampilkan_daftar(hasil, "Data Urut Nilai Akhir (Descending)")
    else:
        print("Pilihan tidak valid.")


def tampilkan_menu():
    print("\n" + "=" * 42)
    print("   SISTEM PENGOLAHAN NILAI MAHASISWA")
    print("=" * 42)
    print("1. Tambah Data Mahasiswa")
    print("2. Tampilkan Seluruh Data Mahasiswa")
    print("3. Cari Mahasiswa")
    print("4. Ubah Nilai Mahasiswa")
    print("5. Hapus Data Mahasiswa")
    print("6. Tampilkan Statistik Nilai")
    print("7. Urutkan Nilai Mahasiswa")
    print("8. Tampilkan Mahasiswa yang Lulus")
    print("9. Tampilkan Mahasiswa yang Tidak Lulus")
    print("10. Keluar")
    print("=" * 42)


def main():
    data_mahasiswa = []

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-10): ").strip()

        if pilihan == "1":
            tambah_mahasiswa(data_mahasiswa)
        elif pilihan == "2":
            tampilkan_daftar(data_mahasiswa)
        elif pilihan == "3":
            menu_cari_mahasiswa(data_mahasiswa)
        elif pilihan == "4":
            ubah_nilai(data_mahasiswa, cari_nim_linear)
        elif pilihan == "5":
            hapus_mahasiswa(data_mahasiswa, cari_nim_linear)
        elif pilihan == "6":
            tampilkan_statistik(data_mahasiswa)
        elif pilihan == "7":
            menu_urutkan_nilai(data_mahasiswa)
        elif pilihan == "8":
            filter_kelulusan(data_mahasiswa, cari_lulus=True)
        elif pilihan == "9":
            filter_kelulusan(data_mahasiswa, cari_lulus=False)
        elif pilihan == "10":
            print("Terima kasih. Program selesai.")
            break
        else:
            print("Error: Pilihan tidak valid. Masukkan angka 1-10.")


if __name__ == "__main__":
    main()