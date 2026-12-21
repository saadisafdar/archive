import turtle

screen = turtle.Screen()
screen.setup(640, 460)
screen.screensize(640, 460)
screen.title("Task 4: Selfie Zoom (T -> S -> T vs Wrong S)")
pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)


def draw_polygon(points, outline, fill):
    pen.penup()
    pen.goto(points[0])
    pen.pendown()
    pen.pensize(2)
    pen.color(outline, fill)
    pen.begin_fill()
    for p in points[1:]:
        pen.goto(p)
    pen.goto(points[0])
    pen.end_fill()


def translate(points, tx, ty):
    return [(x + tx, y + ty) for x, y in points]


def scale(points, sx, sy):
    return [(x * sx, y * sy) for x, y in points]


# Slight display shift so the wrong S-only box stays inside the 640x460 window
DISP_X, DISP_Y = -120, -90

cx, cy = 100, 50
photo = [(60, 20), (140, 20), (140, 80), (60, 80)]

# Original photo
draw_polygon(translate(photo, DISP_X, DISP_Y), "black", "lightblue")
pen.penup()
pen.goto(100 + DISP_X, 50 + DISP_Y)
pen.dot(14, "navy")

# Wrong zoom: scale without moving centre to origin first
wrong_photo = scale(photo, 2, 2)
draw_polygon(translate(wrong_photo, DISP_X, DISP_Y), "red", "mistyrose")

# Correct zoom: move centre to (0, 0), scale by 2, move back
zoomed_photo = translate(scale(translate(photo, -cx, -cy), 2, 2), cx, cy)
draw_polygon(translate(zoomed_photo, DISP_X, DISP_Y), "darkgreen", "palegreen")
pen.penup()
pen.goto(cx + DISP_X, cy + DISP_Y)
pen.dot(18, "darkgreen")

# Centered legend inside the window
pen.penup()
pen.goto(0, -195)
pen.pencolor("black")
pen.write(
    "Blue: original | Green: correct zoom around (100,50) | Red: wrong S-only zoom",
    align="center",
    font=("Arial", 10, "bold"),
)

print("Correct zoomed corner (140, 80) ->", zoomed_photo[2])
print("Wrong zoomed corner   (140, 80) ->", wrong_photo[2])

screen.exitonclick()