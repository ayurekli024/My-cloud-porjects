liste = [5,7,3,8,2,6]
print("ilk",liste)
for i in range(1,len(liste)):
    k = i-1
    current= liste[i]
    while k >=0 and liste[k]>current:
        liste[k+1] = liste[k]
        k -=1
    liste[k+1] = current
    print(k,"k",liste)

print("Son",liste)