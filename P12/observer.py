from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, pesan):
        pass

class Subject:
    def __init__(self):
        self._observers = []

    def attach(self, observer):
        if observer not in self._observers:
            self._observers.append(observer)
            print("Observer berhasil ditambahkan")
        else:
            print("Observer tidak terdaftar")

    def detach(self, observer):
        if observer in self._observers:
            self._observers.remove(observer)
            print("Observer berhasil dihapus")
        else:
            print("Observer tidak ditemukan")

    def notify(self, pesan):
        print("\nJumlah penerima", len(self._observers))
        for observer in self._observers.copy():
            observer.update(pesan) 

class Anggota(Observer):
    def __init__(self, nama):
        self.nama = nama
    def update(self, pesan):
        print("\nNOTIFIKASI ANGGOTA")
        print("Nama     : ", self.nama)
        
class Admin(Observer):
    def __init__(self, nama):
        self.nama = nama
    def update(self, pesan):
        print("\nNOTIFIKASI ADMIN")
        print("Nama     : ", self.nama)
        
class Pengurus(Observer):
    def __init__(self, nama):
        self.nama = nama
    def update(self, pesan):
        print("\nNOTIFIKASI Pengurus")
        print("Nama     : ", self.nama)

class KegiatanOrganisasi(Subject):
    def __init__(self):
        super().__init__()
        self._nama_kegiatan = None

    def buat_kegiatan(self, nama):
        if not nama.strip():
            print("Nama kegiatan tidak boleh kosong")
            return

        self._nama_kegiatan = nama

        pesan = f"Kegiatan baru : ", (self._nama_kegiatan)

        print("===========================")
        print("KEGIATAN BARU ")
        print("===========================")
        print("Nama Kegiatan : ", self._nama_kegiatan)

        self.notify(pesan)

    def ubah_kegiatan(self, nama_baru):
        if self._nama_kegiatan is None:
            print("Belum ada kegiatan yang dimuat")
            return
        if not nama_baru.strip():
            print("Nama kegiatan tidak boleh kosong")
            return

        self._nama_kegiatan = nama_baru
        pesan = "Informasi kegiatan diperbarui", (nama_baru)
#ankshaidsa
        kegiatan = KegiatanOrganisasi()

        anggota1 = Anggota('Andi')
        anggota2 = Anggota('Budi')
        anggota3 = Anggota('Citra')

        admin1 = Admin('Administrator')

        pengurus1 = Pengurus('Ketua Organisasi')

        kegiatan.attach(anggota1)
        kegiatan.attach(anggota2)
        kegiatan.attach(anggota3)
        kegiatan.attach(admin1)
        kegiatan.attach(pengurus1)

        kegiatan.buat_kegiatan('Seminar Nasional Teknologi')

        kegiatan.detach(anggota2)

        kegiatan.ubah_kegiatan('Workshop Pemrograman Python')

        anggota4 = Anggota('Dina')

        kegiatan.attach(anggota4)

        kegiatan.ubah_kegiatan('Rapat Evaluasi Organisasi')
        
            