from turtle import Turtle

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.color('white')
        self.hideturtle()
        self.penup()
        self.score = 0
        self.goto(x=200, y=-360)
        self.write(f"Score: {self.score}", align='center', font=('Courier', 22, 'bold'))

    def update_score(self):
        self.clear()
        self.goto(x=200, y=-360)
        self.write(f"Score: {self.score}",align='center', font=('Courier', 22, 'bold'))

    def increase_score(self):
        self.score += 10