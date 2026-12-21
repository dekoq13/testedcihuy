from operasi_data import hitung_na, konversi_grade


def tampilkan_statistik(data):
    print("\n=== Statistik Nilai Mahasiswa ===")
    if len(data) == 0:
        print("Belum ada data mahasiswa untuk dihitung.")
        return

    jumlah = 0
    total_na = 0.0
    lulus = 0
    tidak_lulus = 0
    grade_count = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}

    tertinggi_na = -1.0
    tertinggi_nama = []
    terendah_na = 101.0
    terendah_nama = []

    for mhs in data:
        na = hitung_na(mhs)
        grade = konversi_grade(na)

        jumlah += 1
        total_na += na
        grade_count[grade] += 1

        if na >= 65:
            lulus += 1
        else:
            tidak_lulus += 1

        if na > tertinggi_na:
            tertinggi_na = na
            tertinggi_nama = [mhs[1]]
        elif na == tertinggi_na:
            tertinggi_nama.append(mhs[1])

        if na < terendah_na:
            terendah_na = na
            terendah_nama = [mhs[1]]
        elif na == terendah_na:
            terendah_nama.append(mhs[1])

    rata_rata = total_na / jumlah

    print(f"Jumlah Mahasiswa       : {jumlah}")
    print(f"Rata-rata Kelas        : {rata_rata:.2f}")
    print(f"Nilai Tertinggi        : {tertinggi_na:.2f} ({', '.join(tertinggi_nama)})")
    print(f"Nilai Terendah         : {terendah_na:.2f} ({', '.join(terendah_nama)})")
    print(f"Jumlah Lulus           : {lulus}")
    print(f"Jumlah Tidak Lulus     : {tidak_lulus}")
    print("Distribusi Nilai Huruf :")
    for huruf in ["A", "B", "C", "D", "E"]:
        print(f"  - Grade {huruf} : {grade_count[huruf]} mahasiswa")