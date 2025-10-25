from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time

screen = Screen()

screen.setup(width = 600 ,  height =600)
screen.title("Twist and Hisssss")
screen.bgcolor("black")
screen.tracer(0)
snake = Snake()
food = Food()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(key = "Up", fun= snake.up_move)
screen.onkey(key = "Down", fun=snake. down_move)
screen.onkey(key = "Left", fun=snake. left_move)
screen.onkey(key = "Right", fun= snake.right_move)



game_is_on = True
while game_is_on:
    screen.update()
    time. sleep(0.1)

    snake.move()
    #detecting  food collision
    if snake.head.distance(food) < 15:
        #print("nom nom nom")
        food.refresh()
        snake.extent_snake()
        scoreboard.increase_score()

    #detecting wall collision
    if snake.head.xcor()>280 or snake.head.xcor()<-280 or snake.head.ycor()> 280 or snake.head.ycor ()<-280:
        game_is_on = False
        scoreboard.game_over_oncollision()
  
    #detecting tail collision
    for segment in snake.segment:
        if segment == snake.head:
            pass
        elif snake.head.distance(segment)  < 10 :
            game_is_on = False
            scoreboard.game_over_onhittin()


   








screen.exitonclick()
