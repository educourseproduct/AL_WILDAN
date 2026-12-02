"""
Project 02 - Kalkulator Jam Produktif
Materi   : Variabel & tipe data - input(), output, type casting int()/float(), operator, f-string
Jalankan : python 02_kalkulator_jam_produktif.py
"""
# Menghitung berapa jam produktif dalam sehari dan persentasenya dari 24 jam

print("=== KALKULATOR JAM PRODUKTIF ===")
nama = input("Nama kamu: ")                                   # string
jam_belajar = float(input("Jam belajar hari ini: "))          # float (boleh 1.5)
jam_olahraga = float(input("Jam olahraga hari ini: "))
jam_tidur = int(input("Jam tidur tadi malam: "))              # int
jam_gadget = float(input("Jam main gadget hari ini: "))

jam_produktif = jam_belajar + jam_olahraga
sisa_waktu = 24 - jam_tidur - jam_produktif - jam_gadget
persen_produktif = jam_produktif / 24 * 100

print(f"\nHalo, {nama}!")
print(f"Jam produktif   : {jam_produktif} jam")
print(f"Jam main gadget : {jam_gadget} jam")
print(f"Sisa waktu lain : {sisa_waktu} jam")
print(f"Persentase hari yang produktif: {persen_produktif:.1f}%")
print("Tipe data jam_tidur:", type(jam_tidur))
print("Tipe data jam_produktif:", type(jam_produktif))
