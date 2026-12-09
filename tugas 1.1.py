# Program OOP Mahasiswa STITEK Bontang

class Mahasiswa:
    # Class attribute
    universitas = "STITEK Bontang"

    # Constructor
    def __init__(self, nama, nim, jurusan, ipk=0.0):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan
        self.ipk = ipk

    # Method perkenalan diri
    def perkenalan_diri(self):
        print("\n=== DATA MAHASISWA ===")
        print("Nama       :", self.nama)
        print("NIM        :", self.nim)
        print("Jurusan    :", self.jurusan)
        print("IPK        :", self.ipk)
        print("Universitas:", Mahasiswa.universitas)

    # Method update IPK
    def update_ipk(self, ipk_baru):
        if 0.0 <= ipk_baru <= 4.0:
            self.ipk = ipk_baru
            print(f"IPK {self.nama} berhasil diperbarui menjadi {self.ipk}")
        else:
            print("IPK harus berada antara 0.0 sampai 4.0")

    # Method predikat kelulusan
    def predikat_kelulusan(self):
        if self.ipk >= 3.5:
            return "Cum Laude"
        elif self.ipk >= 3.0:
            return "Sangat Memuaskan"
        elif self.ipk >= 2.5:
            return "Memuaskan"
        elif self.ipk >= 2.0:
            return "Lulus"
        else:
            return "Belum Lulus"


# Membuat 3 object mahasiswa
mhs1 = Mahasiswa("Ainun Cahya Sari", "202512033",
                 "Teknik Informatika", 3.75)

mhs2 = Mahasiswa("Budi Santoso", "202512034",
                 "Teknik Informatika", 3.20)

mhs3 = Mahasiswa("Siti Aminah", "202512035",
                 "Teknik Informatika", 2.80)


# Menampilkan data mahasiswa
mhs1.perkenalan_diri()
mhs2.perkenalan_diri()
mhs3.perkenalan_diri()


# Demonstrasi update IPK
print("\n=== UPDATE IPK ===")
mhs1.update_ipk(3.90)
mhs2.update_ipk(3.40)
mhs3.update_ipk(2.90)