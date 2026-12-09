import tkinter as tk
from tkinter import messagebox


# Class Konversi Suhu
class KonversiSuhu:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Konversi Suhu")
        self.root.geometry("350x300")

        # Label Judul
        self.label = tk.Label(
            root,
            text="Konversi Celsius ke Fahrenheit",
            font=("Arial", 12)
        )
        self.label.pack(pady=15)

        # Entry input suhu
        self.entry = tk.Entry(
            root,
            width=25,
            font=("Arial", 12)
        )
        self.entry.pack(pady=10)

        # Button konversi
        self.button = tk.Button(
            root,
            text="Konversi",
            command=self.konversi
        )
        self.button.pack(pady=10)

        # Label Hasil (menggunakan self.hasil sesuai modul temanmu)
        self.hasil = tk.Label(
            root,
            text="Hasil: -",
            font=("Arial", 12)
        )
        self.hasil.pack(pady=10)

        # Button Hapus
        self.button_hapus = tk.Button(
            root,
            text="Hapus",
            command=self.hapus
        )
        self.button_hapus.pack(pady=5)

    # Fungsi konversi suhu
    def konversi(self):
        try:
            celsius = self.entry.get()

            if celsius.strip() == "":
                raise ValueError("Input suhu tidak boleh kosong!")

            celsius = float(celsius)
            fahrenheit = (celsius * 9/5) + 32

            self.hasil.config(
                text=f"Hasil: {fahrenheit:.2f} °F"
            )

        except ValueError:
            messagebox.showerror(
                "Input Salah",
                "Masukkan suhu dalam bentuk angka!"
            )

    # Fungsi hapus input dan hasil
    def hapus(self):
        self.entry.delete(0, tk.END)
        self.hasil.config(text="Hasil: -")


if __name__ == "__main__":
    root = tk.Tk()
    app = KonversiSuhu(root)
    root.mainloop()
