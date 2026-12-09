# Class Penulis
class Penulis:
    def __init__(self, nama):
        self.nama = nama


# Class Buku (Composition)
class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis  # Objek Penulis di dalam Buku

    def info(self):
        return f"Buku: {self.judul}, Penulis: {self.penulis.nama}"


if __name__ == "__main__":
    # Membuat objek
    penulis = Penulis("Andrea Hirata")
    buku = Buku("Laskar Pelangi", penulis)

    # Menampilkan informasi
    print("=== DATA BUKU ===")
    print("Judul:", buku.judul)
    print("Nama Penulis:", buku.penulis.nama)
    print(buku.info())