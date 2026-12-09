class Rectangle():
    def __init__(self,en=1,boy=1):
        self.en=en
        self.boy=boy
    def width(self,en):
        self.en=en

    def height(self,boy):
        self.boy=boy

    def getHeight(self):
        return self.boy

    def getWidth(self):
        return self.en

    def area(self):
        return self.en*self.boy

    def perimeter(self):
        return (self.en+self.boy)*2

    def __str__(self):
        return "bu dortgeni bana sat"

def main():
    r1=Rectangle()
    r1.width(5)
    r1.height(10)
    print(r1.area())
    print(r1)

main()
