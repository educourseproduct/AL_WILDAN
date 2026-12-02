"""
Project 07 - Laporan Produktivitas Mingguan
Materi   : Function - def, parameter, nilai default, return
Jalankan : python 07_laporan_produktivitas.py
"""
# Memecah program skor produktif menjadi beberapa function


def hitung_skor(jam_belajar, jam_olahraga, bonus_membaca=False):
    bonus = 1 if bonus_membaca else 0
    return jam_belajar + jam_olahraga + bonus


def tentukan_kategori(skor):
    if skor >= 8:
        return "Sangat Produktif"
    elif skor >= 5:
        return "Cukup Produktif"
    return "Belum Produktif"


def tampilkan_laporan(hari, skor):
    print(f"{hari:7}: skor {skor:2} -> {tentukan_kategori(skor)}")


print("=== LAPORAN PRODUKTIVITAS MINGGUAN ===")
data = [("Senin", 3, 2, True), ("Selasa", 2, 1, False), ("Rabu", 5, 2, True),
        ("Kamis", 1, 0, False), ("Jumat", 4, 1, True)]
total = 0
for hari, belajar, olahraga, membaca in data:
    skor = hitung_skor(belajar, olahraga, membaca)
    total += skor
    tampilkan_laporan(hari, skor)

rata_rata = total / len(data)
print(f"\nRata-rata skor: {rata_rata:.1f} ({tentukan_kategori(rata_rata)})")
