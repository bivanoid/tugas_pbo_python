class PengelolaPerpustakaan:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            print("Membuat objek PengelolaPerpustakaan...")
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, nama_perpustakaan):
        if getattr(self, "_initialized", False):
            return

        self.__nama = nama_perpustakaan
        self.__daftar_buku = []
        self._initialized = True

    def tambah_buku(self, judul):
        self.__daftar_buku.append(judul)
        print(f"Buku '{judul}' berhasil ditambahkan")

    def tampilkan_buku(self):
        print("\n=== DAFTAR BUKU PERPUSTAKAAN ===")
        print("Nama Perpustakaan :", self.__nama)

        if len(self.__daftar_buku) == 0:
            print("Belum ada buku")
        else:
            for nomor, buku in enumerate(self.__daftar_buku, start=1):
                print(f"{nomor}. {buku}")


perpus1 = PengelolaPerpustakaan("Perpustakaan Kampus")
perpus2 = PengelolaPerpustakaan("Perpustakaan Daerah")

print("\n=== PENGUJIAN SINGLETON ===")
print("ID Perpus 1 :", id(perpus1))
print("ID Perpus 2 :", id(perpus2))
print("Apakah objek sama?", perpus1 is perpus2)

print("\n=== ADMINISTRASI MENAMBAHKAN BUKU ===")
perpus1.tambah_buku("Python Dasar")
perpus1.tambah_buku("Pemrograman Berorientasi Objek")

print("\n=== ADMINISTRASI MENAMBAHKAN BUKU ===")
perpus2.tambah_buku("Algoritma dan Struktur Data")
perpus2.tampilkan_buku()