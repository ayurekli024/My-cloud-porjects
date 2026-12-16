from tkinter import *

def convert(event):
    conOFlblResult.set(conOFentName.get().upper())
window = Tk()
window.title("reshit")
conOFentName = StringVar()
entName = Entry(window,textvariable=conOFentName)
entName.grid(padx=100,pady=15)
entName.bind("<Return>",convert)
conOFlblResult = StringVar()
lblResult = Label(window, textvariable=conOFlblResult)
lblResult.grid(row=1, column=0, pady=(0, 15))
window.mainloop()