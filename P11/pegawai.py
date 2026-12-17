class Pegawai:
    def __init__(self, nama, id_pegawai):
        self.nama = nama
        self.id_pegawai = id_pegawai

    def bekerja(self):
        raise NotImplementedError("Method harus diimplementasikan")

    def tampilkan_data(self):
        print("ID Pegawai:", self.id_pegawai)
        print("Nama      :", self.nama)


class Dosen(Pegawai):
    def bekerja(self):
        return f"{self.nama} Sedang Mengajar."

class Staff(Pegawai):
    def bekerja(self):
        return f"{self.nama} Sedang Mengelola Administrasi."

class Mahasiswa(Pegawai):
    def bekerja(self):
        return f"{self.nama} Sedang Mengikuti Kegiatan Akademik."


class PegawaiFactory:
    daftar_pegawai = {
        "dosen": Dosen,
        "staff": Staff,
        "mahasiswa": Mahasiswa,
    }

    @classmethod
    def buat_pegawai(cls, jenis, nama, id_pegawai):
        jenis = jenis.lower().strip()
        if jenis not in cls.daftar_pegawai:
            raise ValueError(f"Kategori '{jenis}' tidak ada")
        class_pegawai = cls.daftar_pegawai[jenis]
        return class_pegawai(nama, id_pegawai)


def jalankan_program():
    data_input = [
        ("dosen", "Andi", "PG001"),
        ("staff", "Budi", "PG002"),
        ("mahasiswa", "Citra", "PG003"),
        ("manajer", "Oki", "PG004"),
    ]

    print("*" * 55)
    print("DATA PEGAWAI ORGANISASI")
    print("*" * 55)

    for nomor, (jenis, nama, id_pegawai) in enumerate(data_input, start=1):
        print(f"\nData Pegawai ke {nomor}")
        try:
            pegawai = PegawaiFactory.buat_pegawai(jenis, nama, id_pegawai)
            pegawai.tampilkan_data()
            print("Kategori  :", type(pegawai).__name__)
            print("Aktivitas : ", pegawai.bekerja())
            pegawai.bekerja()
        except ValueError:
            print(f"Kategori '{jenis}' tidak ada")


jalankan_program()