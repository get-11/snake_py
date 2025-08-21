
from turtle import Turtle
ALIGN="center"
FONT=('salina', 15, 'bold')

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score=0
        self.color("white")
        self.penup()
        self.goto(0,270)
        self.write(f"Score :{self.score} ",False,align=ALIGN,font=FONT)
        self.hideturtle()

    def upd_score(self):

        self.score+=1
        self.clear()
        self.write(f"Score :{self.score} ", False, align=ALIGN, font=FONT)

    def game_over (self):
        self.goto(0,0)
        self.write("GAME OVER",False,"center", FONT)




