import tkinter as tk
from tkinter import messagebox

# Membuat jendela utama
root = tk.Tk()
root.title("Aplikasi GUI Sederhana")
root.geometry("350x250")


# Fungsi menampilkan nama
def tampilkan_nama():
    nama = entry.get()
    if nama:
        messagebox.showinfo("Informasi", f"Nama Anda: {nama}")
    else:
        messagebox.showwarning("Peringatan", "Nama belum diisi!")


# Fungsi menghapus nama
def hapus_nama():
    entry.delete(0, tk.END)


# Komponen Label
label = tk.Label(
    root,
    text="Masukkan Nama Anda",
    font=("Arial", 12)
)
label.pack(pady=10)

# Komponen Entry
entry = tk.Entry(root, width=30)
entry.pack(pady=10)

# Button Tampilkan
button_tampilkan = tk.Button(
    root,
    text="Tampilkan",
    command=tampilkan_nama
)
button_tampilkan.pack(pady=10)

# Button Hapus
button_hapus = tk.Button(
    root,
    text="Hapus",
    command=hapus_nama
)
button_hapus.pack(pady=10)

# Menjalankan aplikasi
root.mainloop()
