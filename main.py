import random
import turtle
import math


screen = turtle.Screen()
screen.bgcolor("blue")
screen_size = screen.screensize()
#X and Y values for screen size (height and width)
screen_width = screen_size[0]
screen_height = screen_size[1]
# Added window_width and window_height so darts would be thrown in a wider range than a radius of 200 (Before, the darts were only thrown in the circle and not outside it)
window_width = screen.window_width()
window_height = screen.window_height()

def draw_dartboard():
 dartboard = turtle.Turtle()
 dartboard.speed(0) #set at zero so it draws it super fast!!
 dartboard.up() #picks up the pen
 dartboard.goto(0,-200)
 dartboard.down() #puts down the pen

 dartboard.fillcolor("white")
 dartboard.pencolor("black")
 dartboard.pensize(4)
 dartboard.hideturtle()
 dartboard.begin_fill()
 dartboard.circle(200)
 dartboard.end_fill()

def throw_darts():
    dart = turtle.Turtle()
    dart.hideturtle()
    dart.up()

    for count in range(10):
        dart_x = random.randint(int(-window_width/2), int(window_width/2))
        dart_y = random.randint(int(-window_height/2), int(window_height/2))

        distance_from_center = math.hypot(dart_x, dart_y)
        if distance_from_center <= 200:
            dart_color = "red"
        else:
            dart_color = "black"

        dart.goto(dart_x, dart_y)
        dart.color(dart_color)
        dart.dot(10)

draw_dartboard()
throw_darts()

screen.exitonclick()
