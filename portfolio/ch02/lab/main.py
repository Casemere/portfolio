import random
import turtle  # 1. import modules


def main():
    # Part A
    window = turtle.Screen()  # 2.  Create a screen
    window.bgcolor("lightblue")

    michelangelo = turtle.Turtle()  # 3.  Create two turtles
    leonardo = turtle.Turtle()
    michelangelo.color("orange")
    leonardo.color("blue")
    michelangelo.shape("turtle")
    leonardo.shape("turtle")

    michelangelo.up()  # 4. Pick up the pen so we don’t get lines
    leonardo.up()
    michelangelo.goto(-100, 20)
    leonardo.goto(-100, -20)

    ## 5. Your PART A code goes here
    michelangelo.forward(random.randint(1, 100))
    leonardo.forward(random.randint(1, 100))
    michelangelo.goto(-100, 20)
    leonardo.goto(-100, -20)

    for (
        count
    ) in range(
        10
    ):  # anything that's indented under this will be part of the for loop
        mikeyrandom = random.randint(1, 10)
        leorandom = random.randint(1, 10)
        michelangelo.forward(mikeyrandom)
        leonardo.forward(leorandom)

    michelangelo.goto(-100, 20)
    leonardo.goto(-100, -20)

    # PART B - complete part B here
    leonardo.down()

    # Triangle
    number_of_sides = 3
    angle = 360 / number_of_sides
    for i in range(number_of_sides):
        leonardo.forward(50)
        leonardo.right(angle)

    leonardo.clear()

    # Square
    number_of_sides = 4
    angle = 360 / number_of_sides
    for i in range(number_of_sides):
        leonardo.forward(50)
        leonardo.right(angle)

    leonardo.clear()

    # Hexagon
    number_of_sides = 6
    angle = 360 / number_of_sides
    for i in range(number_of_sides):
        leonardo.forward(50)
        leonardo.right(angle)

    leonardo.clear()

    # Icosagon
    number_of_sides = 20
    angle = 360 / number_of_sides
    for i in range(number_of_sides):
        leonardo.forward(15)
        leonardo.right(angle)

    leonardo.clear()

    # Hectagon
    number_of_sides = 100
    angle = 360 / number_of_sides
    for i in range(number_of_sides):
        leonardo.forward(3)
        leonardo.right(angle)

    leonardo.clear()

    # Circle-ish Shape
    number_of_sides = 360
    angle = 360 / number_of_sides
    for i in range(number_of_sides):
        leonardo.forward(1)
        leonardo.right(angle)

    leonardo.clear()

    window.exitonclick()


main()