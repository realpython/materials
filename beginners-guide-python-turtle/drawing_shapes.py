import turtle

s = turtle.Screen()
t = turtle.Turtle()

# Moving the turtle
t.right(90)
t.forward(100)
t.left(90)
t.backward(100)

t.goto(100, 100)
t.home()

# Drawing a square
t.fd(100)
t.rt(90)
t.fd(100)
t.rt(90)
t.fd(100)
t.rt(90)
t.fd(100)

# Drawing preset figures
t.circle(60)
t.dot(20)

turtle.done()
