from turtle import Turtle

class Paddle(Turtle):
    def __init__(self):
        super().__init__()
        self.shape('square')
        self.penup()
        self.color('white')
        self.goto(x=0, y=-300)

        self.shapesize(1, 5, None)

    def move_left(self):
        x = self.xcor() - 30
        self.setx(x)
    
    def move_right(self):
        x = self.xcor() + 30
        self.setx(x)
