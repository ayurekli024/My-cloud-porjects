liste = [4,3,1,7]


def divider(liste:list):
    list1 = list()
    list2 = list()
    if len(liste) > 1:
        list1 = liste[:len(liste)//2]
        divider(list1)
        list2 = liste[len(liste)//2:]
        merge(list1,list2)

def merge(list3:list,list4:list):
    print("merge geldi:",list3,list4)
    if list3[0] > list4[0]:
        liste = [list4[0],list3[0]]
        print("oba:",liste)
        return liste
    else:
        liste = [list3[0],list4[0]]
        print("obaa",liste)
        return liste


print(divider(liste))
