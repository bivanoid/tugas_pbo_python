class Produsen:
    def __init__(self, perusahaan, asal):
        self.perusahaan = perusahaan
        self.asal = asal

    def displayPerusahaan(self):
        print(f"Nama perusahaan: {self.perusahaan}")
        print(f"Asal negara: {self.asal}")


class Type:
    def __init__(self, type, gen):
        self.type = type
        self.gen = gen

    def displayType(self):
        print(f"Jenis: {self.type}")
        print(f"Generasi: {self.gen}")


class Pembeli(Produsen, Type):
    def __init__(self, perusahaan, asal, type, gen, negara, jumlah):
        Produsen.__init__(self, perusahaan, asal)
        Type.__init__(self, type, gen)

        self.negara = negara
        self.jumlah = jumlah

    def displayPembeli(self):
        self.displayPerusahaan()
        self.displayType()

        print(f"Negara pembeli: {self.negara}")
        print(f"Jumlah pembelian: {self.jumlah}")

pembeli1 = Pembeli(
    "Lockheed Martin",
    "United States of America",
    "F-35",
    "Gen-5",
    "Poland",
    35
)

pembeli1.displayPembeli()