import tkinter as tk
from tkinter import ttk, messagebox


# Class untuk menyimpan data tugas
class Tugas:
    def __init__(self, nama, status="Belum selesai"):
        self.nama = nama
        self.status = status


class AplikasiManajemenTugas:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Manajemen Tugas")
        self.root.geometry("500x450")

        # List of objects untuk menyimpan daftar tugas
        self.daftar_tugas = []

        # Frame Input
        frame_input = tk.Frame(root)
        frame_input.pack(pady=10)

        label_nama = tk.Label(frame_input, text="Nama Tugas:", font=("Arial", 10))
        label_nama.grid(row=0, column=0, padx=5, sticky="w")

        self.entry_nama = tk.Entry(frame_input, width=30, font=("Arial", 10))
        self.entry_nama.grid(row=0, column=1, padx=5)

        # Frame Tombol
        frame_tombol = tk.Frame(root)
        frame_tombol.pack(pady=10)

        btn_tambah = tk.Button(frame_tombol, text="Tambah", width=10, command=self.tambah_tugas)
        btn_tambah.grid(row=0, column=0, padx=5)

        btn_edit = tk.Button(frame_tombol, text="Edit", width=10, command=self.edit_tugas)
        btn_edit.grid(row=0, column=1, padx=5)

        btn_hapus = tk.Button(frame_tombol, text="Hapus", width=10, command=self.hapus_tugas)
        btn_hapus.grid(row=0, column=2, padx=5)

        btn_selesai = tk.Button(frame_tombol, text="Tandai Selesai", width=12, command=self.tandai_selesai)
        btn_selesai.grid(row=0, column=3, padx=5)

        # Frame Tabel (Treeview)
        frame_tabel = tk.Frame(root)
        frame_tabel.pack(fill="both", expand=True, padx=10, pady=10)

        self.tree = ttk.Treeview(frame_tabel, columns=("Nama", "Status"), show="headings")
        self.tree.heading("Nama", text="Nama Tugas")
        self.tree.heading("Status", text="Status")
        self.tree.column("Nama", width=300)
        self.tree.column("Status", width=150)
        self.tree.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(frame_tabel, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        self.tree.bind("<<TreeviewSelect>>", self.pilih_tugas)

    def refresh_tabel(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for index, tugas in enumerate(self.daftar_tugas):
            self.tree.insert("", "end", iid=index, values=(tugas.nama, tugas.status))

    def tambah_tugas(self):
        nama = self.entry_nama.get().strip()
        if nama == "":
            messagebox.showwarning("Peringatan", "Nama tugas tidak boleh kosong!")
            return
        
        tugas_baru = Tugas(nama)
        self.daftar_tugas.append(tugas_baru)
        self.refresh_tabel()
        self.entry_nama.delete(0, tk.END)
        messagebox.showinfo("Sukses", "Tugas berhasil ditambahkan!")

    def pilih_tugas(self, event):
        selected_item = self.tree.selection()
        if selected_item:
            index = int(selected_item[0])
            tugas = self.daftar_tugas[index]
            self.entry_nama.delete(0, tk.END)
            self.entry_nama.insert(0, tugas.nama)

    def edit_tugas(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Peringatan", "Pilih tugas yang ingin diedit!")
            return
        
        index = int(selected_item[0])
        nama_baru = self.entry_nama.get().strip()
        if nama_baru == "":
            messagebox.showwarning("Peringatan", "Nama tugas baru tidak boleh kosong!")
            return

        self.daftar_tugas[index].nama = nama_baru
        self.refresh_tabel()
        self.entry_nama.delete(0, tk.END)
        messagebox.showinfo("Sukses", "Tugas berhasil diedit!")

    def hapus_tugas(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Peringatan", "Pilih tugas yang ingin dihapus!")
            return
        
        index = int(selected_item[0])
        del self.daftar_tugas[index]
        self.refresh_tabel()
        self.entry_nama.delete(0, tk.END)
        messagebox.showinfo("Sukses", "Tugas berhasil dihapus!")

    def tandai_selesai(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Peringatan", "Pilih tugas yang ingin ditandai selesai!")
            return
        
        index = int(selected_item[0])
        self.daftar_tugas[index].status = "Selesai"
        self.refresh_tabel()
        self.entry_nama.delete(0, tk.END)
        messagebox.showinfo("Sukses", "Tugas berhasil ditandai selesai!")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiManajemenTugas(root)
    root.mainloop()
