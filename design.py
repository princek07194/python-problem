import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("white")

# Set up the turtle
rose = turtle.Turtle()
rose.shape("turtle")
rose.speed(10)  # Set the turtle speed to maximum
rose.width(2)  # Set the pen width for the design

# Function to draw a single petal
def draw_petal():
    for _ in range(2):  # Each petal consists of two arcs
        rose.circle(100, 60)  # Draw arc with radius 100 and angle 60
        rose.left(120)  # Turn the turtle for the other side of the petal

# Function to draw the rose
def draw_rose():
    colors = ["red", "orange", "yellow", "green", "blue", "purple"]  # List of colors to use
    for i in range(36):  # Draw 36 petals
        rose.color(colors[i % len(colors)])  # Cycle through the colors
        draw_petal()
        rose.left(10)  # Rotate the turtle slightly for the next petal

# Move the turtle to the starting position
rose.penup()
rose.goto(0, -100)
rose.pendown()

# Draw the rose
draw_rose()

# Hide the turtle after drawing
rose.hideturtle()

# Keeps the window open until it is closed by the user
turtle.done()
