class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __str__(self):
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    # Method __len__ 
    def __len__(self):
        return len(self.nama)

    # Method __eq__ 
    def __eq__(self, other):
        return self.nilai == other.nilai

    def __gt__(self, other):
        return self.nilai > other.nilai

    def __add__(self, other):
        return self.nilai + other.nilai

    def __mul__(self, faktor):
        return self.nilai * faktor


if __name__ == "__main__":
    m1 = Mahasiswa("Pouster", 80)
    m2 = Mahasiswa("Ahmad", 90)
    m3 = Mahasiswa("Budi", 80)

    # Representasi string
    print("=== DATA MAHASISWA ===")
    print(m1)
    print(m2)

    # Perbandingan nilai
    print("\n=== PERBANDINGAN NILAI ===")
    print("Apakah nilai m1 dan m2 sama?", m1 == m2)
    print("Apakah nilai m1 dan m3 sama?", m1 == m3)

    # Menampilkan panjang nama
    print("\n=== PANJANG NAMA ===")
    print("Panjang nama Pouster:", len(m1))

    # Operasi matematika
    print("\n=== OPERASI MATEMATIKA ===")
    print("Total nilai (m1 + m2):", m1 + m2)
    print("Nilai Ahmad x 2 (m2 * 2) =", m2 * 2)

    # Mengurutkan mahasiswa
    list_mahasiswa = [m1, m2, m3]
    hasil_urut = sorted(list_mahasiswa, key=lambda x: x.nilai)
    print("\n=== URUTAN NILAI MAHASISWA ===")
    for mahasiswa in hasil_urut:
        print(mahasiswa)
