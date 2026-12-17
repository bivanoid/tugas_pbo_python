class PesawatTempur:
    def __init__(self, nama, negara, muatan, kecepatan, no_pesawat):
        self.nama = nama
        self.negara = negara
        self.muatan = muatan
        self.kecepatan = kecepatan

        self.__no_pesawat = no_pesawat

    def get_no_pesawat(self):
        return self.__no_pesawat

    def set_no_pesawat(self, no_baru):
        if len(no_baru) >= 5:
            self.__no_pesawat = no_baru
            print("Nomor Pesawat berhasil diubah")
        else:
            print("Nomor Pesawat tidak valid")

    def tambah_muatan(self, jumlah):
        self.muatan += jumlah
        print(self.nama, "menambah muatan", jumlah, "kg. Total:", self.muatan, "kg")

    def lepas_landas(self):
        print(self.nama, "sedang lepas landas")

    def mendarat(self):
        print(self.nama, "sedang mendarat")


class PesawatFighter(PesawatTempur):
    def __init__(self, nama, negara, muatan, kecepatan, no_pesawat, jumlah_rudal):
        super().__init__(nama, negara, muatan, kecepatan, no_pesawat)
        self.jumlah_rudal = jumlah_rudal

    def tembak_rudal(self):
        if self.jumlah_rudal > 0:
            self.jumlah_rudal -= 1
            print(self.nama, "menembakan rudal. sisa rudal: ", self.jumlah_rudal)
        else:
            print(self.nama, "rudalnya habis loh ya")

    def manuver_tempur(self):
        print(self.nama, "melakukan manuver tempur udara")


class PesawatPembom(PesawatTempur):
    def __init__(self, nama, negara, muatan, kecepatan, no_pesawat, jumlah_bom):
        super().__init__(nama, negara, muatan, kecepatan, no_pesawat)
        self.jumlah_bom = jumlah_bom

    def jatuhkan_bom(self):
        if self.jumlah_bom > 0:
            self.jumlah_bom -= 1
            print(self.nama, "menjatuhkan bom. sisa bom:", self.jumlah_bom)
        else:
            print(self.nama, "bomnya habis wak, kembali ke markas")

    def terbang_rendah(self):
        print(self.nama, "terbang rendah menuju target")


class PesawatIntai(PesawatTempur):
    def __init__(self, nama, negara, muatan, kecepatan, no_pesawat, jangkauan_radar):
        super().__init__(nama, negara, muatan, kecepatan, no_pesawat)
        self.jangkauan_radar = jangkauan_radar

    def pindai_radar(self):
        print(
            self.nama,
            "memindai area dengan radar dengan jangkauan",
            self.jangkauan_radar,
            "km",
        )

    def ambil_foto_udara(self):
        print(self.nama, "mengambil foto dari udara")


fighter1 = PesawatFighter("Rafale F4", "Prancis", 9000, "1.8 Mach", "RFL-001", 6)
bomber1 = PesawatPembom(
    "B-2 Spirit", "Amerika Serikat", 18000, "0.95 Mach", "B2S-777", 4
)
intai1 = PesawatIntai(
    "RQ-4 Global Hawk", "Amerika Serikat", 1360, "0.6 Mach", "GHK-123", 600
)

print("Data Pesawat Fighter:")
print("Nama: ", fighter1.nama)
print("Negara: ", fighter1.negara)
print("Muatan: ", fighter1.muatan, "kg")
print("Kecepatan: ", fighter1.kecepatan)
print("Jumlah Rudal: ", fighter1.jumlah_rudal)

print("\nAkses Nomor Pesawat:")
print("Nomor Pesawat :", fighter1.get_no_pesawat())

print("\nUbah Nomor Pesawat")
fighter1.set_no_pesawat("RFL-999")
print("Nomor Pesawat :", fighter1.get_no_pesawat())
fighter1.set_no_pesawat("12")

print("\nPesawat Fighter:")
fighter1.lepas_landas()
fighter1.manuver_tempur()
fighter1.tembak_rudal()
fighter1.tambah_muatan(100)
fighter1.mendarat()

print("\nPesawat Bomber:")
bomber1.lepas_landas()
bomber1.terbang_rendah()
bomber1.jatuhkan_bom()
bomber1.mendarat()

print("\nPesawat Intai:")
intai1.lepas_landas()
intai1.pindai_radar()
intai1.ambil_foto_udara()
intai1.mendarat()
