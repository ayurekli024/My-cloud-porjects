
def Selection_Sort(MyList):
    for i in range(len(MyList)-1):
        k = i
        for j in range(i+1,len(MyList)):
            if (MyList[j]<MyList[k]):
                k=j
        if(k !=i):
            temp = MyList[i]
            MyList[i] = MyList[k]
            MyList[k] = temp
    return MyList

list1 = [74, 34, 42, 13, 87, 24, 64, 57]
print(Selection_Sort(list1))
