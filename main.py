from turtle import Screen

from ball import Ball
from paddle import Paddle
import time

from scoreboard import ScoreBoard

screen= Screen()

screen.bgcolor("black")
screen.setup(width=800,height=600)
screen.title("Pong")
screen.tracer(0)
screen.listen()

l_paddle = Paddle("left")
r_paddle = Paddle()
ball= Ball()
scoreboard= ScoreBoard()

screen.onkeypress(r_paddle.move_up,"Up")
screen.onkeypress(r_paddle.move_down,"Down")

screen.onkeypress(l_paddle.move_up,"w")
screen.onkeypress(l_paddle.move_down,"s")


game_over= False
while not game_over:
    screen.update()
    time.sleep(ball.move_speed)
    ball.move_ball()

    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    if ball.distance(r_paddle)<50 and ball.xcor()>320 or ball.distance(l_paddle)<50 and ball.xcor()<-320:
        ball.bounce_x()

    if ball.xcor()>380:
        ball.reset_positon()
        scoreboard.update_scoreboard("l")

    elif ball.xcor()<-380:
        ball.reset_positon()
        scoreboard.update_scoreboard()
        # ball.y_move *= -1

    if scoreboard.l_score >= 10 or  scoreboard.r_score >= 10:
        game_over=True



screen.exitonclick()