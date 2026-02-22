import tkinter as tk

def butona_bas(deger):
    mevcut = ekran_degisken.get()
    ekran_degisken.set(mevcut + str(deger))

def hesapla():
    try:
        sonuc = eval(ekran_degisken.get())
        ekran_degisken.set(sonuc)
    except:
        ekran_degisken.set("Hata!")

def temizle():
    ekran_degisken.set("")

def sil():
    mevcut = ekran_degisken.get()
    ekran_degisken.set(mevcut[:-1])

def klavye(event):
    tus = event.char
    if tus in "0123456789.":
        butona_bas(tus)
    elif tus in "+-*/%":
        butona_bas(tus)
    elif tus == "\r":
        hesapla()
    elif tus == "\x08":
        sil()
    elif tus.lower() == "c":
        temizle()

# Pencere
pencere = tk.Tk()
pencere.title("Hesap Makinesi")
pencere.configure(bg="#1e1e2e")

# Pencere boyutunu sütun ve satırlara göre otomatik ayarla
pencere.columnconfigure(0, weight=1)  # tek sütun, tüm genişliği al
for i in range(6):  # 1 ekran + 5 buton satırı
    pencere.rowconfigure(i, weight=1)

# Ekran
ekran_degisken = tk.StringVar()
ekran = tk.Entry(pencere, textvariable=ekran_degisken, font=("Arial", 28),
                 justify="right", bd=0, relief="flat",
                 bg="#2e2e3e", fg="white", insertbackground="white")
ekran.grid(row=0, column=0, sticky="nsew", padx=10, pady=10, ipady=15)

# Buton düzeni
butonlar = [
    ["C", "⌫", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["00", "0", ".", "="],
]

def buton_rengi(deger):
    if deger in ["C", "⌫"]:
        return "#ff6b6b", "white"
    elif deger in ["/", "*", "-", "+", "=", "%"]:
        return "#f39c12", "white"
    else:
        return "#2e2e3e", "white"

for satir_idx, satir in enumerate(butonlar):
    frame = tk.Frame(pencere, bg="#1e1e2e")
    frame.grid(row=satir_idx + 1, column=0, sticky="nsew", padx=10, pady=3)

    # Frame içindeki sütunları da otomatik genişlet
    for col_idx in range(len(satir)):
        frame.columnconfigure(col_idx, weight=1)
    frame.rowconfigure(0, weight=1)

    for col_idx, deger in enumerate(satir):
        bg, fg = buton_rengi(deger)
        cmd = (lambda d=deger:
               temizle() if d == "C" else
               sil() if d == "⌫" else
               hesapla() if d == "=" else
               butona_bas(d))
        btn = tk.Button(frame, text=deger, font=("Arial", 18, "bold"),
                        bg=bg, fg=fg, activebackground="#555",
                        relief="flat", bd=0,
                        command=cmd)
        btn.grid(row=0, column=col_idx, sticky="nsew", padx=3)

pencere.bind("<Key>", klavye)

# Başlangıç boyutu (isteğe bağlı, pencereyi büyütünce her şey otomatik uyar)
pencere.geometry("320x480")

pencere.mainloop()