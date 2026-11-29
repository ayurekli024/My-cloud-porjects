import random

try:
    num1 = int(input("Enter your balance: "))
    num2 = int(input("Enter number of tour: "))
except ValueError:
    print("olm sayı gircen la")


def spinWheel(num1):
    num3 = random.randint(1,20)
    if num3<11:
        print("Kayip")
        num1 -= 10
    elif num3 < 16:
        print("Kucuk Odul")
        num1 +=15
    elif num3 < 20:
        print("buyuk Odul")
        num1 += 40
    else:
        print("Buyuk Ikramiye")
        num1 +=100
    return num1
i = 0
while num1 > 0 and i < num2:
    num1 = spinWheel(num1)
    print(num1)
    i+=1

