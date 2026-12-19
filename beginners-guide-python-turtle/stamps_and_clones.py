import turtle

s = turtle.Screen()
t = turtle.Turtle()

# Leaving a stamp
first_stamp = t.stamp()
t.fd(100)
second_stamp = t.stamp()
t.fd(100)
print("Stamp IDs:", first_stamp, second_stamp)
t.clearstamp(first_stamp)

# Cloning your turtle
c = t.clone()
t.color("magenta")
c.color("red")
t.circle(100)
c.circle(60)

turtle.done()
