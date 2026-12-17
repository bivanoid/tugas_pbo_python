class Pegawai:
    def __init__(self, nama, id_pegawai):
        self.nama = nama
        self.id_pegawai = id_pegawai

    def bekerja(self):
        print("Pegawai sedang bekerja.")

class Dosen(Pegawai):
    def bekerja(self):
        print(f"{self.nama} Sedang Mengajar.")

class Staff(Pegawai):
    def bekerja(self):
        print(f"{self.nama} Sedang Mengelola Administrasi.")

class Mahasiswa(Pegawai):
    def bekerja(self):
        print(f"{self.nama} Sedang Mengikuti Kegiatan Pembelajaran.")
        
class Manager(Pegawai):
    def bekerja(self):
        print(f"{self.nama} Sedang Mengkoordinasikan Tim.")

# pegawai1 = Dosen('Andi', 'PG001')
# pegawai2 = Staff('Sugeng', 'PG002')
# pegawai3 = Mahasiswa('Bakwan', 'PG003')
#
# pegawai1.bekerja()
# pegawai2.bekerja()
# pegawai3.bekerja()
#

class PegawaiFactory:
    def buat_pegawai(self, jenis, nama, id_pegawai):
        if jenis == "dosen":
            return Dosen(nama, id_pegawai)
        elif jenis == "staff":
            return Staff(nama, id_pegawai)
        elif jenis == "mahasiswa":
            return Mahasiswa(nama, id_pegawai)
        elif jenis == "manager":
            return Manager(nama, id_pegawai)
        else:
            raise ValueError("Jenis pegawai tidak dikenal")

factory = PegawaiFactory()

# try:
#     pegawai = factory.buat_pegawai('kepala', 'Bowo', 'PG007')
#     pegawai.bekerja()
# except ValueError as error:
#     print("Terjadi Kesalahan", error)

pegawai1 = factory.buat_pegawai('dosen', 'Putin', 'PG004')
pegawai2 = factory.buat_pegawai('staff', 'Jinping', 'PG005')
pegawai3 = factory.buat_pegawai('mahasiswa', 'JongUn', 'PG006')
pegawai4 = factory.buat_pegawai('manager', 'Bowo', 'PG007')


pegawai1.bekerja()
pegawai2.bekerja()
pegawai3.bekerja()
pegawai4.bekerja()
