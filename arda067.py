import random

renkler = ["Kırmızı", "Mavi", "Yeşil", "Sarı", "Mor"]

secilen = random.choice(renkler)       # Örn: "Mavi"
cekilis = random.sample(renkler, 3)    # Örn: ["Mor", "Kırmızı", "Yeşil"] (Tekrarsız 3 renk)

random.shuffle(renkler)                # Listeyi doğrudan karıştırır (None döndürür!)
print(renkler)                         # Örn: ['Yeşil', 'Mor', 'Mavi', 'Sarı', 'Kırmızı']