

DIRECTIONS=[(0,0),(-20,0),(-40,0)]
SEGMENTS=[]
UP=90
DOWN=270
LEFT=180
RIGHT=0
from turtle import Turtle,Screen
class Snake:
    def __init__(self):
        self.segments=[]
        self.create_snake()
        self.head=self.segments[0]

    def create_snake(self):
            for x in DIRECTIONS:
                self.add_segment(x)


    def add_segment (self,pos):
        new_turtle = Turtle("square")
        new_turtle.penup()
        new_turtle.color("white")
        new_turtle.goto(pos)
        self.segments.append(new_turtle)

    def wrap_snake (self):
        xcor1=self.head.xcor()
        ycor1 = self.head.ycor()
        if xcor1>=300 or xcor1<=-300:
            self.head.goto (-xcor1,ycor1)
        if ycor1 >= 300 or ycor1 <= -300:
            self.head.goto(xcor1, -ycor1)


    def extend_snake (self):
        self.add_segment(self.segments[-1].position())


    def move(self):
        for x in range(len(self.segments) - 1, 0, -1):
            x_cor = self.segments[x - 1].xcor()
            y_cor = self.segments[x - 1].ycor()
            self.segments[x].goto(x_cor, y_cor)
        self.segments[0].forward(20)

    def up (self):
        if self.head.heading()!=DOWN:
            self.segments[0].setheading(90)
    def down(self):
        if self.head.heading()!=UP:
            self.segments[0].setheading(270)
    def left(self):
        if self.head.heading()!=RIGHT:
            self.segments[0].setheading(180)
    def right(self):
        if self.head.heading()!=LEFT:
            self.segments[0].setheading(0)