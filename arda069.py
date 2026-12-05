import math
def coordinate(n):
    n= n.split(" ")
    tup01 = (int(n[0]),int(n[1]))
    return tup01
def calculate(liste):
    distances=list()
    dene = list()
    for i in range(0,len(liste)-2):
        distances.append(math.floor(math.sqrt((abs(liste[i][0]-liste[i+1][0]))**2+(abs(liste[i][1]-liste[i+1][1]))**2))) 
        distances.append(math.floor(math.sqrt((abs(liste[i][0]-liste[i+2][0]))**2+(abs(liste[i][1]-liste[i+2][1]))**2)))
        distances.append(math.floor(math.sqrt((abs(liste[i+1][0]-liste[i+2][0]))**2+(abs(liste[i+1][1]-liste[i+2][1]))**2)))
    print(distances)
    for i in range(len(distances)-1):
        dene.append(abs(distances[i]-distances[i+1]))
        return min(dene.index)
i = int(input())
liste = []
for n in range(i):
    liste.append(coordinate(input()))
sonuc=calculate(liste)
print(sonuc)

                               
        

