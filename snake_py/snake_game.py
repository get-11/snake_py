from turtle import Screen
import time
import snake
from snake import Snake
from food import Food
from scoreboard import Scoreboard

COLOR=["Red", "Orange", "Yellow", "Green", "Blue", "Indigo", "Violet"]

screen1=Screen()
screen1.setup(height=600, width=600)
screen1.tracer(0)

screen1.title("Snake Game")
screen1.bgcolor("black")
snake1=Snake()
food1=Food()
scoreboard1=Scoreboard()

screen1.listen()
screen1.onkey(snake1.up,"Up")
screen1.onkey(snake1.down,"Down")
screen1.onkey(snake1.left,"Left")
screen1.onkey(snake1.right,"Right")

game_is_on=True
while game_is_on:
    screen1.update()
    time.sleep(0.1)

    snake1.move()
    # reappearance of snake
    snake1.wrap_snake()



    #collision with food;
    if snake1.head.distance(food1)<15 :
        food1.refresh()
        snake1.extend_snake()
        scoreboard1.upd_score()
        

    # #collision with wall :
    # if snake1.head.xcor()>280 or snake1.head.xcor()<-280 or snake1.head.ycor()>280 or snake1.head.ycor()<-280:
    #     game_is_on=False
    #     scoreboard1.game_over()

    #collision with tail:
    for y in snake1.segments:
        if y==snake1.head:
            pass
        elif snake1.head.distance(y)<10:
            game_is_on=False
            scoreboard1.game_over()



screen1.exitonclick()