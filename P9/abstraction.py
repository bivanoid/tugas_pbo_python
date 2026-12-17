from abc import ABC, abstractmethod

class MetodePembayaran(ABC):
	@abstractmethod
	def proses_pembayaran(self, jumlah):
		pass

class PembayaranTunai(MetodePembayaran):
	def proses_pembayaran(self, jumlah):
		print("Pembayaran dilakukan secara tunai")
		print("Total pembayaran", jumlah)
		
class PembayaranTransfer(MetodePembayaran):
	def proses_pembayaran(self, jumlah):
		print("Pembayaran dilakukan secara transfer")
		print("Total pembayaran", jumlah)
		
class PembayaranQRIS(MetodePembayaran):
	def proses_pembayaran(self, jumlah):
		print("Pembayaran dilakukan secara QRIS")
		print("Total pembayaran", jumlah)

tunai = PembayaranTunai()
transfer = PembayaranTransfer()
qris = PembayaranQRIS()

tunai.proses_pembayaran(1200000)
print("========================")
transfer.proses_pembayaran(1200000)
print("========================")
qris.proses_pembayaran(1200000)