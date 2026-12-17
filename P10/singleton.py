class Singleton:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)

        return cls._instance

objek1 = Singleton()
objek2 = Singleton()
objek3 = Singleton()

print(objek1 is objek2)
print(objek2 is objek3)
print(objek1 is objek3)

class Mahasiswa:
    def __new__(cls):
        print("1. Objek sedang dibuat")
        return super().__new__(cls)

    def __init__(self):
        print("2. Objek sedang diinisiasikan")

m1 = Mahasiswa()

class Pengaturan:
    def __init__(self, nama):
        self.nama = nama

objek1 = Pengaturan("Aplikasi Kost")
objek2 = Pengaturan("Aplikasi Kost")

print(objek1 is objek2)

