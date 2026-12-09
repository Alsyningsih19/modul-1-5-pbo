# Class Buku
class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    # Method untuk menampilkan informasi buku
    def info(self):
        return f"Judul: {self.judul}, Penulis: {self.penulis}, Tahun: {self.tahun}"


# List yang berisi 5 objek buku
daftar_buku = [
    Buku("Laskar Pelangi", "Andrea Hirata", 2005),
    Buku("Bumi", "Tere Liye", 2014),
    Buku("Negeri 5 Menara", "Ahmad Fuadi", 2009),
    Buku("Hujan", "Tere Liye", 2016),
    Buku("Filosofi Teras", "Henry Manampiring", 2018)
]


# Fungsi mencari buku berdasarkan penulis
def cari_buku(daftar_buku, nama_penulis):
    hasil = []
    for buku in daftar_buku:
        if buku.penulis.lower() == nama_penulis.lower():
            hasil.append(buku)
    return hasil


if __name__ == "__main__":
    # Menampilkan seluruh daftar buku
    print("=== Daftar Buku ===")
    for buku in daftar_buku:
        print(buku.info())

    # Mencari buku berdasarkan penulis
    print("\n=== Hasil Pencarian Buku ===")
    nama_dicari = "Tere Liye"
    print(f"Mencari buku oleh penulis: {nama_dicari}")
    
    hasil_pencarian = cari_buku(daftar_buku, nama_dicari)
    
    if hasil_pencarian:
        for buku in hasil_pencarian:
            print(buku.info())
    else:
        print("Buku dari penulis tersebut tidak ditemukan.")
