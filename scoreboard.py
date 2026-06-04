from turtle import Turtle

class ScoreBoard(Turtle):

    def __init__(self):
        super().__init__()
        self.penup()
        self.color("white")
        self.hideturtle()
        self.l_score=0
        self.r_score=0
        self.goto(-100,200)
        self.write(self.l_score,align="center",font=("Courier",80,"normal"))
        self.goto(100,200)
        self.write(self.r_score,align="center",font=("Courier",80,"normal"))


    def update_scoreboard(self,winner=None):
        self.clear()
        if winner=="l":
            self.l_score+=1
            self.goto(-100, 200)
            self.write(self.l_score, align="center", font=("Courier", 80, "normal"))
            self.goto(100, 200)
            self.write(self.r_score, align="center", font=("Courier", 80, "normal"))
        else:
            self.r_score+=1
            self.goto(-100, 200)
            self.write(self.l_score, align="center", font=("Courier", 80, "normal"))
            self.goto(100, 200)
            self.write(self.r_score, align="center", font=("Courier", 80, "normal"))


