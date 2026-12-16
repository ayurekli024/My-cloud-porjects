from tkinter import *

window = Tk()
window.title("Kısa Grid Örneği")

# 1. Label ve Entry (Satır 0)
Label(window, text="İsim:").grid(row=0, column=0, padx=5, pady=5, sticky=E)
Entry(window, width=15).grid(row=0, column=1, columnspan=2, padx=5, pady=5, sticky=EW)

# 2. Buton (Satır 1 - 3 sütuna yayılır)
Button(window, text="Gönder").grid(row=1, column=0, columnspan=3, padx=5, pady=5, sticky=EW)

# 3. Listbox ve Scrollbar (Satır 2)
yscroll = Scrollbar(window, orient=VERTICAL)
yscroll.grid(row=2, column=2, padx=(0, 5), pady=5, sticky=NS)

liste = StringVar(value=("Öğe 1", "Öğe 2", "Öğe 3", "Öğe 4", "Öğe 5"))
lst = Listbox(window, height=3, listvariable=liste, yscrollcommand=yscroll.set)
lst.grid(row=2, column=0, columnspan=2, padx=(5, 0), pady=5, sticky=NSEW)

yscroll["command"] = lst.yview

window.mainloop()