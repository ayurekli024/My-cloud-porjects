import turtle
t=turtle.Turtle()
START = (-200,-100)
def rectangle(num1:int,num2:int):
    t.begin_fill()
    for i in range(2):
        t.forward(num1)
        t.left(90)
        t.forward(num2)
        t.left(90)
    t.end_fill()
def graph(liste:list,renkler:tuple):
    t.hideturtle()
    t.penup()
    t.goto(START)
    t.pendown()
    t.forward((len(liste)+1)*20)
    t.goto(START)
    t.left(90)
    t.forward(max(liste)+20)
    t.goto(START)
    t.right(90)
    t.penup()
    t.forward(5)
    t.left(90)
    t.forward(5)
    t.right(90)
    t.pendown()
    for i in range(len(liste)):
        t.color(renkler[i])
        rectangle(20,liste[i])
        t.forward(20)



def main():
    lise = [100,80,120,160,200,60,300]
    colors =("blue","orange","green","pink","black","red","purple")
    t.write("olm böyle bir şey mi var")
    graph(lise,colors)
    circle()
def circle():
    t.dot(100,"black")
    t.dot(95,"white")

main()    
turtle.done()
