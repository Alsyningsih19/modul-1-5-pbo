# Class Pelanggan
class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self):
        return f"ID: {self.id_pelanggan}, Nama: {self.nama}, Email: {self.email}"


# Dictionary yang menyimpan objek pelanggan dengan id sebagai key
daftar_pelanggan = {
    "C001": Pelanggan("C001", "Andi", "andi@gmail.com"),
    "C002": Pelanggan("C002", "Budi", "budi@gmail.com"),
    "C003": Pelanggan("C003", "Citra", "citra@gmail.com")
}


# Fungsi menambah pelanggan
def tambah_pelanggan(daftar, pelanggan):
    if pelanggan.id_pelanggan in daftar:
        print("ID pelanggan sudah terdaftar!")
    else:
        daftar[pelanggan.id_pelanggan] = pelanggan
        print("Pelanggan berhasil ditambahkan!")


# Fungsi menghapus pelanggan
def hapus_pelanggan(daftar, id_pelanggan):
    if id_pelanggan in daftar:
        del daftar[id_pelanggan]
        print("Pelanggan berhasil dihapus!")
    else:
        print("Pelanggan tidak ditemukan!")


# Fungsi mencari pelanggan
def cari_pelanggan(daftar, id_pelanggan):
    if id_pelanggan in daftar:
        return daftar[id_pelanggan]
    else:
        return None


# Fungsi menampilkan seluruh pelanggan
def tampilkan_pelanggan(daftar):
    print("\n=== Daftar Seluruh Pelanggan ===")
    for id_pelanggan, pelanggan in daftar.items():
        print(f"{id_pelanggan}: {pelanggan.info()}")


if __name__ == "__main__":
    # Menampilkan data awal
    tampilkan_pelanggan(daftar_pelanggan)

    # Menambahkan pelanggan baru
    print("\n--- Menambah Pelanggan ---")
    pelanggan_baru = Pelanggan("C004", "Dina", "dina@gmail.com")
    tambah_pelanggan(daftar_pelanggan, pelanggan_baru)

    # Mencari pelanggan
    print("\n--- Mencari Pelanggan ---")
    hasil = cari_pelanggan(daftar_pelanggan, "C002")
    if hasil:
        print("Pelanggan ditemukan:", hasil.info())
    else:
        print("Pelanggan tidak ditemukan!")

    # Menghapus pelanggan
    print("\n--- Menghapus Pelanggan ---")
    hapus_pelanggan(daftar_pelanggan, "C003")

    # Menampilkan data setelah perubahan
    tampilkan_pelanggan(daftar_pelanggan)
