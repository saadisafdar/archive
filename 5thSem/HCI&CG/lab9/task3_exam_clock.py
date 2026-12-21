import math
import turtle

screen = turtle.Screen()
screen.setup(640, 460)
screen.bgcolor("ivory")
screen.title("Task 3: Exam Hall Clock")
pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)


def rotate_points(points, degrees):
    a = math.radians(degrees)
    cos_a, sin_a = math.cos(a), math.sin(a)
    return [(x * cos_a - y * sin_a, x * sin_a + y * cos_a) for x, y in points]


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


# Clock face outline
pen.penup()
pen.goto(0, -155)
pen.pendown()
pen.pensize(4)
pen.pencolor("navy")
pen.circle(155)

# 12 hour markers by rotating one point (0, 135)
marker = (0, 135)
for i in range(12):
    mx, my = rotate_points([marker], -30 * i)[0]
    pen.penup()
    pen.goto(mx, my)
    pen.dot(12 if i % 3 == 0 else 7, "navy")

# Ask user for hour and rotate hour hand
hour = screen.numinput("Exam Hall Clock", "Enter hour (1-12):", minval=1, maxval=12, default=3)
if hour is None:
    hour = 3

angle = -30 * (int(hour) % 12)
hour_hand = [(-10, 0), (10, 0), (0, 100)]
rotated_hand = rotate_points(hour_hand, angle)

draw_polygon(rotated_hand, "black", "tomato")
pen.penup()
pen.goto(0, 0)
pen.dot(16, "black")

tip_x, tip_y = rotated_hand[2]
print(f"Hour {int(hour)} -> angle {angle} deg -> tip at ({tip_x:.1f}, {tip_y:.1f})")

screen.exitonclick()