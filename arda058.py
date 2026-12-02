import turtle
t =turtle.Turtle()
t.hideturtle()
EN,BOY = 450, 300
t.penup()
t.goto(-200,-100)
t.pendown()
def flag_of_Turkish():
    rectangle(EN,BOY)
    t.left(90)
    t.forward(BOY/2)
    t.left(270)
    t.forward(BOY/2)
    t.bk(BOY/16)
    moon(BOY)
    t.fd(BOY/3)
    t.bk(BOY/8)
    t.fd(0.5*(BOY/4))
    t.left(90)
    t.fd(0.6*(BOY/4))
    star(BOY/4)
def star(en:int):
    t.color("white")
    t.begin_fill()
    for i in range(5):
        t.right(144)
        t.forward(en)
    t.end_fill()
    t.bk(en)
    t.fd(en*0.382)
    t.begin_fill()
    for i in range(5):
        t.fd(en*.236)
        t.right(72)
    t.end_fill()
def rectangle(en:int,boy:int,renk:str="red"):
    t.color(renk)
    t.begin_fill()
    for i in range(2):
        t.forward(en)
        t.left(90)
        t.forward(boy)
        t.left(90)
    t.end_fill()
def moon(cap):
    t.color("white")
    t.dot(cap/2)
    t.forward(cap/16)
    t.color("red")
    t.dot((4*cap)/10)

flag_of_Turkish()
turtle.done()
