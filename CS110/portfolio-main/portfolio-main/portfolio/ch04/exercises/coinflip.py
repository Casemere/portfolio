import turtle
import random

t = turtle.Turtle()

t.penup()
t.goto(0, 0)
t.pendown()

visible = True

while visible:
    coin = random.randint(1, 2) #flips a coin (chooses either 1 or 2)

    if coin == 1:
        t.left(90) #heads: turn left
    else:
        t.right(90) #tails: turn right

    t.forward(50) #moves forward 50 steps

    x = t.xcor() # turtle moves between the x-axis
    y = t.ycor() # turtle moves between the y-axis

    if x > 300 or x < -300 or y > 300 or y < -300:
        visible = False
        t.hideturtle()
        visible = False

turtle.exitonclick() 