from tkinter import *
window = Tk()
window.title("GPA Calculator")
def calculate():
    global not1,not11,not2,not21,not3,not31,not4,not41,not5,not51,not6,not61,not7,not71,not8,not81,not9
    com1007= ((int(not1.get())*40)+(int(not11.get())*60)//100)*7
    com1015= ((int(not2.get())*40)+(int(not21.get())*60)//100)*6
    mth0143= ((int(not3.get())*40)+(int(not31.get())*60)//100)*5
    phy0105= ((int(not4.get())*40)+(int(not41.get())*60)//100)*4
    phy0151= ((int(not5.get())*40)+(int(not51.get())*60)//100)*2
    tur171 = ((int(not6.get())*40)+(int(not61.get())*60)//100)*2
    his103 = ((int(not7.get())*40)+(int(not71.get())*60)//100)*2
    eng101 = ((int(not8.get())*40)+(int(not81.get())*60)//100)*2
    total = (com1007+com1015+mth0143+phy0105+phy0151+tur171+his103+eng101)/100
    letter,score=letterScore(total)
    not9.set(str(score))
    pass
def letterScore(gpa):
    if gpa >= 90:
        return "A",4.00
    elif gpa >= 85:
        return "B1",3.50
    elif gpa >= 80:
        return "B2",3.25
    elif gpa >= 75:
        return "B3",3.00
    elif gpa >= 70:
        return "C1",2.75
    elif gpa >= 65:
        return "C2",2.50
    elif gpa >= 60:
        return "C3",2.00
    elif gpa >= 50:
        return "F1",1.50
    else:
        return "F2",0.00
not1 = StringVar()
not2 = StringVar()
not3 = StringVar()
not4 = StringVar()
not5 = StringVar()
not6 = StringVar()
not7 = StringVar()
not8 = StringVar()
not11 = StringVar()
not21 = StringVar()
not31 = StringVar()
not41 = StringVar()
not51 = StringVar()
not61 = StringVar()
not71 = StringVar()
not81 = StringVar()
not9 = StringVar()
lbl1 = Label(text="COM1007")
lbl2 = Label(text="COM1015")
lbl3 = Label(text="MTH0143")
lbl4 = Label(text="PHY0105")
lbl5 = Label(text="PHY0151")
lbl6 = Label(text="TUR171")
lbl7 = Label(text="HIS103")
lbl8 = Label(text="ENG101")
lbl9 = Label(text="İstenilen Ortalama")
btn = Button(text="Hesapla",command=calculate)
ent1 = Entry(textvariable=not1)
ent2 = Entry(textvariable=not2)
ent3 = Entry(textvariable=not3)
ent4 = Entry(textvariable=not4)
ent5 = Entry(textvariable=not5)
ent6 = Entry(textvariable=not6)
ent7 = Entry(textvariable=not7)
ent8 = Entry(textvariable=not8)
ent11 = Entry(textvariable=not11)
ent21 = Entry(textvariable=not21)
ent31 = Entry(textvariable=not31)
ent41 = Entry(textvariable=not41)
ent51 = Entry(textvariable=not51)
ent61 = Entry(textvariable=not61)
ent71 = Entry(textvariable=not71)
ent81 = Entry(textvariable=not81)
ent9 = Entry(textvariable=not9,state="readonly")
lbl1.grid(padx=5,pady=2,row=0,column=0,columnspan=2)
ent1.grid(padx=20,row=0,column=2)
ent11.grid(padx=20,row=0,column=3)
lbl2.grid(padx=5,pady=2,row=1,column=0,columnspan=2)
ent2.grid(padx=20,row=1,column=2)
ent21.grid(padx=20,row=1,column=3)
lbl3.grid(padx=5,pady=2,row=2,column=0,columnspan=2)
ent3.grid(padx=20,row=2,column=2)
ent31.grid(padx=20,row=2,column=3)
lbl4.grid(padx=5,pady=2,row=3,column=0,columnspan=2)
ent4.grid(padx=20,row=3,column=2)
ent41.grid(padx=20,row=3,column=3)
lbl5.grid(padx=5,pady=2,row=4,column=0,columnspan=2)
ent5.grid(padx=20,row=4,column=2)
ent51.grid(padx=20,row=4,column=3)
lbl6.grid(padx=5,pady=2,row=5,column=0,columnspan=2)
ent6.grid(padx=20,row=5,column=2)
ent61.grid(padx=20,row=5,column=3)
lbl7.grid(padx=5,pady=2,row=6,column=0,columnspan=2)
ent7.grid(padx=20,row=6,column=2)
ent71.grid(padx=20,row=6,column=3)
lbl8.grid(padx=5,pady=2,row=7,column=0,columnspan=2)
ent8.grid(padx=20,row=7,column=2)
ent81.grid(padx=20,row=7,column=3)
btn.grid(pady=2,row=8,columnspan=4)
lbl9.grid(padx=5,pady=2,row=9,column=0,columnspan=2)
ent9.grid(padx=20,row=9,column=2,columnspan=2)
window.mainloop()