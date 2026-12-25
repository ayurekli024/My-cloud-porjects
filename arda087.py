liste = [7,5,3,8,2,6]
print("ilk",liste)
i = 0
while i < len(liste)-1:
    for j in range(len(liste)-1):
        if liste[j+1] < liste[j]:
            temp = liste[j+1]
            liste[j+1] = liste[j]
            liste[j] = temp
    i+=1
    print("ğ",i,liste)
print("Son",liste)