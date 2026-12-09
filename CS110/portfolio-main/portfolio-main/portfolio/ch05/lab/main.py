import turtle

def threenp1(n):
    count = 0

    while n > 1.0:
        if n % 2 == 0:
            n = int(n / 2)
        else:
            n = int(3 * n + 1)
        count = count + 1
    return count

def threenp1range(upper_limit):
    objs_in_sequence = {}
    for i in range(2, upper_limit + 1):
        objs_in_sequence[i] = threenp1(i)
    return objs_in_sequence

def graph_coordinates(threenplus1_iters_dict):
    screen = turtle.Screen()
    screen.setup(width=800, height=600)

    drawer = turtle.Turtle()
    drawer.speed(0)
    drawer.penup()

    writer = turtle.Turtle()
    writer.hideturtle()
    writer.penup()

    turtle.setworldcoordinates(0, 0, 10, 10)

    max_so_far = 0
    first_point = True

    for x, y in threenplus1_iters_dict.items():

        if y > max_so_far:
            max_so_far = y
            writer.clear()
            writer.goto(10, max_so_far + 2)
            writer.write(f"Max: {max_so_far}", align="left")

        turtle.setworldcoordinates(0,0, x + 10, max_so_far + 10)

        if first_point:
            drawer.goto(x, y)
            drawer.pendown()
            first_point = False
        else:
            drawer.goto(x, y)

    screen.mainloop()

def main():
    upper_limit = 10
    iters_dict = threenp1range(upper_limit)
    graph_coordinates(iters_dict)
if __name__ == "__main__":
    main()


