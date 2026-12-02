"""
Project 06 - Kartu Rutinitas Harian
Materi   : Dictionary - key-value, menambah & mengubah data, items(), get()
Jalankan : python 06_kartu_rutinitas_harian.py
"""
# Menyimpan rutinitas harian dalam dictionary: kegiatan -> jam

rutinitas = {"belajar": 2, "olahraga": 1, "tidur": 8}
rutinitas["membaca"] = 1                      # menambah key baru
rutinitas["belajar"] += 1                     # mengubah nilai yang sudah ada

print("=== KARTU RUTINITAS HARIAN ===")
for kegiatan, jam in rutinitas.items():
    print(f"{kegiatan.title():10}: {jam} jam")

cari = input("Cari kegiatan: ").lower()
print(f"{cari.title()}: {rutinitas.get(cari, 'belum ada di rutinitas')}")

jam_produktif = rutinitas["belajar"] + rutinitas["olahraga"] + rutinitas["membaca"]
print("Total jam produktif:", jam_produktif)
print("Jumlah kegiatan    :", len(rutinitas))
