# ==========================================
# MODUL 2 - LANGKAH 4: RELASI ANTAR CLASS
# ==========================================

class Nilai:
    def __init__(self, kode_mk: str, skor: float):
        self.kode_mk = kode_mk
        self.skor = skor


class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        self.daftar_nilai = []  # Agregasi: Nilai dapat berdiri sendiri

    def tambah_nilai(self, nilai):
        self.daftar_nilai.append(nilai)

    def rata_rata(self):
        if not self.daftar_nilai:
            return 0.0
        return sum(n.skor for n in self.daftar_nilai) / len(self.daftar_nilai)


class MataKuliah:
    def __init__(self, kode: str, nama: str):
        self.kode = kode
        self.nama = nama


class ProgramStudi:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_matakuliah = []  # Agregasi

    def tambah_matakuliah(self, mk: MataKuliah):
        self.daftar_matakuliah.append(mk)


# Relasi Composition
class Universitas:
    def __init__(self, nama):
        self.nama = nama
        self.programs = []

    def buat_program(self, nama_prodi):
        prodi = ProgramStudi(nama_prodi)
        self.programs.append(prodi)
        return prodi


def report_program(prodi: ProgramStudi, semua_mahasiswa: list[Mahasiswa]):
    print(f"\n=== LAPORAN PROGRAM STUDI ===")
    print("Program Studi:", prodi.nama)
    kode_mk = [mk.kode for mk in prodi.daftar_matakuliah]
    print("Mata Kuliah:", ", ".join(kode_mk) if kode_mk else "-")
    print("Mahasiswa dan rata-rata nilai:")
    for m in semua_mahasiswa:
        relevan = [n for n in m.daftar_nilai if n.kode_mk in kode_mk]
        if relevan:
            rata = sum(n.skor for n in relevan) / len(relevan)
            print(f"  {m.nim} - {m.nama}: {round(rata, 2)}")


if __name__ == "__main__":
    # Inisialisasi Universitas
    uni = Universitas("Universitas STITEK")
    
    # a. Buat 3 Program Studi (1 bawaan + 2 baru)
    prodi1 = uni.buat_program("Teknik Informatika")
    prodi2 = uni.buat_program("Sistem Informasi")
    prodi3 = uni.buat_program("Manajemen")

    # b. Buat Mata Kuliah (minimal 2 per Prodi)
    mk1 = MataKuliah("TI101", "Pemrograman Dasar")
    mk2 = MataKuliah("TI102", "Struktur Data")
    prodi1.tambah_matakuliah(mk1)
    prodi1.tambah_matakuliah(mk2)

    mk3 = MataKuliah("SI101", "Analisis Sistem")
    mk4 = MataKuliah("SI102", "Basis Data")
    prodi2.tambah_matakuliah(mk3)
    prodi2.tambah_matakuliah(mk4)

    mk5 = MataKuliah("MN101", "Manajemen Umum")
    mk6 = MataKuliah("MN102", "Akuntansi")
    prodi3.tambah_matakuliah(mk5)
    prodi3.tambah_matakuliah(mk6)

    # c. Buat 3 Mahasiswa & tambahkan Nilai
    m1 = Mahasiswa("23001", "Budi")
    m2 = Mahasiswa("23002", "Siti")
    m3 = Mahasiswa("23003", "Andi")

    m1.tambah_nilai(Nilai("TI101", 85))
    m1.tambah_nilai(Nilai("TI102", 90))
    m1.tambah_nilai(Nilai("SI101", 88))

    m2.tambah_nilai(Nilai("SI101", 88))
    m2.tambah_nilai(Nilai("SI102", 92))
    m2.tambah_nilai(Nilai("MN101", 85))

    m3.tambah_nilai(Nilai("TI101", 79))
    m3.tambah_nilai(Nilai("MN101", 90))
    m3.tambah_nilai(Nilai("MN102", 87))

    # d. Tampilkan daftar mata kuliah dari setiap Program Studi
    print("=== DAFTAR PROGRAM STUDI ===")
    for prodi in uni.programs:
        print(f"\nProgram Studi: {prodi.nama}")
        for mk in prodi.daftar_matakuliah:
            print(f"- {mk.kode} {mk.nama}")

    # e & f. Tampilkan daftar nilai dan rata-rata setiap mahasiswa
    print("\n=== DAFTAR NILAI MAHASISWA ===")
    semua_mahasiswa = [m1, m2, m3]
    for m in semua_mahasiswa:
        print(f"\nNIM: {m.nim}\nNama: {m.nama}")
        for nilai in m.daftar_nilai:
            print(f"  {nilai.kode_mk} : {nilai.skor}")
        print("Rata-rata:", round(m.rata_rata(), 2))

    # g. Panggil fungsi report_program untuk setiap Program Studi
    for prodi in uni.programs:
        report_program(prodi, semua_mahasiswa)