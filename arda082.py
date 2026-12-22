from tkinter import *
window = Tk()
window.title("Topla la")
num1 = StringVar(value=0)
num2 = StringVar(value=0)
num3 = StringVar(value=0)
def topla():
    global num1,num2,num3
    toplam= int(num1.get())+int(num2.get())
    num3.set(str(toplam))
def cikar():
    global num1,num2,num3
    toplam= int(num1.get())-int(num2.get())
    num3.set(str(toplam))
def carp():
    global num1,num2,num3
    toplam= int(num1.get())*int(num2.get())
    num3.set(str(toplam))
def bol():
    try:
        lbl.config(text="Bölme Seçildi")
        global num1,num2,num3
        toplam= int(num1.get())/int(num2.get())
        num3.set(str(toplam))
    except ZeroDivisionError:
        lbl.config(text="DUZGUN SAYI GIR LAN")
        
lbl = Label(window,text="İki sayı giriniz ve işlemi seçiniz.",font=("Arial",24))
ent1 = Entry(window,textvariable=num1)
ent2 = Entry(window,textvariable=num2)
ent3 = Entry(window,textvariable=num3,state="readonly")
btn = Button(window,text="Hesapla",command=topla)
btn1 = Button(window,text="+",command=topla)
btn2= Button(window,text="-",command=cikar)
btn3 = Button(window,text="*",command=carp)
btn4= Button(window,text="/",command=bol)

lbl.grid(padx=5,pady=10,row=0,columnspan=4,column=0)
ent1.grid(padx=10,row=1,column=0,columnspan=2)
ent2.grid(padx=10,row=1,column=2,columnspan=2)
btn1.grid(padx=20,row=2,column=0)
btn2.grid(padx=20,row=2,column=1)
btn3.grid(padx=20,row=2,column=2)
btn4.grid(padx=20,row=2,column=3)
ent3.grid(padx=5,pady=10,row=3,column=0,columnspan=4)

window.mainloop()