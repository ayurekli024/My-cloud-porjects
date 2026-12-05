table_x,table_y = (input().split(" "))
heights = []
liste = []
table_x =int(table_x)
table_y =int(table_y)
for i in range(1,table_y+1):
    liste.append(input().split(" "))
for i in range(0,table_x):
    for j in range(0,table_y):
        heights.append(int(liste[i][j]))
heights = set(heights)
print(len(heights)-1)




    


