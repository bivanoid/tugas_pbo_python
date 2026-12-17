class Kendaraan(object):
    def __init__(self, nama, plat_nomor, kecepatan):
        self.nama = nama
        self.__plat_nomor = plat_nomor
        self.kecepatan_saat_ini = kecepatan

    def get_plat_nomor(self):
        return self.__plat_nomor

    def set_plat_nomor(self, plat_baru):
        if len(plat_baru) >= 3:
            self.__plat_nomor = plat_baru
            print("Nomor plat berhasil diubah")
        else:
            print("Nomor plat tidak valid")

    def kecepatan(self, tambahan):
        self.kecepatan_saat_ini = self.kecepatan_saat_ini + tambahan
        print(f"Kendaraan {self.nama} melaju {self.kecepatan_saat_ini} km/jam")


class Mobil(Kendaraan):
    def __init__(self, nama, plat_nomor, kecepatan, warna, jumlah_pintu):
        super().__init__(nama, plat_nomor, kecepatan)
        self.warna = warna
        self.jumlah_pintu = jumlah_pintu

    def kecepatan(self, tambahan):
        if tambahan < 0:
            print("Tambahan kecepatan tidak boleh negatif")
            return

        self.kecepatan_saat_ini = self.kecepatan_saat_ini + tambahan
        print(f"Mobil {self.nama} melaju {self.kecepatan_saat_ini} km/jam")

    def info_kendaraan(self):
        print(f"Nama mobil   : {self.nama}")
        print(f"Plat nomor   : {self.get_plat_nomor()}")
        print(f"Warna        : {self.warna}")
        print(f"Jumlah pintu : {self.jumlah_pintu}")


class Motor(Kendaraan):
    def __init__(self, nama, plat_nomor, kecepatan, jenis_motor, kapasitas_cc):
        super().__init__(nama, plat_nomor, kecepatan)
        self.jenis_motor = jenis_motor
        self.kapasitas_cc = kapasitas_cc

    def kecepatan(self, tambahan):
        if tambahan < 0:
            print("Tambahan kecepatan tidak boleh negatif")
            return

        self.kecepatan_saat_ini = self.kecepatan_saat_ini + tambahan
        print(f"Motor {self.nama} melaju {self.kecepatan_saat_ini} km/jam")

    def info_kendaraan(self):
        print(f"Nama motor   : {self.nama}")
        print(f"Plat nomor   : {self.get_plat_nomor()}")
        print(f"Jenis motor  : {self.jenis_motor}")
        print(f"Kapasitas CC : {self.kapasitas_cc}")


class Bus(Kendaraan):
    def __init__(self, nama, plat_nomor, kecepatan, jenis_bus, kapasitas_penumpang):
        super().__init__(nama, plat_nomor, kecepatan)
        self.jenis_bus = jenis_bus
        self.kapasitas_penumpang = kapasitas_penumpang

    def kecepatan(self, tambahan):
        if tambahan < 0:
            print("Tambahan kecepatan tidak boleh negatif")
            return

        self.kecepatan_saat_ini = self.kecepatan_saat_ini + tambahan
        print(f"Bus {self.nama} melaju {self.kecepatan_saat_ini} km/jam")

    def info_kendaraan(self):
        print(f"Nama bus            : {self.nama}")
        print(f"Plat nomor          : {self.get_plat_nomor()}")
        print(f"Jenis bus           : {self.jenis_bus}")
        print(f"Kapasitas penumpang : {self.kapasitas_penumpang}")


mobil1 = Mobil("Avanza", "B1234ABC", 60, "Hytam", 4)
motor1 = Motor("Vario", "B5678DEF", 40, "Matic", 150)
bus1 = Bus("Trans Bus", "B9012GHI", 50, "Bus Kota", 40)

print("===== INFORMASI KENDARAAN =====")
mobil1.info_kendaraan()
print()
motor1.info_kendaraan()
print()
bus1.info_kendaraan()

print("\n===== ENCAPSULATION =====")
print("Plat mobil:", mobil1.get_plat_nomor())
mobil1.set_plat_nomor("B9999XYZ")
print("Plat terbaru:", mobil1.get_plat_nomor())

print("\n===== POLYMORPHISM =====")
daftar_kendaraan = [mobil1, motor1, bus1]
tambahan_kecepatan = [20, 30, 10]

for kendaraan, tambahan in zip(daftar_kendaraan, tambahan_kecepatan):
    kendaraan.kecepatan(tambahan)