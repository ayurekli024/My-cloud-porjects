class Circle:
    def __init__(self, radius):
        self._radius = radius

    def get_radius(self):
        return self._radius

    def set_radius(self, value):
        if value <= 0:
            raise ValueError("Yarıçap pozitif olmalıdır.")
        self._radius = value

    def get_area(self):
        # Parantez kullanmak zorunlu: c.get_area()
        return 3.14 * (self._radius ** 2)

# Kullanımı:
c = Circle(5)
print(c.get_area())    # Çıktı: 78.5 (Parantez şart)

c.set_radius(10)       # Değeri metot çağırarak güncelliyoruz
print(c.get_area())    # Çıktı: 314.0