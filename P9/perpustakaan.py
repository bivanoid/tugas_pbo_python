# mengimport abstraction
from abc import ABC, abstractmethod

class Buku(ABC):
	def __init__(self, judul_buku, nama_penulis, tahun_terbit, kode_buku):
		self.judul_buku = judul_buku
		self.nama_penulis = nama_penulis
		self.tahun_terbit = tahun_terbit
		self.__kode_buku = kode_buku # encapsulation

	# getter
	def get_kode_buku(self):
		return self.__kode_buku

	# setter
	def set_kode_buku(self, kode_baru):
		self.__kode_buku = kode_baru

	# fungsi untuk menampilkan data
	def tampilkan_data(self):
		print("Judul Buku: ", self.judul_buku)
		print("Nama Penulis: ", self.nama_penulis)
		print("Tahun Terbit: ", self.tahun_terbit)
		print("Kode Buku: ", self.get_kode_buku())

	# method abstraction
	@abstractmethod
	def tampilkan_jenis(self):
		pass

# kelas turunan 1 (inheritance)
class BukuFiksi(Buku):
	def tampilkan_jenis(self):
		print("Jenis buku adalah: Buku Fiksi")

# kelas turunan 2 (inheritance)
class BukuNonFiksi(Buku):
	def tampilkan_jenis(self):
		print("Jenis buku adalah: Buku Non-Fiksi")

# membuat objek
buku1 = BukuFiksi("Laskar Pelangi", "Andrea Hirata", 2005, "FKS001")
buku2 = BukuNonFiksi("Atomic Habits", "James Clear", 2018, "NFK001")

# polymorphism
print("\nDATA BUKU 1")
buku1.tampilkan_data()
buku1.tampilkan_jenis() 

# polymorphism
print("\nDATA BUKU 2")
buku2.tampilkan_data()
buku2.tampilkan_jenis()

# mengubah nilai kode buku
print("\nPENGUJIAN ENCAPSULATION")

print("Kode buku sebelum diubah: ", buku1.get_kode_buku())
buku1.set_kode_buku("FKS002")
print("Kode buku setelah diubah: ", buku1.get_kode_buku())

print()
# array / list
daftar_buku = [buku1, buku2]

# melakukan looping / perulangan
for buku_buku in daftar_buku:
	buku_buku.tampilkan_jenis()
