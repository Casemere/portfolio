import turtle #step 1
side_num=(int(input("Enter the number of sides for the shape: "))) #step 2
angle = 360 / side_num #the reason it makes full shapes is due to the angle going to 360 degrees
side_length=(int(input("Enter the length of each side: "))) #also step 2

tortle = turtle.Turtle() #step 4//creates shortcut command for turtle.Turtle()
tortle.color("blue") #step 5//sets the color of the lines

for i in range(side_num): #step 6//amount of times the code below will be performed
    tortle.forward(side_length) #determines length of each side
    tortle.right(angle) #determines length at which the cursor turns right to create another line
turtle.done() #so turtle window doesn't close immediately after drawing the shape