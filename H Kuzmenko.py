import turtle
turtle.bgcolor("white")
t = turtle.Turtle()
t.speed(100)
t.pensize(5)
t.color("blue")
side = 14
steps = 200

for i in range(steps):
    (t.backward(side))
    t.left(125)
    side += 9
turtle.done()