from operasi_data import hitung_na


def cari_nim_linear(data, target_nim):
    """Linear Search berdasarkan NIM. Mengembalikan (indeks, jumlah_perbandingan)."""
    perbandingan = 0
    for i in range(len(data)):
        perbandingan += 1
        if data[i][0] == target_nim:
            return i, perbandingan
    return -1, perbandingan


def cari_nama_manual(data, keyword):
    """Pencarian nama/kata kunci case-insensitive secara manual."""
    hasil = []
    perbandingan = 0
    kata = keyword.lower()
    panjang_kata = len(kata)

    for mhs in data:
        nama_lower = mhs[1].lower()
        panjang_nama = len(nama_lower)
        cocok = False

        if panjang_kata > 0 and panjang_kata <= panjang_nama:
            for i in range(panjang_nama - panjang_kata + 1):
                perbandingan += 1
                if nama_lower[i : i + panjang_kata] == kata:
                    cocok = True
                    break

        if cocok:
            hasil.append(mhs)

    return hasil, perbandingan


def urutkan_nilai_insertion(data, ascending=True):
    """Insertion Sort berdasarkan Nilai Akhir (NA) pada salinan nested list."""
    hasil = [row[:] for row in data]
    n = len(hasil)

    for i in range(1, n):
        kunci = hasil[i]
        na_kunci = hitung_na(kunci)
        j = i - 1

        while j >= 0:
            na_j = hitung_na(hasil[j])
            perlu_geser = (na_j > na_kunci) if ascending else (na_j < na_kunci)
            if not perlu_geser:
                break
            hasil[j + 1] = hasil[j]
            j -= 1

        hasil[j + 1] = kunci

    return hasil