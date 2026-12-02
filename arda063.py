import turtle
yValues = [10.0,7.4,6.4,5.3,4.4,3.7,2.6]

def main():
    t = turtle.Turtle()
    t.hideturtle()
    drawLine(t,0,0,300,0)
    drawLine(t,0,0,0,175)
    for i in range(6):
        drawLineWithDots(t,40+(40*i),15*yValues[i],40+(40*(i+1)),(15*yValues[i+1]),"blue")
    drawTickMarks(t)
    displayText(t)

def drawLine(t,x1,y1,x2,y2,colorP="black"):
    t.up()
    t.pencolor(colorP)
    t.goto(x1,y1)
    t.down()
    t.goto(x2,y2)

def drawLineWithDots(t,x1,y1,x2,y2,colorP="black"):
    t.pencolor(colorP)
    t.up()
    t.goto(x1,y1)
    t.dot(5)
    t.down()
    t.goto(x2,y2)
    t.dot(5)

def drawTickMarks(t):
    for i in range(1,8):
        drawLine(t,40*i,0,40*i,10)
    drawLine(t,0,15*max(yValues),10,15*max(yValues))
    drawLine(t,0,15*min(yValues),10,15*min(yValues))

def displayText(t):
    t.pencolor("blue")
    t.up()
    t.goto(-3,(15*max(yValues)-10))
    t.write(max(yValues),align="right")
    t.goto(-3,(15*min(yValues)-10))
    t.write(min(yValues),align="right")
    x=40
    for i in range(2000,2013,2):
        t.goto(x,-20)
        t.write(str(i),align="center")
        x+=40

    t.goto(0,-50)
    t.write("Percentage of Collage Freshman Who Smoke")

main()
turtle.done()