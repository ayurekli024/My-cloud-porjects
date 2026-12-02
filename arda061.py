from tkinter import *
def change():
    if btnCalculate["bg"]=="gray":
        btnCalculate["bg"] = "red"
        window["bg"] = "black"
        lbl1 = Label(window, text="BOM")
        lbl1.grid(padx=75,pady=35)
    else:
        btnCalculate["bg"] = "gray"
        window["bg"] = "white"
window = Tk()
window.title("Bomba")
btnCalculate = Button(window, text="Bilgisayarı Patlat",bg="gray",command=change)
btnCalculate.grid(padx=75,pady=15)
window.mainloop()