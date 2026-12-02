def gecerli_not_al():
    while True:
        try:
            not_degeri = float(input("Sınav notunuzu girin (0-100): "))
            
            # Sayı girildi ama belirlediğimiz aralığın dışındaysa bilerek hata fırlat:
            if not (0 <= not_degeri <= 100):
                raise ValueError("Not 0 ile 100 arasında olmalıdır!")
                
            return not_degeri  # Hem fonksiyonu bitirir hem de döngüden çıkar

        except ValueError as hata:
            print(f"Geçersiz Girdi -> {hata}")

# Kullanımı:
ogrenci_notu = gecerli_not_al()
print(f"Sisteme kaydedilen not: {ogrenci_notu}")