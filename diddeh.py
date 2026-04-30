import turtle

def triangle(points, color, t):
    t.fillcolor(color)
    t.up()
    t.goto(points[0][0], points[0][1])
    t.down()
    t.begin_fill()
    t.goto(points[1][0], points[1][1])
    t.goto(points[2][0], points[2][1])
    t.goto(points[0][0], points[0][1])
    t.end_fill()

def sierpinski(points, degree, t):
    colormap = ['blue', 'red', 'green', 'white', 'yellow', 'violet', 'orange']
    triangle(points, colormap[degree], t)

    if degree > 0:
        sierpinski([
            points[0],
            ((points[0][0]+points[1][0])/2, (points[0][1]+points[1][1])/2),
            ((points[0][0]+points[2][0])/2, (points[0][1]+points[2][1])/2)
        ], degree-1, t)

        sierpinski([
            points[1],
            ((points[0][0]+points[1][0])/2, (points[0][1]+points[1][1])/2),
            ((points[1][0]+points[2][0])/2, (points[1][1]+points[2][1])/2)
        ], degree-1, t)

        sierpinski([
            points[2],
            ((points[2][0]+points[1][0])/2, (points[2][1]+points[1][1])/2),
            ((points[0][0]+points[2][0])/2, (points[0][1]+points[2][1])/2)
        ], degree-1, t)

# ustawienia
t = turtle.Turtle()
screen = turtle.Screen()

points = [[-200,-100],[0,200],[200,-100]]

sierpinski(points, 4, t)

screen.mainloop()