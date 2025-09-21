from turtle import Turtle
class Ball(Turtle):
    def __init__(self):
        super().__init__()

        self.shape('circle')
        self.penup()
        self.color('white')
        self.move_x = 15
        self.move_y = 15
        self.goto(x=0, y=-100)

    #Handle movement
    def move(self):
        """Moves the ball"""
        cur_x = self.xcor()
        cur_y = self.ycor()

        new_x = cur_x + self.move_x
        new_y = cur_y + self.move_y

        self.goto(x=new_x, y=new_y)
    
    #Detect collision
    def collision(self):
        """Detects collision with walls and rows"""
        self.move_x *= -1
        self.move_y *= 1

        new_x = self.xcor() + self.move_x
        new_y = self.ycor() + self.move_y

        self.goto(x=new_x, y=new_y)

    #Bounce from paddle
    def bounce(self):
        """Bounces from paddle"""
        self.move_y *= -1

