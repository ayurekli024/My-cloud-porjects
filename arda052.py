row = 10
for i in range(1,row+1):
    for j in range(1,row+1):
        if (j<i):
            print(" ",end = " ")
        else:
            print(j,end= " ")
    print()
def allSublists(data): 
    sublists = [[]] 
    for length in range(1, len(data) + 1):
        for i in range(0, len(data) - length + 1):
            sublists.append(data[i : i + length]) 
    return sublists 
def main(): 
    data = [1, 2, 3] 
    print("The sublists of data are included in the following list:") 
    print(allSublists(data)) 
main()
    