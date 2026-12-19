import turtle

s = turtle.Screen()
t = turtle.Turtle()

# Changing the screen color and title
s.bgcolor("blue")
s.title("My Turtle Program")

# Changing the turtle size
t.shapesize(1, 5, 10)
t.shapesize(10, 5, 1)
t.shapesize(1, 10, 5)
t.shapesize(10, 1, 5)

# Changing the pen size
t.pensize(5)
t.forward(100)

# Changing the turtle and pen color
t.shapesize(3, 3, 3)
t.fillcolor("red")
t.pencolor("green")
t.color("green", "red")

# Filling in an image
t.begin_fill()
t.fd(100)
t.lt(120)
t.fd(100)
t.lt(120)
t.fd(100)
t.end_fill()

# Changing the turtle shape
t.shape("turtle")
t.shape("arrow")
t.shape("circle")

# Changing the pen speed
t.speed(1)
t.forward(100)
t.speed(10)
t.forward(100)

# Customizing in one line
t.pen(pencolor="purple", fillcolor="orange", pensize=10, speed=9)
t.begin_fill()
t.circle(90)
t.end_fill()

turtle.done()
