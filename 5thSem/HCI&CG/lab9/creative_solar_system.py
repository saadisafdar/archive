import math
import time
import turtle

screen = turtle.Screen()
screen.setup(640, 460)
screen.screensize(640, 460)
screen.bgcolor("black")
screen.title("Animated Mini Solar System")
screen.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)


def draw_polygon(points, outline, fill):
    pen.penup()
    pen.goto(points[0])
    pen.pendown()
    pen.color(outline, fill)
    pen.begin_fill()
    for p in points[1:]:
        pen.goto(p)
    pen.goto(points[0])
    pen.end_fill()


def scale(points, sx, sy):
    return [(x * sx, y * sy) for x, y in points]


def rotate(points, degrees):
    a = math.radians(degrees)
    cos_a, sin_a = math.cos(a), math.sin(a)
    return [(x * cos_a - y * sin_a, x * sin_a + y * cos_a) for x, y in points]


def translate(points, tx, ty):
    return [(x + tx, y + ty) for x, y in points]


def regular_poly(sides, radius):
    return [
        (radius * math.cos(2 * math.pi * i / sides), radius * math.sin(2 * math.pi * i / sides))
        for i in range(sides)
    ]


sun_poly = regular_poly(12, 26)
planet_poly = regular_poly(8, 11)
moon_poly = regular_poly(6, 5)

theta = 0.0
try:
    while True:
        pen.clear()

        pen.penup()
        pen.goto(0, 185)
        pen.pencolor("white")
        pen.write("Orbiting Planets (S -> R -> T)", align="center", font=("Arial", 14, "bold"))

        # Sun centred at (0, 0)
        draw_polygon(rotate(scale(sun_poly, 1.1, 1.1), theta * 0.5), "orange", "gold")

        # Planet 1: S -> R -> T
        p1_x = 95 * math.cos(math.radians(theta))
        p1_y = 65 * math.sin(math.radians(theta))
        draw_polygon(translate(rotate(scale(planet_poly, 1.0, 1.0), theta * 2), p1_x, p1_y), "white", "skyblue")

        # Planet 2: S -> R -> T + moon
        p2_x = 185 * math.cos(math.radians(-theta * 0.6))
        p2_y = 125 * math.sin(math.radians(-theta * 0.6))
        draw_polygon(translate(rotate(scale(planet_poly, 1.2, 1.2), theta), p2_x, p2_y), "white", "tomato")

        m_x = p2_x + 28 * math.cos(math.radians(theta * 3))
        m_y = p2_y + 28 * math.sin(math.radians(theta * 3))
        draw_polygon(translate(scale(moon_poly, 0.9, 0.9), m_x, m_y), "white", "lightgray")

        screen.update()
        theta = (theta + 2.0) % 360
        time.sleep(0.05)
except turtle.Terminator:
    pass