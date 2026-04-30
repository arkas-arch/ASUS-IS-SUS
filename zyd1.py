import turtle

t = turtle.Turtle()
t.speed(3)

for i in range(3):
    t.forward(100)
    t.left(120)

t.penup()
t.goto(0, +50)
t.pendown()

for i in range(3):
    t.forward(100)
    t.right(120)

turtle.done()