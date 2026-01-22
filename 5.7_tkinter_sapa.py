import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo

# init window
window = tk.Tk()
window.configure(bg="white")
window.geometry("300x200")
window.resizable(False, False)
window.title("Sapa")

# variabel
NAMA_DEPAN = tk.StringVar()
NAMA_BELAKANG = tk.StringVar()

# fungsi
def tombol_click():
    pesan = f"Hello {NAMA_DEPAN.get()} {NAMA_BELAKANG.get()}, Have nice day"
    showinfo(title="Hi", message=pesan)

# frame
input_frame = ttk.Frame(window)
input_frame.pack(padx=10, pady=10, fill="x", expand=True)

# label & entry nama depan
nama_depan_label = ttk.Label(input_frame, text="Nama Depan:")
nama_depan_label.pack(fill="x", expand=True)

nama_depan_entry = ttk.Entry(input_frame, textvariable=NAMA_DEPAN)
nama_depan_entry.pack(fill="x", expand=True)

# label & entry nama belakang
nama_belakang_label = ttk.Label(input_frame, text="Nama Belakang:")
nama_belakang_label.pack(fill="x", expand=True)

nama_belakang_entry = ttk.Entry(input_frame, textvariable=NAMA_BELAKANG)
nama_belakang_entry.pack(fill="x", expand=True)

# tombol
tombol = ttk.Button(input_frame, text="Sapa", command=tombol_click)
tombol.pack(fill="x", expand=True, pady=10)

window.mainloop()