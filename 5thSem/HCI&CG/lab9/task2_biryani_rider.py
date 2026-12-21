import turtle

screen = turtle.Screen()
screen.setup(640, 460)
screen.screensize(640, 460)
screen.bgcolor("whitesmoke")
screen.title("Task 2: Biryani at Midnight")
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


# Road
draw_polygon([(-300, -35), (300, -35), (300, 25), (-300, 25)], "black", "lightgray")

# Restaurant (left) and Hostel (right) — fully inside the frame
draw_polygon([(-265, 25), (-185, 25), (-185, 95), (-225, 125), (-265, 95)], "black", "tomato")
draw_polygon([(185, 25), (265, 25), (265, 105), (185, 105)], "black", "cornflowerblue")

# Rider shape
rider = [(-14, -10), (14, -10), (14, 12), (0, 24), (-14, 12)]

# Starting position in grey (exact lab coordinates: -200 to 200 in 8 steps of 50)
pos = (-200, 0)
draw_polygon(translate(rider, *pos), "dimgray", "silver")
print(f"Step 0 (start): {pos}")

for step in range(1, 9):
    pos = (pos[0] + 50, pos[1])
    colour = "gold" if step == 8 else "orange"
    draw_polygon(translate(rider, *pos), "black", colour)
    print(f"Step {step}: {pos}")

screen.exitonclick()