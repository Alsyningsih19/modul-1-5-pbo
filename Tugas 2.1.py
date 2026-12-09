# ==========================================
# TUGAS PRAKTIKUM MODUL 2: SISTEM PERPUSTAKAAN
# ==========================================

# 1. Class Buku (Association & Encapsulation)
class Buku:
    def __init__(self, judul, penulis, kode_buku, stok, lokasi_rak):
        self.judul = judul
        self.penulis = penulis
        self.kode_buku = kode_buku
        self._stok = stok
        self.__lokasi_rak = lokasi_rak

    def get_lokasi_rak(self):
        return self.__lokasi_rak

    def set_lokasi_rak(self, lokasi_baru):
        self.__lokasi_rak = lokasi_baru

    def tambah_stok(self, jumlah):
        if jumlah > 0:
            self._stok += jumlah
            print("Stok buku berhasil ditambahkan!")
        else:
            print("Jumlah stok harus lebih dari 0!")

    def kurangi_stok(self, jumlah):
        if 0 < jumlah <= self._stok:
            self._stok -= jumlah
            return True
        print("Stok buku tidak mencukupi!")
        return False

    def info_buku(self):
        print(f"Kode Buku\t: {self.kode_buku}")
        print(f"Judul\t\t: {self.judul}")
        print(f"Penulis\t\t: {self.penulis}")
        print(f"Stok\t\t: {self._stok}")
        print(f"Lokasi Rak\t: {self.__lokasi_rak}")
        print("-" * 40)


# 2. Class Peminjaman
class Peminjaman:
    def __init__(self, kode_buku, tanggal_pinjam):
        self.kode_buku = kode_buku
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = "-"
        self.status = "Dipinjam"

    def info_peminjaman(self):
        print(f"Kode Buku\t: {self.kode_buku}")
        print(f"Tanggal Pinjam\t: {self.tanggal_pinjam}")
        print(f"Tanggal Kembali\t: {self.tanggal_kembali}")
        print(f"Status\t\t: {self.status}")


# 3. Class Anggota (Aggregation)
class Anggota:
    def __init__(self, id_anggota, nama, maks_pinjam=2):
        self.id_anggota = id_anggota
        self.nama = nama
        self._maks_pinjam = maks_pinjam
        self.__status_aktif = True
        self.daftar_peminjaman = []

    def get_status(self):
        return self.__status_aktif

    def set_status(self, status):
        self.__status_aktif = status

    def pinjam_buku(self, buku, tanggal_pinjam):
        if not self.get_status():
            print("Anggota tidak aktif!")
            return None

        pinjaman_aktif = [p for p in self.daftar_peminjaman if p.status == "Dipinjam"]

        if len(pinjaman_aktif) >= self._maks_pinjam:
            print("Batas maksimal peminjaman tercapai!")
            return None

        if buku._stok <= 0:
            print("Stok buku habis!")
            return None

        if buku.kurangi_stok(1):
            peminjaman = Peminjaman(buku.kode_buku, tanggal_pinjam)
            self.daftar_peminjaman.append(peminjaman)
            print(f"Berhasil meminjam: {buku.judul}")
            return peminjaman
        return None

    def kembalikan_buku(self, peminjaman, buku, tanggal_kembali):
        if peminjaman not in self.daftar_peminjaman:
            print("Data peminjaman tidak ditemukan!")
            return

        if peminjaman.status == "Dikembalikan":
            print("Buku sudah dikembalikan!")
            return

        if peminjaman.kode_buku != buku.kode_buku:
            print("Kode buku tidak sesuai!")
            return

        peminjaman.status = "Dikembalikan"
        peminjaman.tanggal_kembali = tanggal_kembali
        buku.tambah_stok(1)
        print(f"Berhasil mengembalikan: {buku.judul}")


# 4. Class Perpustakaan (Composition)
class Perpustakaan:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_buku = []

    def buat_buku(self, judul, penulis, kode, stok, rak):
        buku = Buku(judul, penulis, kode, stok, rak)
        self.daftar_buku.append(buku)
        return buku

    def tampilkan_buku(self):
        for buku in self.daftar_buku:
            buku.info_buku()


# 5. Program Utama / Instansiasi & Demonstrasi
if __name__ == "__main__":
    print("=" * 40)
    print("INFORMASI PERPUSTAKAAN")
    print("=" * 40)
    
    perpustakaan = Perpustakaan("Perpustakaan STITEK Bontang")
    print(f"Nama: {perpustakaan.nama}\n")

    buku1 = perpustakaan.buat_buku("Pemrograman Python", "Budi Raharjo", "BK001", 5, "Rak A1")
    buku2 = perpustakaan.buat_buku("Dasar Basis Data", "Abdul Kadir", "BK002", 3, "Rak A2")
    buku3 = perpustakaan.buat_buku("Algoritma dan Struktur Data", "Rosa", "BK003", 4, "Rak A3")

    anggota1 = Anggota("AG001", "Alsy Ningsih")
    anggota2 = Anggota("AG002", "Budi")

    print("=" * 40)
    print("PROSES PEMINJAMAN BUKU")
    print("=" * 40)
    pinjam1 = anggota1.pinjam_buku(buku1, "25-11-2026")
    pinjam2 = anggota1.pinjam_buku(buku2, "25-11-2026")
    pinjam3 = anggota2.pinjam_buku(buku3, "25-11-2026")

    print("\n" + "=" * 40)
    print("PROSES PENGEMBALIAN BUKU")
    print("=" * 40)
    anggota1.kembalikan_buku(pinjam1, buku1, "26-11-2026")

    print("\n" + "=" * 40)
    print("DAFTAR BUKU & STOK")
    print("=" * 40)
    perpustakaan.tampilkan_buku()

    print("=" * 40)
    print("INFORMASI ANGGOTA")
    print("=" * 40)
    for anggota in [anggota1, anggota2]:
        print(f"ID Anggota\t: {anggota.id_anggota}")
        print(f"Nama\t\t: {anggota.nama}")
        print(f"Status\t\t: {anggota.get_status()}")
        print(f"Maks Pinjam\t: {anggota._maks_pinjam}")
        print("-" * 40)

    print("\n" + "=" * 40)
    print("DAFTAR PEMINJAMAN ANGGOTA")
    print("=" * 40)
    for anggota in [anggota1, anggota2]:
        print(f"\nID Anggota\t: {anggota.id_anggota}")
        print(f"Nama Anggota\t: {anggota.nama}")
        for peminjaman in anggota.daftar_peminjaman:
            peminjaman.info_peminjaman()
        print("-" * 40)