import numpy as np
a = np.array([[1, 2, 3,6],
              [4, 5, 6,9],
              [543,356,7655,4]])
print(a.shape) #Array'ın dimension'u hakkında bilgi verir
a[1][1] = 12#ilki sütun; ikincisi satırı belirtir
satir_sayisi = len(a)
print(len(a))
print(a.ndim)#Array'ın boyut sayısını belirtir
print(a.size)#Array'deki toplam eleman sayısını verir
