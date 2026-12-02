import turtle
t = turtle.Turtle()
t.shape("turtle")
t.pensize(3)
t.forward(100)
t.left(90)
for _ in range(4):
    t.forward(100)
    t.left(90)
for _ in range(36):
    t.forward(80)
    t.left(160)
    t.pencolor("orange")
t.hideturtle()
turtle.done()
