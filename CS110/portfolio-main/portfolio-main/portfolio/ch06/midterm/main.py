import turtle

# Constants
SCREEN_WIDTH = 800 # Screen Variables
SCREEN_HEIGHT = 600

MACE_HEAD_RADIUS = 80 

MACE_HANDLE_LENGTH = 220 # Handle Variables
MACE_HANDLE_WIDTH = 20

MACE_POMMEL_RADIUS = 15

NUMBER_OF_SPIKES = 6 # Spike Variables
SPIKE_DISTANCE_FROM_CENTER = 70
SPIKE_MAIN_LENGTH = 45
SPIKE_TIP_SEGMENT = 17

HALF_ANGLE_FLIP = 90 # Angle Variables
ANGLE_FLIP = 180 
ANGLE_TURN_FIRST = 160
ANGLE_TURN_SECOND = 100
ANGLE_TURN_THIRD = 20
ANGLE_TURN_FOURTH = 103
FULL_CIRCLE_DEGREES = 360

# Function Definitions
def adjust_position(base_value): # Used in mace_mainbody() for adjusting handle length
    '''Adjusts given coordinates/position lengths for drawing

    Arguments:
        base_value (int): The base length or coordinate value.

    Returns:
        int: The adjusted value.
    '''
    coordinate_adjuster = base_value + 0.1 # :)
    return coordinate_adjuster

def mace_mainbody(mace):
    '''Draws the main body of the mace.'''
        
    # Draw Head
    mace.up()
    mace.goto(0, 20)
    mace.pendown()
    mace.fillcolor("darkslategray4") # Color
    mace.begin_fill()
    mace.circle(MACE_HEAD_RADIUS)
    mace.end_fill()
    
        # Draw Handle Staff
    adjusted_handle_length = adjust_position(MACE_HANDLE_LENGTH) # Calls custom function "adjust_position(base_value)" to take a parameter and return value
    
    mace.up()
    mace.goto(10, 20)
    mace.fillcolor("burlywood4") # Color
    mace.begin_fill()   
    mace.pendown()
    mace.right(90)
    mace.forward(adjusted_handle_length)
    mace.right(90)
    mace.forward(MACE_HANDLE_WIDTH)
    mace.right(90)
    mace.forward(adjusted_handle_length)
    mace.end_fill()
    
        # Draw Handle Base
    mace.up()
    mace.goto(10, -200)
    mace.fillcolor("darkslategrey") # Color
    mace.begin_fill()   
    mace.pendown()
    mace.right(ANGLE_FLIP)
    mace.forward(80)
    mace.right(90)
    mace.forward(MACE_HANDLE_WIDTH)
    mace.right(90)
    mace.forward(80)
    mace.end_fill()
    
    # Draw Pommel
    mace.fillcolor("gray20") # Color
    mace.begin_fill()
    mace.up()
    mace.goto(15, -280)
    mace.pendown()
    mace.right(270)
    mace.forward(30)
    mace.right(270)
    mace.circle(MACE_POMMEL_RADIUS, 180)
    mace.end_fill()

def mace_details(mace):
    '''Draws additional details on the mace, such as handle stripes and pommel.'''

    # Draw Handle Details
    mace.up() # Section that brings turtle to starting position for drawing handle details
    mace.goto(10, -200)
    mace.pendown()
    mace.right(270)
    mace.forward(MACE_HANDLE_WIDTH)

    mace.right(45) # Section containing "for loop" for drawing handle stripes
    for stripe_y_value in range(-220, -290, -12):
        mace.up()
        mace.goto(10, stripe_y_value)
        mace.pendown()
        mace.forward(28)
    mace.up()
    mace.goto(-10, -268)
    mace.pendown()
    mace.right(180)
    mace.forward(15)

    # Draw Spikes
    mace.up() # Section that draws middle spike
    mace.goto(0, 120)
    mace.fillcolor("darkslategray4") # Color
    mace.begin_fill()
    mace.pendown()
    for _ in range(4):
        mace.forward(25)
        mace.right(90)
    mace.end_fill()

    mace.up() # Section that brings turtle to the starting position for drawing spikes
    mace.setheading(0)
    mace.goto(-20, 100)
    mace.pendown()
    mace.forward(40)
    mace.up()
    mace.goto(0, 120)
    mace.pendown()
    mace.right(90)
    mace.forward(35)

    number_of_spikes = 6 # Number of spikes and for loop to create spikes around head of the mace
    for i in range(number_of_spikes):
        mace.up()
        mace.goto(0, 100)
        mace.setheading(i * (360 / number_of_spikes))
        mace.right(ANGLE_FLIP)
        mace.forward(70)
        mace.fillcolor("darkslategray4") # Color
        mace.begin_fill()
        mace.pendown()
        
        mace.forward(SPIKE_MAIN_LENGTH) # Section that draws the spikes
        mace.right(ANGLE_TURN_FIRST)
        mace.forward(SPIKE_MAIN_LENGTH)
        mace.right(ANGLE_TURN_SECOND)
        mace.forward(SPIKE_TIP_SEGMENT)
        mace.right(ANGLE_TURN_THIRD)
        mace.forward(SPIKE_TIP_SEGMENT)
        mace.right(ANGLE_TURN_FOURTH)
        mace.forward(SPIKE_MAIN_LENGTH)
        mace.end_fill()

# Main Function
def main():
    '''Draws a mace using the turtle module.'''

    # Setup screen
    screen = turtle.Screen()
    screen.screensize(SCREEN_WIDTH, SCREEN_HEIGHT)
    screen.bgcolor("skyblue") # Set background color

    # Setup turtle for drawing
    mace = turtle.Turtle()
    mace.speed(10)
    mace.width(2)
    mace.hideturtle()

    # Call functions for drawing the mace
    mace_mainbody(mace)
    mace_details(mace)

    # Prevents auto-close
    screen.exitonclick()
    
# Call main function
main()