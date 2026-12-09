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
    # Asks user who they think will win
    user_guess = turtle.textinput("user_guess", "Who do you think will win? (Blue or Black): ")
    if user_guess:
        user_guess = user_guess.lower() #converts input to lowercase

    #Check against the lowercase allowed list
    while user_guess not in ["blue", "black"]: # You NEED to write the things in the box in all lowercase for it to not be case-sensitive
        user_guess = turtle.textinput("user_guess", "Invalid input. Who do you think will win? (Blue or Black): ")
        if user_guess:
            user_guess = user_guess.lower() 


    # Initialize scores and turtle objects for players
    Player1_score = 0
    Player1 = turtle.Turtle()
    Player1.hideturtle()
    Player1.penup()
    Player1.speed(10)
    
    Player2_score = 0
    Player2 = turtle.Turtle()
    Player2.hideturtle()
    Player2.penup()
    Player2.speed(10)

    # Loop to throw 10 darts for each player (and also add scores)
    for count in range(10):
        # Player 1 Code
        dart_x = random.randint(int(-window_width/2), int(window_width/2))
        dart_y = random.randint(int(-window_height/2), int(window_height/2))

        distance_from_center = math.hypot(dart_x, dart_y)
        if distance_from_center <= 200:
            Player1_score += 1 #Increases score by 1 for player 1
            Player1_color = "blue"
        else:
            Player1_color = "red"
        
        Player1.goto(dart_x, dart_y)
        Player1.color(Player1_color)
        Player1.dot(20)

        # Player 2 Code
        dart_x = random.randint(int(-window_width/2), int(window_width/2))
        dart_y = random.randint(int(-window_height/2), int(window_height/2))

        distance_from_center = math.hypot(dart_x, dart_y)
        if distance_from_center <= 200:
            Player2_score += 1 #Increases score by 1 for player 2
            Player2_color = "black"
        else:
            Player2_color = "red"

        Player2.goto(dart_x, dart_y)
        Player2.color(Player2_color)
        Player2.dot(20)

    # Determine the winner based on scores
    if Player1_score > Player2_score:
        print("Blue wins!")
    elif Player2_score > Player1_score:
        print("Black wins!")
    else:
        print("It's a tie!")

    # Display scores and winner on screen
    turtle.hideturtle() # turtle.hideturtle() and turtle.penup() to hide the turtle and line while doing turtle.write
    turtle.penup()

    turtle.write("Player 1 Score: " + str(Player1_score) + "  Player 2 Score: " + str(Player2_score), align="center", font=("Arial", 24, "normal"))

    turtle.goto(0, -50) # lowers the next line to be under the previous line
    if Player1_score > Player2_score:
        turtle.write("Blue wins!", align="center", font=("Arial", 24, "normal"))
    elif Player2_score > Player1_score:
        turtle.write("Black wins!", align="center", font=("Arial", 24, "normal"))
    else:
        turtle.write("It's a tie!", align="center", font=("Arial", 24, "normal"))

    turtle.goto(0, -100) # lowers the next line to be under the previous
    if Player1_score == Player2_score:
        turtle.write("It was a tie. Neither player won", align="center", font=("Arial", 24, "normal"))
    elif user_guess == Player1_score > Player2_score:
        turtle.write("You guessed correctly! Blue.", align="center", font=("Arial", 24, "normal"))
    elif user_guess == Player2_score > Player1_score:
        turtle.write("You guessed correctly! Black.", align="center", font=("Arial", 24, "normal"))
    else:
        turtle.write("You guessed incorrectly", align="center", font=("Arial", 24, "normal"))
        

# Program Execution
draw_dartboard()
throw_darts()

screen.exitonclick()
