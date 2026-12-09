from abc import ABC, abstractmethod

# 2. CUSTOM EXCEPTION
class PoinTidakValidError(Exception):
    pass


# 1. ABSTRACTION: Class Abstract Pengguna
class Pengguna(ABC):
    def __init__(self, nama):
        self.nama = nama

    @abstractmethod
    def akses(self):
        pass


# 3. CLASS MEMBER (Turunan Pengguna)
class Member(Pengguna):
    def __init__(self, nama, poin):
        super().__init__(nama)
        if poin < 0:
            raise PoinTidakValidError("Poin tidak boleh negatif!")
        self.poin = poin

    # Implementasi abstract method
    def akses(self):
        return "Member memiliki akses ke layanan keanggotaan."

    # 2. SPECIAL METHODS
    def __str__(self):
        return f"Member: {self.nama} - Poin: {self.poin}"

    def __add__(self, other):
        return self.poin + other.poin

    def __len__(self):
        return len(self.nama)


if __name__ == "__main__":
    try:
        # Input Member 1
        nama1 = input("Masukkan nama member 1: ").strip()
        if nama1 == "":
            raise ValueError("Nama tidak boleh kosong!")
            
        poin1_str = input("Masukkan poin member 1: ").strip()
        if poin1_str == "":
            raise ValueError("Input poin tidak boleh kosong!")
        poin1 = int(poin1_str)

        # Input Member 2
        nama2 = input("Masukkan nama member 2: ").strip()
        if nama2 == "":
            raise ValueError("Nama tidak boleh kosong!")
            
        poin2_str = input("Masukkan poin member 2: ").strip()
        if poin2_str == "":
            raise ValueError("Input poin tidak boleh kosong!")
        poin2 = int(poin2_str)

        # Membuat dua objek Member
        m1 = Member(nama1, poin1)
        m2 = Member(nama2, poin2)

        # Menampilkan informasi member
        print("\n=== INFORMASI MEMBER ===")
        print(m1)
        print(m2)

        # Menjumlahkan poin
        print("\nTotal poin:", m1 + m2)

        # Menghitung panjang nama
        print("Panjang nama member 1:", len(m1))

        # Menampilkan hak akses
        print("\n=== HAK AKSES ===")
        print(m1.akses())
        print(m2.akses())

    except PoinTidakValidError as e:
        print("Kesalahan poin:", e)
    except ValueError as e:
        print("Kesalahan input:", e)
