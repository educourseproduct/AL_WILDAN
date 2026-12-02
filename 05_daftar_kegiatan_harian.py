"""
Project 05 - Daftar Kegiatan Harian
Materi   : List - append, ubah elemen, enumerate, len, sum, max, min, index
Jalankan : python 05_daftar_kegiatan_harian.py
"""
# Menyimpan kegiatan dan durasinya di dalam list

print("=== DAFTAR KEGIATAN HARIAN ===")
kegiatan = ["Belajar", "Olahraga", "Membaca"]
durasi = [2, 1, 1]                            # dalam jam, urutannya sama dengan kegiatan

kegiatan_baru = input("Tambah kegiatan baru: ")
jam_baru = int(input(f"Berapa jam untuk {kegiatan_baru}? "))
kegiatan.append(kegiatan_baru)
durasi.append(jam_baru)

kegiatan[0] = "Belajar Python"                # mengubah elemen pertama

for no, nama in enumerate(kegiatan, start=1):
    print(f"{no}. {nama} - {durasi[no - 1]} jam")

print("Jumlah kegiatan :", len(kegiatan))
print("Total jam       :", sum(durasi))
terlama = kegiatan[durasi.index(max(durasi))]
tersingkat = kegiatan[durasi.index(min(durasi))]
print(f"Kegiatan terlama   : {terlama} ({max(durasi)} jam)")
print(f"Kegiatan tersingkat: {tersingkat} ({min(durasi)} jam)")
