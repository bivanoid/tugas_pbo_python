from abc import ABC, abstractmethod


class Kendaraan(ABC):
    def __init__(self, merk: str, tahun: int):
        self.merk = merk
        self.tahun = tahun

    @property
    def jenis(self) -> str:
        return self.__class__.__name__

    @abstractmethod
    def informasi_kendaraan(self) -> str:
        pass


class Mobil(Kendaraan):
    def informasi_kendaraan(self) -> str:
        return "Kendaraan roda empat untuk penumpang."


class Motor(Kendaraan):
    def informasi_kendaraan(self) -> str:
        return "Kendaraan roda dua."


class Bus(Kendaraan):
    def informasi_kendaraan(self) -> str:
        return "Kendaraan untuk mengangkut banyak penumpang."


class Truk(Kendaraan):
    def informasi_kendaraan(self) -> str:
        return "Kendaraan untuk mengangkut barang."


class KendaraanFactory:
    _registry: dict[str, type[Kendaraan]] = {
        "mobil": Mobil,
        "motor": Motor,
        "bus": Bus,
        "truk": Truk,
    }

    @classmethod
    def buat_kendaraan(cls, jenis: str, merk: str, tahun: int) -> Kendaraan:
        key = jenis.strip().lower()
        if key not in cls._registry:
            raise ValueError(f"Jenis kendaraan '{jenis}' tidak tersedia.")
        kendaraan_class = cls._registry[key]
        return kendaraan_class(merk=merk, tahun=tahun)


def main():
    data_pengujian = [
        ("Mobil", "Toyota", 2024),
        ("Motor", "Honda", 2023),
        ("Bus", "Mercedes-Benz", 2022),
        ("Truk", "Mitsubishi", 2021),
    ]

    daftar_kendaraan: list[Kendaraan] = []

    for jenis, merk, tahun in data_pengujian:
        try:
            kendaraan = KendaraanFactory.buat_kendaraan(jenis, merk, tahun)
            daftar_kendaraan.append(kendaraan)
        except ValueError as e:
            print(f"Error: {e}")

    print("=" * 60)
    print("               SISTEM PENGELOLAAN KENDARAAN")
    print("=" * 60)
    print()

    for idx, k in enumerate(daftar_kendaraan, start=1):
        print(f"Data Kendaraan ke-{idx}")
        print(f"Merk      : {k.merk}")
        print(f"Tahun     : {k.tahun}")
        print(f"Jenis     : {k.jenis}")
        print(f"Informasi : {k.informasi_kendaraan()}")
        print("-" * 60)
        print()


if __name__ == "__main__":
    main()