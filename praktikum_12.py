import math

# a. Luas persegi panjang
def hitung_luas_persegi_panjang(panjang,lebar):
    return panjang * lebar

# b. Volume persegi panjang
def hitung_volume_persegi_panjang(panjang,lebar,tinggi) :
    return panjang*lebar*tinggi

# c. Luas lingkaran
def hitung_luas_lingkaran(jari_jari) :
    return math.pi * (jari_jari**2)

# d. Volume bola
def hitung_volume_bola(jari_jari) :
    return (4/3)*math.pi*(jari_jari**3)



p = float(input("\nMasukkan Panjang: "))
l = float(input("Masukkan Lebar: "))
t = float(input("Masukkan Tinggi: "))
r = float(input("Masukkan Jari-jari: "))
 
 
print("===Program Menghitung Bangun Datar & Bangun Ruang===")
 
 
 
print(f"a. Luas persegi panjang: {hitung_luas_persegi_panjang(p,l):.2f}")
print(f"b. Volume persegi panjang: {hitung_volume_persegi_panjang(p,l,t):.2f}")
print(f"c. Luas lingkaran: {hitung_luas_lingkaran(r):.2f}")
print(f"d. Volume bola: {hitung_volume_bola(r):.2f}")