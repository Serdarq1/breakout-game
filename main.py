from turtle import Screen
from turtle import Turtle
from Ball import Ball
from Paddle import Paddle
from Rows import Bricks
from Score import Score

import time

game_over = False
lives = 3

lives_text = Turtle()
lives_text.hideturtle()
lives_text.color("white")
lives_text.penup()
lives_text.goto(x=-260, y=-360)
lives_text.write(f"Lives: {lives}", align="left", font=("Courier", 15, "bold"))

#Create screen
screen = Screen()
screen.tracer(0,0)
screen.bgcolor('black')
screen.title('Breakout')
screen.setup(width=600, height=800)
screen.listen()

#Create elements & handle movement
ball = Ball()
paddle = Paddle()
rows = Bricks()
score = Score()

screen.onkey(key='Left', fun=paddle.move_left)
screen.onkey(key='Right', fun=paddle.move_right)

while True:
    screen.update()
    time.sleep(0.1)
    ball.move()

    #Detect collision between ball and walls and rows
    if ball.xcor() > 280:
        ball.collision()
    if ball.xcor() < -280:
       ball.collision()
    if ball.ycor() > 380:
        ball.bounce()

    for brick in rows.bricks:
        #Keep score
        if ball.distance(brick) < 40:
            score.increase_score()
            score.update_score()
            
            brick.clear()
            brick.goto(3000,3000)
            rows.bricks.remove(brick)
            ball.bounce()
            ball.collision()

    #Detect collision with paddle
    if paddle.distance(ball) <= 35:
        ball.bounce()


    #Handle paddle miss
    if ball.ycor() <= -380:
        score.update_score()
        ball.clear()
        ball.goto(0,0)
        lives -= 1
        lives_text.clear()
        lives_text.write(f"Lives: {lives}", align="left", font=("Courier", 15, "bold"))

    if lives <= 0:
        game_over = True
    
    if game_over:
        game_over_text = Turtle()
        game_over_text.color('white')
        game_over_text.penup()
        game_over_text.write("GAME OVER", align='center', font=("Courier", 30, "bold"))
        screen.exitonclick()