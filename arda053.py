import turtle
t = turtle.Turtle()
def karos(x= -60,y = -60):
    t.pendown()
    t.hideturtle()
    t.penup()
    t.pendown()
    t.forward(115)
    t.left(90)
    t.forward(115)
    t.penup()
    t.forward(5)
    t.pendown()
    t.left(180)
    for i in range(0,16,1):
        t.forward(i)
        t.right(90)
        t.forward(15 - i)
        t.left(90)
def rectangle(num1=100,num2=100):
    t.pendown()
    t.forward(num1)
    t.left(90)
    t.forward(num2)
    t.left(90)
    t.forward(num1)
    t.left(90)
    t.forward(num2)
    t.left(90)
def triangle(num1=100, num2 = 60):
    t.pendown()
    num2 = 90-num2
    x,y = t.pos()
    t.forward(num1/2)
    t.left(num2+90)
    numx,numy = t.pos()
    while int(numx) != int(x):
        t.forward(1)
        numx,numy = t.pos()
    t.left(180-(num2*2))
    while int(numy) != int(y):
        t.forward(1)
        numx,numy = t.pos()
    t.left(num2+90)
    t.forward(num1/2)
def main():
    t.hideturtle()
    t.penup()
    t.goto(-250,0)
    triangle()
    t.penup()
    t.goto(-150,0)
    rectangle()
    t.penup()
    t.goto(50,0)
    karos()
    
    
    

    turtle.done()
main()

