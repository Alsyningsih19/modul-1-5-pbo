# ==========================================
# TUGAS PRAKTIKUM MODUL 3: MANAJEMEN KARYAWAN
# ==========================================

# 1. Class Parent: Karyawan
class Karyawan:
    def __init__(self, nama, gaji_pokok):
        self.nama = nama
        self.gaji_pokok = gaji_pokok

    def info_gaji(self):
        return f"Nama: {self.nama}, Gaji Pokok: Rp{self.gaji_pokok:,}"


# 2. Child Class: Manager (Inherits Karyawan)
class Manager(Karyawan):
    def __init__(self, nama, gaji_pokok, tunjangan):
        super().__init__(nama, gaji_pokok)
        self.tunjangan = tunjangan

    def info_gaji(self):
        total = self.gaji_pokok + self.tunjangan
        return f"Manager: {self.nama}, Gaji Pokok: Rp{self.gaji_pokok:,}, Tunjangan: Rp{self.tunjangan:,}, Total Gaji: Rp{total:,}"


# 3. Child Class: Programmer (Inherits Karyawan)
class Programmer(Karyawan):
    def __init__(self, nama, gaji_pokok, bonus):
        super().__init__(nama, gaji_pokok)
        self.bonus = bonus

    def info_gaji(self):
        total = self.gaji_pokok + self.bonus
        return f"Programmer: {self.nama}, Gaji Pokok: Rp{self.gaji_pokok:,}, Bonus: Rp{self.bonus:,}, Total Gaji: Rp{total:,}"


# 4. Composition: Class Departemen
class Departemen:
    def __init__(self, nama_departemen):
        self.nama_departemen = nama_departemen
        self.daftar_karyawan = []

    def tambah_karyawan(self, karyawan):
        self.daftar_karyawan.append(karyawan)

    def tampilkan_karyawan(self):
        print(f"=== DATA KARYAWAN DEPARTEMEN {self.nama_departemen.upper()} ===")
        for karyawan in self.daftar_karyawan:
            print(karyawan.info_gaji())
        print("-" * 50)


# 5. Program Utama / Instansiasi
if __name__ == "__main__":
    # Membuat objek karyawan
    manager1 = Manager("Andi", 8000000, 2000000)
    manager2 = Manager("Budi", 7500000, 1500000)
    programmer1 = Programmer("Citra", 6000000, 1000000)
    programmer2 = Programmer("Deni", 6500000, 1500000)

    # Membuat objek departemen
    departemen = Departemen("Teknologi Informasi")

    # Menambahkan karyawan ke departemen
    departemen.tambah_karyawan(manager1)
    departemen.tambah_karyawan(manager2)
    departemen.tambah_karyawan(programmer1)
    departemen.tambah_karyawan(programmer2)

    # Menampilkan seluruh data karyawan
    departemen.tampilkan_karyawan()