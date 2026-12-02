import turtle
t = turtle.Turtle()
screen = turtle.Screen()
def drawRectangle(en,boy,renk:str="black"):
    t.down()
    t.color(renk)
    t.begin_fill()
    for i in range(2):
        t.forward(en)
        t.left(90)
        t.forward(boy)
        t.left(90)
    t.end_fill()
def main():
    t.write("helal",align="center")
main()
screen.exitonclick()