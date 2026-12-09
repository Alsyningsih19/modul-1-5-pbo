# Custom Exception untuk umur terlalu muda
class UmurTerlaluMudaError(Exception):
    pass


# Custom Exception untuk umur terlalu tua
class UmurTerlaluTuaError(Exception):
    pass


# Custom Exception untuk akun yang tidak diizinkan
class AkunTidakDiizinkanError(Exception):
    pass


# Fungsi validasi umur
def set_umur(umur):
    if umur < 0:
        raise ValueError("Umur tidak boleh negatif!")
    if umur < 5:
        raise UmurTerlaluMudaError("Umur minimal adalah 5 tahun!")
    if umur > 100:
        raise UmurTerlaluTuaError("Umur maksimal adalah 100 tahun!")
    return umur


# Fungsi pendaftaran akun
def daftar_akun(umur):
    if umur < 18:
        raise AkunTidakDiizinkanError(
            "Pendaftaran akun hanya diperbolehkan untuk umur 18 tahun ke atas!"
        )
    return "Akun berhasil didaftarkan."


if __name__ == "__main__":
    while True:
        try:
            u_input = input("Masukkan umur: ").strip()
            if u_input == "":
                raise ValueError("Input tidak boleh kosong!")
            
            u = int(u_input)
            umur = set_umur(u)
        except ValueError as e:
            print("Input salah:", e)
        except UmurTerlaluMudaError as e:
            print(e)
        except UmurTerlaluTuaError as e:
            print(e)
        else:
            print("Umur berhasil disimpan:", umur)
            break

    # Validasi pendaftaran akun
    try:
        print(daftar_akun(umur))
    except AkunTidakDiizinkanError as e:
        print(e)