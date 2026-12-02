import turtle
olm = 0
def koch(t, derinlik, uzunluk):
    # Base Case: Derinlik 0'a indiğinde artık bölme, sadece düz çizgi çiz
    global olm 
    if derinlik == 0:
        t.forward(uzunluk)
        olm +=1
        return

    # Recursive Case: Çizgiyi 3'e böl, 4 parça halinde kendini tekrar çağır

    koch(t, derinlik - 1, uzunluk / 3)  # 1. parça (sol taban)
    t.left(60)
    koch(t, derinlik - 1, uzunluk / 3)  # 2. parça (çıkıntının sol yamacı)
    t.right(120)
    koch(t, derinlik - 1, uzunluk / 3)  # 3. parça (çıkıntının sağ yamacı)
    t.left(60)
    koch(t, derinlik - 1, uzunluk / 3)  # 4. parça (sağ taban)


# --- EKRAN VE ÇİZİM ---
t = turtle.Turtle()

# Şeklin ortalanması için kalemi biraz sola alalım
t.penup()
t.goto(-150, 0)
t.pendown()

koch(t, 2, 300)
print(olm)
turtle.done()