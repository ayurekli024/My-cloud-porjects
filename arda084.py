from tkinter import *

scores = {
    "Ali": 85,
    "Zeynep": 92,
    "Mehmet": 54,
    "Ayse": 78,
    "Burak": 45,
    "Elif": 95,
    "Can": 60,
    "Deniz": 38
}

student_list = list(scores.keys())


def show_details(event):
    if not lstStudents.curselection():
        return
    selected_name = lstStudents.get(lstStudents.curselection())
    score = scores[selected_name]
    conOFscore.set(str(score))
    if score >= 60:
        conOFstatus.set("Passed")
    else:
        conOFstatus.set("Failed")


def sort_students(event):
    student_list.sort()
    conOFstudents.set(tuple(student_list))


def filter_passed():
    global student_list
    student_list = [name for name, sc in scores.items() if sc >= 60]
    conOFstudents.set(tuple(student_list))
    conOFscore.set("")
    conOFstatus.set("")


def show_all():
    global student_list
    student_list = list(scores.keys())
    conOFstudents.set(tuple(student_list))
    conOFscore.set("")
    conOFstatus.set("")


def add_student():
    global student_list
    name = entName.get().strip()
    try:
        new_score = int(entNewScore.get())
        if not name or not (0 <= new_score <= 100):
            raise ValueError
    except ValueError:
        conOFstatus.set("Invalid Score")
        return

    scores[name] = new_score
    student_list = list(scores.keys())
    conOFstudents.set(tuple(student_list))
    entName.delete(0, END)
    entNewScore.delete(0, END)
    conOFscore.set(str(new_score))
    conOFstatus.set("Passed" if new_score >= 60 else "Failed")


window = Tk()
window.title("Student Score Explorer")

# StringVar tanımları
conOFstudents = StringVar()
conOFscore = StringVar()
conOFstatus = StringVar()

# Sol Taraf: Başlık, Scrollbar ve Listbox
lblStudents = Label(window, text="Students:")
lblStudents.grid(row=0, column=0, sticky=W, padx=(10, 0), pady=(10, 2))

# Scrollbar, Listbox'tan önce tanımlanmalıdır
yscroll = Scrollbar(window, orient=VERTICAL)
yscroll.grid(row=1, column=1, rowspan=4, sticky=NS, padx=(0, 10), pady=5)

lstStudents = Listbox(
    window,
    width=18,
    height=6,
    listvariable=conOFstudents,
    yscrollcommand=yscroll.set
)
lstStudents.grid(row=1, column=0, rowspan=4, sticky=NSEW, padx=(10, 0), pady=5)
conOFstudents.set(tuple(student_list))
yscroll["command"] = lstStudents.yview

# Sağ Taraf: Detay ve Yeni Kayıt Alanları
Label(window, text="Selected Score:").grid(row=1, column=2, sticky=E, padx=5, pady=5)
entScore = Entry(window, textvariable=conOFscore, state="readonly", width=15)
entScore.grid(row=1, column=3, padx=(0, 10), pady=5)

Label(window, text="Status:").grid(row=2, column=2, sticky=E, padx=5, pady=5)
entStatus = Entry(window, textvariable=conOFstatus, state="readonly", width=15)
entStatus.grid(row=2, column=3, padx=(0, 10), pady=5)

Label(window, text="New Name:").grid(row=3, column=2, sticky=E, padx=5, pady=5)
entName = Entry(window, width=15)
entName.grid(row=3, column=3, padx=(0, 10), pady=5)

Label(window, text="New Score:").grid(row=4, column=2, sticky=E, padx=5, pady=5)
entNewScore = Entry(window, width=15)
entNewScore.grid(row=4, column=3, padx=(0, 10), pady=5)

# Alt Satır: Kontrol Butonları
btnPassed = Button(window, text="Show Passed (>=60)", command=filter_passed)
btnPassed.grid(row=5, column=0, padx=(10, 5), pady=10)

btnAll = Button(window, text="Show All", command=show_all)
btnAll.grid(row=5, column=1, columnspan=2, padx=5, pady=10)

btnAdd = Button(window, text="Add / Update", command=add_student)
btnAdd.grid(row=5, column=3, padx=(5, 10), pady=10)

# Olay Bağlama (Event Binding)
lstStudents.bind("<<ListboxSelect>>", show_details)
lblStudents.bind("<Button-1>", sort_students)

window.mainloop()
