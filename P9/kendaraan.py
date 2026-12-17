from abc import ABC, abstractmethod

class Kendaraan(ABC):
	def __init__(self, merk, warna, tahun, nomor_seri):
		self.merk = merk
		self.warna = warna
		self.tahun = tahun
		self.__nomor_seri = nomor_seri

	def get_nomor_seri(self):
		return self.__nomor_seri

	def set_nomor_seri(self, nomor_baru):
		self.__nomor_seri = nomor_baru

	def tampilkan_data(self):
		print("Merk Kendaraan: ", self.merk)
		print("Warna Kendaraan: ", self.warna)
		print("Tahun Produksi: ", self.tahun)
		print("Nomor Seri: ", self.get_nomor_seri())

	@abstractmethod
	def bergerak(self):
		pass

class Mobil(Kendaraan):
	def bergerak(self):
		print("Mobil bergerak menggunakan empat roda.")
		
class Motor(Kendaraan):
	def bergerak(self):
		print("Motor bergerak menggunakan dua roda.")
		
class Sepeda(Kendaraan):
	def bergerak(self):
		print("Sepeda bergerak menggunakan empat roda.")

mobil = Mobil("Toyota Avanza", "Hitam", 2024, "MOB001")
motor = Motor("Honda Vario", "Merah", 2023, "MTR001")
sepeda = Sepeda("Polygon", "Biru", 2022, "SPD001")

print("\nDATA MOBIL")
mobil.tampilkan_data()
mobil.bergerak()

print("\nDATA MOTOR")
motor.tampilkan_data()
motor.bergerak()

print("\nDATA SEPEDA")
sepeda.tampilkan_data()
sepeda.bergerak()

print("\nPENGUJIAN ENCAPSULATION")

print("Nomor seri sebelum diubah: ", mobil.get_nomor_seri())
mobil.set_nomor_seri("MBL002")
print("Nomor seri setelah diubah: ", mobil.get_nomor_seri())

print()
daftar_kendaraan = [mobil, motor, sepeda]

for kendaraan in daftar_kendaraan:
	kendaraan.bergerak()
