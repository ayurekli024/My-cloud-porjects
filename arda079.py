from tkinter import *

def sehir_ekle():
    # Entry kutusundaki metni alıp listeye ekler
    yeni_sehir = conOfEntry.get().strip()
    if yeni_sehir:
        sehirler.append(yeni_sehir)
        conOfListbox.set(tuple(sehirler))
        conOfEntry.set("") # Giriş kutusunu temizle
        conOfDurum.set(f"{yeni_sehir} eklendi (Toplam: {len(sehirler)})")

# Ana pencere kurulumu
window = Tk()
window.title("Şehir Listesi Yöneticisi")

# --- SATIR 0: Başlık Etiketi (2 sütuna yayılıyor - columnspan) ---
lblBaslik = Label(window, text="Şehir Ekleme ve Listeleme Uygulaması")
lblBaslik.grid(row=0, column=0, columnspan=3, pady=(10, 5))

# --- SATIR 1: Kullanıcı Girişi (Solda Label, sağda Entry - Guideline 1) ---
lblSehir = Label(window, text="Şehir Adı:")
lblSehir.grid(row=1, column=0, padx=(10, 5), pady=5, sticky=E) # Sağa yaslı

conOfEntry = StringVar()
entSehir = Entry(window, width=20, textvariable=conOfEntry)
entSehir.grid(row=1, column=1, columnspan=2, padx=(0, 10), pady=5, sticky=EW) # Yatayda genişler

# --- SATIR 2: Ekle Butonu (Birden fazla sütuna yayılıyor - Guideline 3) ---
btnEkle = Button(window, text="Listeye Ekle", command=sehir_ekle)
btnEkle.grid(row=2, column=0, columnspan=3, padx=10, pady=5, sticky=EW)

# --- SATIR 3: Liste Kutusu Başlığı (Listbox üstünde Label - Guideline 1) ---
lblListe = Label(window, text="Kayıtlı Şehirler:")
lblListe.grid(row=3, column=0, columnspan=3, padx=10, pady=(10, 2), sticky=W) # Sola yaslı

# --- SATIR 4-7: Listbox ve Dikey Scrollbar (Adım 1, 2, 3 ve rowspan kullanımı) ---
# 1. Önce Scrollbar tanımlanır
yscroll = Scrollbar(window, orient=VERTICAL)
yscroll.grid(row=4, column=2, rowspan=4, padx=(0, 10), pady=5, sticky=NS) # Dikeyde tam uzar

# 2. Listbox tanımlanır ve yscrollcommand bağlanır
sehirler = ["Ankara", "İstanbul", "İzmir", "Bursa", "Antalya", "Eskişehir", "Konya"]
conOfListbox = StringVar()
conOfListbox.set(tuple(sehirler))

lstSehirler = Listbox(window, width=25, height=5, listvariable=conOfListbox,
                      yscrollcommand=yscroll.set)
# Scrollbar'a yapışık durması için sticky=NSEW (veya E) ve sağ padding=0 kullanılır
lstSehirler.grid(row=4, column=0, columnspan=2, rowspan=4, padx=(10, 0), pady=5, sticky=NSEW)

# 3. Scrollbar komutu Listbox'a bağlanır
yscroll["command"] = lstSehirler.yview

# --- SATIR 8: Program Çıktısı (ReadOnly Entry - Guideline 2) ---
lblDurum = Label(window, text="Durum:")
lblDurum.grid(row=8, column=0, padx=(10, 5), pady=(5, 10), sticky=E)

conOfDurum = StringVar()
conOfDurum.set("Hazır")
entDurum = Entry(window, state="readonly", textvariable=conOfDurum)
entDurum.grid(row=8, column=1, columnspan=2, padx=(0, 10), pady=(5, 10), sticky=EW)

window.mainloop()