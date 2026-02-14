import turtle

# Set up the screen
turtle.Screen().bgcolor("lightblue")  # You can change this to any color you like

# Create a turtle object
square = turtle.Turtle()
square.color("darkblue")

# Draw a square
for i in range(1,5):
    square.forward(100)  # Move forward by 100 units
    square.right(90)     # Turn right by 90 degrees

turtle.done()
