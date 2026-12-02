print("===Program 12.1 Pengenalan Fungsi===")

# ---Membuat Fungsi---

def hello_world():
    # menampilkan hello world
    print("Hello World")
    print("Kepada Fauzan Zain")
    print("Dan Juga Kepada Faza Biri Biri")
    
hello_world()

print("===Program 12.2 Fungsi Dengan Argumen===")

# def nama_fungsi ():
#     Badan Fungsi
#     Return (opsional)

def hello_world(nama):
    # Fungsi hello world menerima
    print(f"Selamat Datang di Dunia, {nama}")
    
hello_world("ucup")

def tambah(angka1, angka2):
    # fungsi tambah
    hasil = angka1 + angka2
    print(f"{angka1} + {angka2} = {hasil}")
    
tambah(1,8)

def say_hi (list_peserta):
    # fungsi say hi
    data_peserta = list_peserta.copy()
    for peserta in data_peserta:
        print(f"Selamat datang {peserta}")
        
kumpulan_mahasiswa = ["Budi","Tono","Joko"]

say_hi (kumpulan_mahasiswa)

print("===Program 12.3 Fungsi Dengan Return===")
# template fungsi kembalian

# def nama_fungsi(argumen):
#     badan fungsi 
#     return output

# fungsi kuadrat

def kuadrat (input__angka):
    output_kuadrat = input__angka ** 2
    return output_kuadrat

y = kuadrat (5)
print(y)

print(kuadrat(6))

z = 10 + kuadrat(7)
print(z)

def fungsi_tambah(angka1,angka2):
    # fungsi return dengan multi input
    return angka1 + angka2

a = fungsi_tambah(10,8)
print(a)

def operasi_matematika(angka1,angka2):
    tambah = angka1 + angka2
    kurang = angka1 - angka2
    kali = angka1 * angka2
    bagi = angka1 / angka2
    
    return tambah,kurang,kali,bagi

k,l,m,n = operasi_matematika(9,5)

print(f"Hasil tambah= {k}")
print(f"Hasil kurang= {l}")
print(f"Hasil kali= {m}")
print(f"Hasil bagi= {n}")

print("===Program 12.4 Default Argumen Fungsi===")

# Defult argument

# def fungsi(argumen):
# def fungsi(argumen = nilai default):

# contoh 1
def say_hello(nama = "ojul") :
    print(f"Hello {nama}")
    
say_hello("Ucup")
say_hello()

# contoh 2
def sapa_dia(nama, pesan = "apa kabar ?"):
    # fungsi dengan satu input biasa, dan satu default argumen
    print(f"hai {nama}, {pesan}")
    
sapa_dia("Nanda","Selamat pagi")
sapa_dia("Budi")

# contoh 3
def hitung_pangkat(angka,pangkat) :
    hasil = angka**pangkat
    return hasil

print(hitung_pangkat(2,4))

hasil = hitung_pangkat(pangkat=3, angka=5)
print(hasil)

# contoh 4
def faktorial(input_1=1, input_2=2, input_3=3, input_4=4)  :
    hasil = input_1*input_2*input_3*input_4
    return hasil

print(faktorial())
print(faktorial(input_3=10))