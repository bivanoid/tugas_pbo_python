class Prototype:
    def __init__(self, nama, warna, muatan, kecepatan, gen):
        self.nama = nama
        self.warna = warna
        self.muatan = muatan
        self.kecepatan = kecepatan
        self.gen = gen

    def tambahMuatan(self):
        self.muatan += 100


objek_1 = Prototype("Rafale F4", "Silver", 9000, "1.8 Mach", "4.5")

print("Sebelum ditambahkan")
print(objek_1.muatan)

objek_1.tambahMuatan()

print("Setelah ditambahkan")
print(objek_1.muatan)
