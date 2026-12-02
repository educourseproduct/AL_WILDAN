"""
Project 03 - Cek Skor Produktif
Materi   : Conditional statement - if / elif / else, operator perbandingan & logika (and, or)
Jalankan : python 03_cek_skor_produktif.py
"""
# Menentukan kategori produktif berdasarkan jam belajar dan jam olahraga

print("=== CEK SKOR PRODUKTIF ===")
jam_belajar = int(input("Masukkan jumlah jam belajarmu: "))
jam_olahraga = int(input("Masukkan jumlah jam olahragamu: "))
skor_produktif = jam_belajar + jam_olahraga

# skor >= 8 sangat produktif, skor >= 5 cukup produktif
# jika jam belajar DAN jam olahraga kurang dari 1, beri pesan khusus
if jam_belajar < 0 or jam_olahraga < 0:
    print("Jam tidak boleh negatif. Coba masukkan lagi.")
elif jam_belajar < 1 and jam_olahraga < 1:
    print("Hari ini kamu belum belajar dan belum berolahraga. Yuk mulai dari 1 jam!")
elif skor_produktif >= 8:
    print(f"Skor produktif kamu: {skor_produktif}, maka kamu Sangat Produktif")
elif skor_produktif >= 5:
    print(f"Skor produktif kamu: {skor_produktif}, maka kamu Cukup Produktif")
else:
    print(f"Skor produktif kamu: {skor_produktif}, kamu Belum Produktif")
