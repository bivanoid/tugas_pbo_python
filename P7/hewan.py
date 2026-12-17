class Hewan(object):
    def __init__(self, nama, umur, warna):
        self.nama = nama
        self.umur = umur
        self.warna = warna

    def makan(self):
        print(f"{self.nama} Sedang makan")

    def bersuara(self):
        print(f"{self.nama} Mengeluarkan suara")


class Kucing(Hewan):
    def __init__(self, nama, umur, warna, nomor_chip):
        super().__init__(nama, umur, warna)
        self.__nomor_chip = nomor_chip

    def get_nomor_chip(self):
        return self.__nomor_chip

    def set_nomor_chip(self, nomor_baru):
        if len(nomor_baru) >= 3:
            self.__nomor_chip = nomor_baru
            print("Nomor chip berhasil diubah")
        else:
            print("Nomor chip tidak valid")
bersuara
    def bersuara(self):
        print(f"{self.nama} Mengatakan: meong")

    def mencakar(self):
        print(f"{self.nama} Sedang mencakar")


class Anjing(Hewan):
    def __init__(self, nama, umur, warna, ras):
        super().__init__(nama, umur, warna)
        self.ras = ras

    def bersuara(self):
        print(f"{self.nama} Mengatakan: guk guk")

    def berlari(self):
        print(f"{self.nama} Sedang berlari")


class Burung(Hewan):
    def __init__(self, nama, umur, warna, jenis_sayap):
        super().__init__(nama, umur, warna)
        self.jenis_sayap = jenis_sayap

    def bersuara(self):
        print(f"{self.nama} Berkicau: cit cuit")

    def terbang(self):
        print(f"{self.nama} Sdang terbang")


kucing1 = Kucing("Milo", 2, "Putih", "CHP001")
anjing1 = Anjing("Bruno", 3, "Coklat", "Golden Retriever")
burung1 = Burung("Rio", 1, "Hijau", "Sayap Panjang")

print(f"Nama kucing: {kucing1.nama}")
print(f"Umur kucing: {kucing1.umur}")
print(f"Warna kucing: {kucing1.warna}")
print(f"Nomor chip: {kucing1.get_nomor_chip()}")

kucing1.set_nomor_chip("CHP999")
print(f"Nomor chip terbaru: {kucing1.get_nomor_chip()}")

daftar_hewan = [kucing1, anjing1, burung1]

for hewan in daftar_hewan:
    hewan.bersuara()

for hewan in daftar_hewan:
    hewan.makan()

kucing1.mencakar()
anjing1.berlari()
burung1.terbang()
