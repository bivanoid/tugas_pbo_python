class Pembayaran(object):
    def __init__(self, nama_pelanggan, total_belanja):
        self.nama_pelanggan = nama_pelanggan
        self.total_belanja = total_belanja

    def proses_pembayaran(self):
        print("Memproses pembayaran pelanggan")


class Tunai(Pembayaran):
    def __init__(self, nama_pelanggan, total_belanja, uang_dibayar, kasir):
        super().__init__(nama_pelanggan, total_belanja)
        self.uang_dibayar = uang_dibayar
        self.kasir = kasir

    def proses_pembayaran(self):
        if self.uang_dibayar >= self.total_belanja:
            kembalian = self.uang_dibayar - self.total_belanja

            print(f"Pembayaran tunai berhasil: Rp.{self.total_belanja}")
            print(f"Uang kembalian: Rp.{kembalian}")
            print(f"Dilayani oleh Kasir: {self.kasir}")
        else:
            print("Pembayaran gagal, uang yang dibayarkan kurang")


class TransferBank(Pembayaran):
    def __init__(self, nama_pelanggan, total_belanja, nomor_rekening, nama_bank):
        super().__init__(nama_pelanggan, total_belanja)
        self.__nomor_rekening = nomor_rekening
        self.nama_bank = nama_bank

    def get_nomor_rekening(self):
        return self.__nomor_rekening

    def proses_pembayaran(self):
        print(f"Pembayaran transfer bank berhasil: Rp.{self.total_belanja}")
        print(f"Bank: {self.nama_bank}")
        print(f"Nomor rekening: {self.__nomor_rekening}")


class Ewallet(Pembayaran):
    def __init__(self, nama_pelanggan, total_belanja, nama_dompet, saldo):
        super().__init__(nama_pelanggan, total_belanja)
        self.nama_dompet = nama_dompet
        self.__saldo = saldo

    def get_saldo(self):
        return self.__saldo

    def set_saldo(self, saldo_baru):
        if saldo_baru >= 0:
            self.__saldo = saldo_baru
        else:
            print("Saldo tidak boleh negatif")

    def proses_pembayaran(self):
        if self.get_saldo() >= self.total_belanja:
            saldo_baru = self.get_saldo() - self.total_belanja
            self.set_saldo(saldo_baru)
            print(f"Pembayaran {self.nama_dompet} berhasil")
            print(f"Total belanja: Rp.{self.total_belanja}")
            print(f"Sisa saldo: Rp.{self.get_saldo()}")
        else:
            print("Pembayaran gagal, saldo e-wallet tidak mencukupi")


class Barang:
    def __init__(self, nama_barang, harga):
        self.nama_barang = nama_barang
        self.harga = harga

    def __add__(self, barang_lain):
        return self.harga + barang_lain.harga


barang1 = Barang("Buku", 25000)
barang2 = Barang("Pulpen", 5000)

total1 = barang1 + barang2
print("Total belanja: ", total1)

tunai = Tunai("Andi", total1, 50000, "Siti")
transfer = TransferBank("Budi", total1, "12345678", "BCA")
ewallet = Ewallet("Citra", 30000, "OVO", 50000)

daftar_pembayaran = [tunai, transfer, ewallet]

for pembayaran in daftar_pembayaran:
    print(f"\nPelanggan: {pembayaran.nama_pelanggan}")
    pembayaran.proses_pembayaran()