import time
from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)


snake = Snake()
food = Food()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(key="Up", fun=snake.move_up)
screen.onkey(key="Down", fun=snake.move_down)
screen.onkey(key="Left", fun=snake.move_left)
screen.onkey(key="Right", fun=snake.move_right)

game_is_on = True
while game_is_on:

    snake.move()
    screen.update()
    time.sleep(0.1)


    # Detect collision with food
    if snake.head.distance(food) < 17:
        food.new_location()
        scoreboard.increase_score()
        snake.extend()

    # Detect collision with wall
    x_coordinate = snake.head.xcor()
    y_coordinate = snake.head.ycor()

    if x_coordinate > 280 or x_coordinate < -280 or y_coordinate > 280 or y_coordinate < -280:
        scoreboard.reset()
        snake.reset()


    # Detect collision with tail
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            scoreboard.reset()
            snake.reset()





screen.exitonclick()

