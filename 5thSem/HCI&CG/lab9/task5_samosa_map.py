import turtle

screen = turtle.Screen()
screen.setup(640, 460)
screen.screensize(640, 460)
screen.title("Task 5: Campus Mini-Map (Arrow Keys Move Suspect)")
pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
screen.tracer(0)

WORLD = (-300, -200, 300, 200)
VIEW = (-310, 100, -160, 200)

# Frame the whole campus + mini-map neatly inside a 640x460 window
SCALE = 0.85
OFFSET_Y = -10


def to_screen(points):
    return [(x * SCALE, y * SCALE + OFFSET_Y) for x, y in points]


def draw_polygon(points, outline, fill):
    pts = to_screen(points)
    pen.penup()
    pen.goto(pts[0])
    pen.pendown()
    pen.pensize(2)
    pen.color(outline, fill)
    pen.begin_fill()
    for p in pts[1:]:
        pen.goto(p)
    pen.goto(pts[0])
    pen.end_fill()


def translate(points, tx, ty):
    return [(x + tx, y + ty) for x, y in points]


def to_viewport(points):
    wx1, wy1, wx2, wy2 = WORLD
    vx1, vy1, vx2, vy2 = VIEW
    sx = (vx2 - vx1) / (wx2 - wx1)
    sy = (vy2 - vy1) / (wy2 - wy1)
    return [(vx1 + (x - wx1) * sx, vy1 + (y - wy1) * sy) for x, y in points]


building = [(-45, -35), (45, -35), (45, 35), (-45, 35)]
campus = [
    ([(-300, -25), (300, -25), (300, 25), (-300, 25)], "lightgray"),
    (translate(building, -160, -110), "gold"),      # Cafeteria
    (translate(building, 150, 100), "skyblue"),    # CS Block
    (translate(building, 160, -120), "khaki"),     # Library
    (translate(building, -20, -130), "plum"),      # Hostel
]

suspect = [0, 0]


def draw_scene():
    pen.clear()

    for shape, colour in campus:
        draw_polygon(shape, "black", colour)

    sx, sy = to_screen([tuple(suspect)])[0]
    pen.penup()
    pen.goto(sx, sy)
    pen.dot(14, "red")

    # Mini-map in top-left corner
    vx1, vy1, vx2, vy2 = VIEW
    draw_polygon([(vx1, vy1), (vx2, vy1), (vx2, vy2), (vx1, vy2)], "black", "ivory")
    for shape, colour in campus:
        draw_polygon(to_viewport(shape), "black", colour)

    mx, my = to_screen(to_viewport([tuple(suspect)]))[0]
    pen.penup()
    pen.goto(mx, my)
    pen.dot(6, "red")

    screen.update()


def move(dx, dy):
    suspect[0] = max(-290, min(290, suspect[0] + dx))
    suspect[1] = max(-190, min(190, suspect[1] + dy))
    draw_scene()


print("Check (150, 100) ->", to_viewport([(150, 100)])[0])

screen.onkeypress(lambda: move(0, 15), "Up")
screen.onkeypress(lambda: move(0, -15), "Down")
screen.onkeypress(lambda: move(-15, 0), "Left")
screen.onkeypress(lambda: move(15, 0), "Right")
screen.listen()
draw_scene()
screen.mainloop()

screen.exitonclick()