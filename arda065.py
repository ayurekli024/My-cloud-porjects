import turtle

def agac_ciz(dal_uzunlugu, kalem):
    # 1. BASE CASE (Durma Noktası):
    # Dal 10 birimden kısaysa artık yeni dal çizme, geri dön.
    if dal_uzunlugu < 10:
        return

    # 2. Mevcut dalı ileri doğru çiz
    kalem.forward(dal_uzunlugu)

    # 3. SAĞ DAL İÇİN RECURSION:
    # Sağa 20 derece dön ve dalı 15 birim kısaltarak fonksiyonu tekrar çağır
    kalem.right(20)
    agac_ciz(dal_uzunlugu - 15, kalem)

    # 4. SOL DAL İÇİN RECURSION:
    # Sağdaki tüm alt dallar bitip buraya dönüldüğünde,
    # sola 40 derece dön (20 sağa dönmüştük, merkeze göre 20 sola geçmek için)
    kalem.left(40)
    agac_ciz(dal_uzunlugu - 15, kalem)

    # 5. GERİ ADIM (Backtracking):
    # Açıyı tekrar düzelt ve bir önceki ayrım noktasına geri yürü
    kalem.right(20)
    kalem.backward(dal_uzunlugu)


# --- EKRAN VE KALEM AYARLARI ---
ekran = turtle.Screen()
ekran.bgcolor("black")

tosbaga = turtle.Turtle()
tosbaga.color("lightgreen")
tosbaga.speed(0)        # Çizimi en yüksek hıza al
tosbaga.left(90)        # Kaplumbağayı yukarı doğru çevir
tosbaga.penup()
tosbaga.goto(0, -250)   # Ağacın gövdesi için ekranın altına in
tosbaga.pendown()

# 100 birimlik ana gövde ile çizimi başlat:
agac_ciz(100, tosbaga)

ekran.exitonclick()