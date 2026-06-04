import turtle
from turtle import Turtle


class Paddle(Turtle):

    def __init__(self,position="right"):
        super().__init__()
        self.shape("square")
        self.shapesize(stretch_wid=5,stretch_len=1)
        self.penup()
        self.color("white")
        if position=="left":
            self.goto(-350,0)
        else:
            self.goto(350,0)

    def move_up(self):
        if self.ycor() < 250:
            self.sety(self.ycor()+20)
        # self.forward(10)

    def move_down(self):
        # self.setheading(270)
        if self.ycor()>-250:
            self.sety(self.ycor()-20)
