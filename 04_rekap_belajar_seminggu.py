"""
Project 04 - Rekap Jam Belajar Seminggu
Materi   : Looping - for dengan range(), while, variabel akumulator
Jalankan : python 04_rekap_belajar_seminggu.py
"""
# Mencatat jam belajar selama 7 hari, lalu menghitung kapan target tercapai

print("=== REKAP JAM BELAJAR SEMINGGU ===")
total_jam = 0
for hari in range(1, 8):                      # perulangan for: hari 1 sampai 7
    jam = int(input(f"Jam belajar hari ke-{hari}: "))
    total_jam += jam                          # akumulator
print(f"Total jam belajar seminggu : {total_jam} jam")
print(f"Rata-rata per hari         : {total_jam / 7:.1f} jam")

# perulangan while: berapa hari lagi untuk mencapai target?
target = int(input("\nTarget jam belajar bulan ini: "))
jam_per_hari = 2
hari_tambahan = 0
while total_jam < target:
    total_jam += jam_per_hari
    hari_tambahan += 1
    print(f"Hari tambahan ke-{hari_tambahan}: total {total_jam} jam")
print(f"Target tercapai setelah {hari_tambahan} hari tambahan!")
