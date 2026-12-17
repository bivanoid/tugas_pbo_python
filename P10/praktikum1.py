class PengaturanKost():
    _instance = None
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            print("Membuat objek PengaturanKost....")
            cls._instance = super().__new__(cls)

        return cls._instance


    def __init__(self, nama, alamat, harga):
        if not getattr(self, "_initialized", False):
            self.__nama = nama
            self.__alamat = alamat
            self.__harga = harga
            self._initialized = True

    def tampilkan_info(self):
        print("\n=== INFORMASI KOST ===")
        print("Nama Kost :", self.__nama)
        print("Alamat :", self.__alamat)
        print("Harga Sewa :", self.__harga)

    def ubah_harga(self, harga_baru):
        if harga_baru > 0:
            self.__harga = harga_baru
            print("Harga kost berhasil diperbarui")

        else:
            print("Harga tidak valid")

kost1  = PengaturanKost(
    "Kost Melati",
    "Jl. Mawar No. 10",
    750000
)

kost2  = PengaturanKost(
    "Kost Anggrek",
    "Jl. Kenanga No. 9",
    900000
)

print("\n=== PENGUJIAN SINGLETON ===")

print("10 Kost 1:", id(kost1))
print("10 Kost 2:", id(kost2))

print("Apakah objek sama?", kost1 is kost2)

kost1.tampilkan_info()
print("\n=== PENGUJIAN HARGA KOST ===")
kost1.ubah_harga(850000)

kost2.tampilkan_info()
print("\n=== PENGUJIAN HARGA KOST ===")
kost2.ubah_harga(950000)
