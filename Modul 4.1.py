from abc import ABC, abstractmethod

# 1. Class Abstract Parent
class Bentuk(ABC):
    @abstractmethod
    def luas(self):
        pass

    @abstractmethod
    def keliling(self):
        pass


# 2. Class Lingkaran (Turunan Bentuk)
class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return 3.14 * self.jari_jari * self.jari_jari

    def keliling(self):
        return 2 * 3.14 * self.jari_jari


# 3. Class Persegi Panjang (Turunan Bentuk dengan tambahan atribut warna)
class PersegiPanjang(Bentuk):
    def __init__(self, panjang, lebar, warna):
        self.panjang = panjang
        self.lebar = lebar
        self.warna = warna

    def luas(self):
        return self.panjang * self.lebar

    def keliling(self):
        return 2 * (self.panjang + self.lebar)

    def info(self):
        return f"Persegi Panjang berwarna {self.warna}"


# 4. Class Persegi (Turunan Bentuk)
class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi * self.sisi

    def keliling(self):
        return 4 * self.sisi


if __name__ == "__main__":
    # Instansiasi objek Lingkaran dan Persegi Panjang
    l = Lingkaran(5)
    p = PersegiPanjang(4, 3, "Biru")

    print("=== DATA LINGKARAN ===")
    print(f"Luas Lingkaran: {l.luas():.2f}")
    print(f"Keliling Lingkaran: {l.keliling():.2f}")

    print("\n=== DATA PERSEGI PANJANG ===")
    print(f"Luas Persegi Panjang: {p.luas()}")
    print(f"Keliling Persegi Panjang: {p.keliling()}")
    print(p.info())

    print("\n=== DATA PERSEGI ===")
    # Instansiasi objek Persegi dan menampilkan luas serta kelilingnya
    s = Persegi(5)
    print(f"Luas Persegi: {s.luas()}")
    print(f"Keliling Persegi: {s.keliling()}")
