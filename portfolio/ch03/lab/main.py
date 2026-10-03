import random
import turtle
import math


screen = turtle.Screen()
screen.bgcolor("blue")
screen_size = screen.screensize()
#X and Y values for screen size (height and width)
screen_width = screen_size[0]
screen_height = screen_size[1]


def draw_dartboard():
 dartboard = turtle.Turtle()
 dartboard.speed(0)
 dartboard.up() #picks up the pen
 dartboard.goto(0,-200)
 dartboard.down() #puts down the pen

 dartboard.fillcolor("white")
 dartboard.pencolor("red")
 dartboard.begin_fill()
 dartboard.circle(200)
 dartboard.end_fill()

draw_dartboard()

screen.exitonclick()

def throw_dart():
    dart = turtle.Turtle()
    dart.hideturtle()
    dart_x = -screen_width/2
    dart_y = -screen_height/2
