# Class Laptop
class Laptop:
    def nyalakan(self):
        return "Laptop berhasil dinyalakan"


# Class Smartphone
class Smartphone:
    def nyalakan(self):
        return "Smartphone berhasil dinyalakan"


# Fungsi Duck Typing
def tes_nyala(obj):
    print(obj.nyalakan())


if __name__ == "__main__":
    # Membuat objek
    l = Laptop()
    s = Smartphone()

    # Duck Typing dalam aksi
    print("=== TES NYALA PERANGKAT ===")
    tes_nyala(l)
    tes_nyala(s)