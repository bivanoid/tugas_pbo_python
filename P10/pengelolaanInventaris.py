class PengelolaInventaris:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            print("Membuat objek PengelolaInventaris...")
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, nama_lab):
        if getattr(self, "_initialized", False):
            return

        self.__nama = nama_lab
        self.__daftar_barang = {}
        self._initialized = True

    def tambah_barang(self, nama_barang):
        if nama_barang in self.__daftar_barang:
            print(f"Barang '{nama_barang}' sudah ada")
            return
        self.__daftar_barang[nama_barang] = "Baik"
        print(f"Barang '{nama_barang}' berhasil ditambahkan")

    def tampilkan_barang(self):
        print("\n=== DAFTAR INVENTARIS LABORATORIUM ===")
        print("Nama Laboratorium :", self.__nama)

        if len(self.__daftar_barang) == 0:
            print("Belum ada barang")
        else:
            for nomor, (barang, status) in enumerate(self.__daftar_barang.items(), start=1):
                print(f"{nomor}. {barang} - {status}")

    def ubah_status(self, nama_barang, status):
        if nama_barang not in self.__daftar_barang:
            print(f"Barang '{nama_barang}' tidak ditemukan")
        elif status not in ("Baik", "Rusak", "Diperbaiki"):
            print("Status tidak valid")
        else:
            self.__daftar_barang[nama_barang] = status
            print(f"Status '{nama_barang}' diubah menjadi {status}")

    def cari_barang(self, nama_barang):
        if nama_barang in self.__daftar_barang:
            print(f"'{nama_barang}' ditemukan, status: {self.__daftar_barang[nama_barang]}")
        else:
            print(f"Barang '{nama_barang}' tidak ditemukan")

    def hapus_barang(self, nama_barang):
        if nama_barang in self.__daftar_barang:
            del self.__daftar_barang[nama_barang]
            print(f"Barang '{nama_barang}' berhasil dihapus")
        else:
            print(f"Barang '{nama_barang}' tidak ditemukan")


lab1 = PengelolaInventaris("Laboratorium Komputer")
lab2 = PengelolaInventaris("Laboratorium Jaringan")

print("\n=== PENGUJIAN SINGLETON ===")
print("ID Lab 1 :", id(lab1))
print("ID Lab 2 :", id(lab2))
print("Apakah objek sama?", lab1 is lab2)

print("\n=== ADMINISTRASI MENAMBAHKAN BARANG ===")
lab1.tambah_barang("Komputer")
lab1.tambah_barang("Monitor")
lab1.tambah_barang("Printer")
lab1.tampilkan_barang()

print("\n=== TEKNISI MENGUBAH STATUS ===")
lab2.ubah_status("Monitor", "Rusak")
lab1.tampilkan_barang()

print("\n=== PENGUJIAN FITUR TAMBAHAN ===")
lab2.cari_barang("Monitor")
lab2.hapus_barang("Printer")
lab1.tampilkan_barang()