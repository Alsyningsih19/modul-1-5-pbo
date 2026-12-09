# Class Parent
class Person:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def info(self):
        return f"Nama: {self.nama}, Umur: {self.umur} tahun"


# Class Child
class Mahasiswa(Person):
    def __init__(self, nama, umur, nim):
        super().__init__(nama, umur)
        self.nim = nim

    def info(self):
        return f"{super().info()}, NIM: {self.nim}"


if __name__ == "__main__":
    # Membuat objek
    p1 = Person("Andi", 20)
    m1 = Mahasiswa("Muhammad Risky", 19, "202512021")

    # Menampilkan informasi
    print("=== DATA PERSON ===")
    print(p1.info())

    print("\n=== DATA MAHASISWA ===")
    print(m1.info())