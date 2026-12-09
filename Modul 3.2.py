# Class Parent
class Bentuk:
    def luas(self):
        return 0


# Class Child Persegi
class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi * self.sisi


# Class Child Lingkaran
class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return 3.14 * self.jari_jari * self.jari_jari


if __name__ == "__main__":
    # Membuat objek
    b = Bentuk()
    p = Persegi(5)
    l = Lingkaran(7)

    # Menampilkan hasil
    print("=== LUAS BENTUK ===")
    print("Luas Bentuk:", b.luas())
    print("Luas Persegi:", p.luas())
    print("Luas Lingkaran:", l.luas())