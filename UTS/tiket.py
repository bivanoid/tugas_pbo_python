class TiketWisata:
	def __init__(self, nama_pengunjung, harga_dasar, kode_tiket):
		self.nama_pengunjung = nama_pengunjung
		self.harga_dasar = harga_dasar
		self.__kode_tiket = kode_tiket

	def tampilkan_info(self):
		print(f"Nama pengunjung: {self.nama_pengunjung}")
		print(f"Harga dasar: {self.harga_dasar}")
		print(f"Kode tiket: {self.tampilkan_tiket()}")

	def tampilkan_tiket(self):
		return self.__kode_tiket

	def kode_baru(self, kode_baru):
		if len(kode_baru) < 5:
			print("Status: Kode gagal dibuat, kode harus lebih dari 5 karakter")
		else:
			self.__kode_tiket = kode_baru
			print("Status: Kode sukses dibuat")

	def hitung_total(self):
		return self.harga_dasar

class TiketReguler(TiketWisata):
	def __init__(self, nama_pengunjung, harga_dasar, kode_tiket, biaya_layanan):
		super().__init__(nama_pengunjung, harga_dasar, kode_tiket)
		self.biaya_layanan = biaya_layanan

	def hitung_total(self):
		return self.harga_dasar + self.biaya_layanan

	def tampilkan_info(self):
		print(f"Tipe tiket: Reguler")
		print(f"Nama pengunjung: {self.nama_pengunjung}")
		print(f"Kode tiket: {self.tampilkan_tiket()}")
		print(f"Harga dasar: {self.harga_dasar}")
		print(f"Biaya layanan: {self.biaya_layanan}")
		print(f"Total bayar: {self.hitung_total()}")

class TiketVIP(TiketWisata):
	def __init__(self, nama_pengunjung, harga_dasar, kode_tiket, fasilitas):
		super().__init__(nama_pengunjung, harga_dasar, kode_tiket)
		self.fasilitas = fasilitas
		self.biaya_layanan = harga_dasar * 30 / 100

	def hitung_total(self):
		return self.harga_dasar + self.biaya_layanan

	def tampilkan_info(self):
		print(f"Tipe tiket: VIP")
		print(f"Nama pengunjung: {self.nama_pengunjung}")
		print(f"Kode tiket: {self.tampilkan_tiket()}")
		print(f"Fasilitas: {self.fasilitas}")
		print(f"Harga dasar: {self.harga_dasar}")
		print(f"Biaya layanan: {self.biaya_layanan}")
		print(f"Total bayar: {self.hitung_total()}")

class TiketPelajar(TiketWisata):
	def __init__(self, nama_pengunjung, harga_dasar, kode_tiket, nomor_pelajar):
		super().__init__(nama_pengunjung, harga_dasar, kode_tiket)
		self.nomor_pelajar = nomor_pelajar
		self.diskon = harga_dasar * 20 / 100

	def hitung_total(self):
		return self.harga_dasar - self.diskon

	def tampilkan_info(self):
		print(f"Tipe tiket: Pelajar")
		print(f"Nama pengunjung: {self.nama_pengunjung}")
		print(f"Kode tiket: {self.tampilkan_tiket()}")
		print(f"Nomor pelajar: {self.nomor_pelajar}")
		print(f"Harga dasar: {self.harga_dasar}")
		print(f"Diskon 20%: {self.diskon}")
		print(f"Total bayar: {self.hitung_total()}")

objekReguler = TiketReguler("Supri", 100000, "REG001", 10000)
objekVIP = TiketVIP("Adit", 100000, "REG002", "Kolam Eksklusif")
objekPelajar = TiketPelajar("Jona", 100000, "REG003", "MHS001")

daftar_tiket = [objekReguler, objekVIP, objekPelajar]
print()

total_pendapatan = 0

for tiket in daftar_tiket:
	tiket.tampilkan_info()
	total = tiket.hitung_total()
	total_pendapatan += total
	print(f"Hasil total pembelian tiket: {total}")
	print()

print(f"Total pendapatan: {total_pendapatan}")
print()
print("Pengujian kode")
print(f"Kode awal: {objekReguler.tampilkan_tiket()}")
objekReguler.kode_baru("REG100")
print(f"Kode baru: {objekReguler.tampilkan_tiket()}")
print()

print(f"Kode awal: {objekReguler.tampilkan_tiket()}")
objekReguler.kode_baru("REG0")
print(f"Kode baru: {objekReguler.tampilkan_tiket()}")
