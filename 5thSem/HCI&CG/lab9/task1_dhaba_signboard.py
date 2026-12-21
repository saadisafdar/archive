import turtle

screen = turtle.Screen()
screen.setup(640, 460)
screen.bgcolor("midnightblue")
screen.title("Task 1: Chai Dhaba Signboard")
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


# Two poles
draw_polygon([(-95, -190), (-75, -190), (-75, -60), (-95, -60)], "black", "dimgray")
draw_polygon([(75, -190), (95, -190), (95, -60), (75, -60)], "black", "dimgray")

# Signboard frame (-120, -60) to (120, 60)
draw_polygon([(-120, -60), (120, -60), (120, 60), (-120, 60)], "gold", "saddlebrown")

# Logo polygon 1: Chai cup
draw_polygon([(-35, -15), (35, -15), (25, -42), (-25, -42)], "black", "ivory")
# Logo polygon 2: Decorative roof/banner accent above cup
draw_polygon([(-55, 18), (0, 45), (55, 18)], "black", "tomato")

# Text label
pen.penup()
pen.goto(0, -10)
pen.pencolor("gold")
pen.write("CHAI DHABA", align="center", font=("Arial", 14, "bold"))

# Row of coloured light bulbs along the top
bulb_colours = ["gold", "tomato", "cyan", "lime", "orange", "pink"]
pen.penup()
for i, x in enumerate(range(-100, 101, 40)):
    pen.goto(x, 68)
    pen.dot(14, bulb_colours[i % len(bulb_colours)])

screen.exitonclick()