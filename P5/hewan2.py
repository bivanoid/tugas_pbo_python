class Hewan:
    def __init__(self, nama, umur, berat):
        self.nama = nama
        self.umur = umur
        self.berat = berat

    def makan(self):
        print(self.nama, "sedang makan")

    def tidur(self):
        print(self.nama, "sedang tidur")

    def bergerak(self):
        print(self.nama, "sedang bergera'")


class Kucing(Hewan):
    def __init__(self, nama, umur, berat, warna):
        super().__init__(self, nama, umur, berat)
        self.warna = warna

    def mengeong(self):
        print(self.nama, "mengatakan meong")

    def mencakar(self):
        print(self.nama, "sedang mencakar")


class Anjing(Hewan):
    def __init__(self, nama, umur, berat, ras):
        super().__init__(self, nama, umur, berat)
        self.ras = ras

    def menggonggong(self):
        print(self.nama, "mengatakan gok gok")

    def berlari(self):
        print(self.nama, "sedang berlari")


class Burung(Hewan):
    def __init__(self, nama, umur, berat, jenis):
        super().__init__(self, nama, umur, berat)
        self.jenis = jenis

    def berkicau(self):
        print(self.nama, "sedang berkicau")

    def terbang(self):
        print(self.nama, "sedang terbang")


hewan_1 = Hewan("Hewan Umum", 5, 10)

print("Nama: ", hewan_1.nama)
print("Umur: ", hewan_1.umur, "tahun")
print("Berat: ", hewan_1.berat, "kg")

hewan_1.makan()
hewan_1.tidur()
hewan_1.bergerak()

print()

kucing_1 = Hewan("Mimaw", 2, 4, "Oren")

print("Nama: ", kucing_1.nama)
print("Umur: ", kucing_1.umur, "tahun")
print("Berat: ", kucing_1.berat, "kg")
print("Warna: ", kucing_1.warna)

kucing_1.makan()
kucing_1.mengeong()
kucing_1.mencakar()

print()

anjing_1 = Hewan("Bruno", 3, 8, "Bulldog")

print("Nama: ", anjing_1.nama)
print("Umur: ", anjing_1.umur, "tahun")
print("Berat: ", anjing_1.berat, "kg")
print("Ras: ", anjing_1.ras)

anjing_1.makan()
anjing_1.menggonggong()
anjing_1.berlari()

print()

burung_1 = Hewan("Beo", 1, 500, "Kenari")

print("Nama: ", burung_1.nama)
print("Umur: ", burung_1.umur, "tahun")
print("Berat: ", burung_1.berat, "gram")
print("Jenis: ", burung_1.jenis)

burung_1.makan()
burung_1.berkicau()
burung_1.terbang()

print()
