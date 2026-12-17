class Kendaraan:
    def __init__(self, merk, tahun_prod):
        self.merk = merk
        self.tahun_prod = tahun_prod

    def informasi_kendaraan(self):
            raise NotImplementedError("Method harus diimplementasikan")

    def tampilkan_data(self):
        print("Nama                 :", self.merk)
        print("Tahun Produksi       :", self.tahun_prod)

class Mobil(Kendaraan):
    def informasi_kendaraan(self):
        return "Kendaraan roda empat untuk penumpang."

class Motor(Kendaraan):
    def informasi_kendaraan(self):
        return "Kendaraan roda dua."

class Bus(Kendaraan):
    def informasi_kendaraan(self):
        return "Kendaraan untuk mengangkut banyak penumpang."

class Truk(Kendaraan):
    def informasi_kendaraan(self):
        return "Kendaraan untuk mengangkut barang."
        
class KendaraanFactory:
    daftar_kendaraan = {
        "mobil": Mobil,
        "motor": Motor,
        "bus": Bus,
        "truk": Truk
    }

    @classmethod
    def buat_kendaraan(cls, jenis, merk, tahun_prod):
        jenis = jenis.lower().strip()
        if jenis not in cls.daftar_kendaraan:
            raise ValueError(f"Kategori '{jenis}' tidak ada")
        class_kendaraan = cls.daftar_kendaraan[jenis]
        return class_kendaraan(merk, tahun_prod)

def jalankan_program():
    data_input = [
        ("mobil", "Toyota", "2024"),
        ("motor", "Honda", "2023"),
        ("bus", "Mercedes-Benz", "2022"),
        ("truk", "Mitsubishi", "2021"),
    ]

    print("*" * 55)
    print("DATA KENDARAAN")
    print("*" * 55)

    for nomor, (jenis, merk, tahun_prod) in enumerate(data_input, start=1):
        print(f"\nData Kendaraan ke {nomor}")
        try:
            kendaraan = KendaraanFactory.buat_kendaraan(jenis, merk, tahun_prod)
            kendaraan.tampilkan_data()
            print("Kategori  :", type(kendaraan).__name__)
            print("Informasi :", kendaraan.informasi_kendaraan())
        except ValueError:
            print(f"Kategori '{jenis}' tidak ada")


jalankan_program()