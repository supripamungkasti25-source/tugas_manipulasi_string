# ==============================================================================
# TUGAS PROGRAMMING PYTHON: FUNCTION & MANIPULASI STRING
# Mata Kuliah: Pemrograman Dasar
# ==============================================================================

def reverse_per_kata(kalimat):
    """
    Tujuan: Membalik setiap kata dalam kalimat tanpa mengubah urutan posisi katanya.
    Cara Kerja: 
    1. Memecah kalimat menjadi list kata-kata berdasarkan spasi menggunakan .split().
    2. Melakukan perulangan untuk membalik karakter setiap kata dengan teknik slicing [::-1].
    3. Menggabungkan kembali list kata yang sudah dibalik menjadi satu string menggunakan .join().
    """
    kata_kata = kalimat.split(" ")
    kata_terbalik = [kata[::-1] for kata in kata_kata]
    return " ".join(kata_terbalik)


def urutkan_kalimat(kalimat, urutan):
    """
    Tujuan: Mengurutkan ulang kata-kata dalam kalimat berdasarkan indeks posisi baru 
            yang diberikan di dalam sebuah list (dimulai dari angka 1).
    Cara Kerja:
    1. Memecah kalimat menjadi list kata-kata.
    2. Membuat list kosong dengan ukuran yang sama untuk menampung hasil urutan baru.
    3. Memetakan setiap kata ke indeks barunya (urutan[i] - 1 karena indeks Python mulai dari 0).
    4. Menggabungkan kembali list hasil menjadi string utuh.
    """
    kata_kata = kalimat.split(" ")
    # Membuat list penampung dengan panjang yang sama, diisi string kosong
    hasil_urut = [""] * len(kata_kata)

    for i in range(len(kata_kata)):
        # Konversi dari standar angka 1 ke indeks indeks 0
        posisi_baru = urutan[i] - 1
        hasil_urut[posisi_baru] = kata_kata[i]

    return " ".join(hasil_urut)


def ganti_vokal(kalimat, opsi):
    """
    Tujuan: Mengganti huruf vokal tertentu dengan simbol angka/karakter unik 
            berdasarkan opsi yang dipilih (1 untuk vokal kecil, 2 untuk vokal kapital).
    Cara Kerja:
    1. Mendefinisikan kamus (dictionary) pemetaan huruf vokal ke simbol transformasinya.
    2. Melakukan iterasi karakter demi karakter pada kalimat.
    3. Mengecek kondisi opsi:
       - Opsi 1: Karakter diganti jika ada di daftar vokal kecil ('a', 'i', 'u', 'e', 'o').
       - Opsi 2: Karakter diganti jika ada di daftar vokal kapital ('A', 'I', 'U', 'E', 'O').
    4. Menggabungkan karakter kembali menjadi teks utuh.
    """
    # Kamus konversi vokal ke simbol sesuai spesifikasi soal
    kamus_vokal = {
        'a': '4', 'i': '1', 'u': '|_|', 'e': '3', 'o': '0',
        'A': '4', 'I': '1', 'U': '|_|', 'E': '3', 'O': '0'
    }

    hasil_karakter = []
    vokal_kecil = ['a', 'i', 'u', 'e', 'o']
    vokal_kapital = ['A', 'I', 'U', 'E', 'O']

    for char in kalimat:
        if opsi == 1 and char in vokal_kecil:
            hasil_karakter.append(kamus_vokal[char])
        elif opsi == 2 and char in vokal_kapital:
            hasil_karakter.append(kamus_vokal[char])
        else:
            # Tetap masukkan karakter asli jika tidak memenuhi syarat
            hasil_karakter.append(char)

    return "".join(hasil_karakter)


# ==============================================================================
# BAGIAN PENGUJIAN OTOMATIS (HARDCODED DEMO)
# Gunakan bagian ini untuk keperluan screenshot hasil eksekusi program
# ==============================================================================
if __name__ == "__main__":
    print("=== HASIL UJI COBA FUNGSI PYTHON ===")
    print()

    # 1. Uji Coba Fungsi reverse_per_kata()
    print("1. Test reverse_per_kata:")
    print("   Input  : \"AKU CINTA KAMU\"")
    print("   Output :", reverse_per_kata("AKU CINTA KAMU"))
    print("-" * 50)

    # 2. Uji Coba Fungsi urutkan_kalimat()
    print("2. Test urutkan_kalimat:")
    print("   Input  : \"HARI INI SEDANG BELAJAR PYTHON\", [5, 1, 4, 3, 2]")
    print("   Output :", urutkan_kalimat(
        "HARI INI SEDANG BELAJAR PYTHON", [5, 1, 4, 3, 2]))
    print("-" * 50)

    # 3. Uji Coba Fungsi ganti_vokal() Opsi 1 (Vokal Kecil)
    print("3. Test ganti_vokal (Opsi 1 - Vokal Kecil):")
    print("   Input  : \"Aku Cinta Kamu\", 1")
    print("   Output :", ganti_vokal("Aku Cinta Kamu", 1))
    print("-" * 50)

    # 4. Uji Coba Fungsi ganti_vokal() Opsi 2 (Vokal Kapital)
    print("4. Test ganti_vokal (Opsi 2 - Vokal Kapital):")
    print("   Input  : \"Aku Cinta Kamu\", 2")
    print("   Output :", ganti_vokal("Aku Cinta Kamu", 2))
    print("=" * 36)
