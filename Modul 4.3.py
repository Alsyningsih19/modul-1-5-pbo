if __name__ == "__main__":
    print("=== Operasi Matematika Aman ===")
    print("Pilih operasi:")
    print("1. Pembagian")
    print("2. Perkalian")

    try:
        pilihan = input("Masukkan pilihan (1/2): ").strip()
        if pilihan == "":
            raise ValueError("Input pilihan tidak boleh kosong!")

        x = input("Masukkan angka pertama: ").strip()
        y = input("Masukkan angka kedua: ").strip()

        # Validasi input tidak boleh kosong menggunakan x dan y
        if x == "" or y == "":
            raise ValueError("Input tidak boleh kosong")

        a = float(x)
        b = float(y)

        # Validasi bilangan harus positif
        if a < 0 or b < 0:
            raise ValueError("Hanya angka positif yang diperbolehkan")

        if pilihan == "1":
            if b == 0:
                raise ZeroDivisionError("Penyebut tidak boleh nol pada operasi pembagian!")
            hasil = a / b
        elif pilihan == "2":
            hasil = a * b
        else:
            raise ValueError("Pilihan operasi tidak valid!")

    except ValueError as e:
        print(f"Kesalahan: {e}")
    except ZeroDivisionError as e:
        print(e)
    else:
        print(f"Hasil operasi: {hasil}")
    finally:
        print("Selesai memproses input.")