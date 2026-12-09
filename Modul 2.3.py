class Mahasiswa:
    def __init__(self, nim, nama, semester, ipk):
        self.nim = nim                  # public
        self.nama = nama                # public
        self._semester = semester       # protected
        self.__ipk = ipk                # private

    # Getter semester
    def get_semester(self):
        return self._semester

    # Setter semester
    def set_semester(self, semester):
        self._semester = semester

    # Getter IPK
    def get_ipk(self):
        return self.__ipk

    # Setter IPK dengan validasi
    def set_ipk(self, ipk):
        if not (0.0 <= ipk <= 4.0):
            raise ValueError("IPK harus antara 0.0 dan 4.0")
        self.__ipk = ipk

    def info(self):
        return f"NIM: {self.nim}\nNama: {self.nama}\nSemester: {self._semester}\nIPK: {self.__ipk}"

if __name__ == "__main__":
    m1 = Mahasiswa("23001", "Budi", 2, 3.50)
    m2 = Mahasiswa("23002", "Siti", 3, 3.75)

    print("=== DATA AWAL ===")
    print(m1.info())
    print()
    print(m2.info())

    # Mengubah data menggunakan setter
    m1.set_semester(4)
    m1.set_ipk(3.80)

    m2.set_semester(5)
    m2.set_ipk(3.90)

    print("\n=== DATA SETELAH DIUBAH ===")
    print(m1.info())
    print()
    print(m2.info())