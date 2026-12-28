import math
import turtle

# --- Screen setup (640x460, dark night mode) ---
screen = turtle.Screen()
screen.setup(640, 460)
screen.screensize(640, 460)
screen.bgcolor("#121826")
screen.title("1122 Rescue Screen")
screen.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)

# --- World, Mini-map Viewport, and Restart Button ---
WORLD = (-300, -200, 300, 200)
VIEW = (160, 100, 310, 200)
BTN = (185, -218, 305, -182)  # x1, y1, x2, y2

# --- Key Locations (3 patients; P1 matches the lab manual) ---
HOSPITAL_POS = (-200, 110)
patients = [
    {"name": "P1", "pos": (100, 60), "picked": False},    # Top-right (required)
    {"name": "P2", "pos": (210, -72), "picked": False},   # Bottom-right
    {"name": "P3", "pos": (-205, 52), "picked": False},   # Middle-left
]

# --- Wider bus-ambulance polygon (nose stays at (20, 0) for lab check) ---
ambulance = [(-24, -14), (12, -14), (20, 0), (12, 14), (-24, 14)]


def make_house(cx, bottom_y, w=56, h=34, roof_h=20):
    """Returns (house_body_and_roof, door) polygons."""
    half = w / 2
    body = [
        (cx - half, bottom_y),
        (cx + half, bottom_y),
        (cx + half, bottom_y + h),
        (cx, bottom_y + h + roof_h),
        (cx - half, bottom_y + h),
    ]
    door = [
        (cx - 7, bottom_y),
        (cx + 7, bottom_y),
        (cx + 7, bottom_y + 18),
        (cx - 7, bottom_y + 18),
    ]
    return body, door


# --- City Shapes (reused in both main view and mini-map) ---
roads = [
    [(-120, -200), (-84, -200), (-84, 200), (-120, 200)],  # Vertical road
    [(-300, 64), (300, 64), (300, 96), (-300, 96)],        # Upper horizontal road
    [(-300, -58), (300, -58), (300, -26), (-300, -26)],    # Lower horizontal road
]

houses = [
    make_house(38, 106, h=36, roof_h=22),     # Top house (beside mini-map)
    make_house(-205, -14),                    # Middle-left house
    make_house(-10, -14),                     # Middle-right house 1
    make_house(100, -14),                     # Middle-right house 2
    make_house(210, -14),                     # Middle-right house 3
    make_house(-10, -162, h=40, roof_h=22),   # Bottom-right house 1
    make_house(100, -162, h=40, roof_h=22),   # Bottom-right house 2
    make_house(210, -162, h=40, roof_h=22),   # Bottom-right house 3
]

hospital_poly = [(-245, 104), (-155, 104), (-155, 162), (-245, 162)]


# --- Transformation Functions ---
def scale(points, sx, sy):
    return [(x * sx, y * sy) for x, y in points]


def rotate(points, degrees):
    a = math.radians(degrees)
    cos_a, sin_a = math.cos(a), math.sin(a)
    return [(x * cos_a - y * sin_a, x * sin_a + y * cos_a) for x, y in points]


def translate(points, tx, ty):
    return [(x + tx, y + ty) for x, y in points]


def transform_ambulance(points, size, degrees, tx, ty):
    """Composite transformation: scale -> rotate -> translate."""
    p = scale(points, size, size)
    p = rotate(p, degrees)
    p = translate(p, tx, ty)
    return p


def to_viewport(points):
    wx1, wy1, wx2, wy2 = WORLD
    vx1, vy1, vx2, vy2 = VIEW
    sx = (vx2 - vx1) / (wx2 - wx1)
    sy = (vy2 - vy1) / (wy2 - wy1)
    return [(vx1 + (x - wx1) * sx, vy1 + (y - wy1) * sy) for x, y in points]


# --- Drawing Helpers ---
def draw_polygon(points, outline, fill, width=2):
    pen.penup()
    pen.goto(points[0])
    pen.pendown()
    pen.pensize(width)
    pen.color(outline, fill)
    pen.begin_fill()
    for p in points[1:]:
        pen.goto(p)
    pen.goto(points[0])
    pen.end_fill()


def draw_line(p, q, colour, width=2):
    pen.penup()
    pen.goto(p)
    pen.pendown()
    pen.pensize(width)
    pen.pencolor(colour)
    pen.goto(q)


def draw_park_box(x1, y1, x2, y2, colour):
    draw_line((x1, y1), (x2, y1), colour, 2)
    draw_line((x2, y1), (x2, y2), colour, 2)
    draw_line((x2, y2), (x1, y2), colour, 2)
    draw_line((x1, y2), (x1, y1), colour, 2)


# --- Game State ---
x, y, angle, size = -200.0, -100.0, 90.0, 1.5
on_board = 0
delivered = 0
mission_done = False
status_msg = "STATUS: Pick up patients (0/3 saved)"


def reset_game():
    global x, y, angle, size, on_board, delivered, mission_done, status_msg
    x, y, angle, size = -200.0, -100.0, 90.0, 1.5
    on_board = 0
    delivered = 0
    mission_done = False
    for pt in patients:
        pt["picked"] = False
    status_msg = "STATUS: Pick up patients (0/3 saved)"
    draw_scene()


def draw_scene():
    pen.clear()

    # 1. Roads (Polygons) + White Dashed Markings (Lines)
    for road in roads:
        draw_polygon(road, "#222938", "#343d4e", 1)

    for ry in range(-192, 190, 28):
        if (ry + 15 < -58 or ry > -26) and (ry + 15 < 64 or ry > 96):
            draw_line((-102, ry), (-102, ry + 15), "white", 2)

    for hy in (80, -42):
        for rx in range(-290, 280, 28):
            if rx + 16 < -120 or rx > -84:
                draw_line((rx, hy), (rx + 16, hy), "white", 2)

    # 2. Ambulance Park area (bottom-left)
    draw_park_box(-260, -148, -140, -64, "#64748b")
    pen.penup()
    pen.goto(-200, -168)
    pen.pencolor("#cbd5e1")
    pen.write("AMBULANCE PARK", align="center", font=("Arial", 9, "bold"))

    # 3. Houses with doors (Polygons)
    for body, door in houses:
        draw_polygon(body, "#94a3b8", "#475569", 2)
        draw_polygon(door, "#cbd5e1", "#1e293b", 1)

    # 4. Hospital (Polygon + Red Cross Lines + Label)
    draw_polygon(hospital_poly, "white", "#e2e8f0", 2)
    draw_line((-216, 133), (-184, 133), "red", 6)
    draw_line((-200, 117), (-200, 149), "red", 6)
    pen.penup()
    pen.goto(-200, 168)
    pen.pencolor("white")
    pen.write("HOSPITAL", align="center", font=("Arial", 10, "bold"))

    # 5. Patients (dots + P1, P2, P3 labels; disappear when picked up)
    for pt in patients:
        if not pt["picked"]:
            px, py = pt["pos"]
            pen.penup()
            pen.goto(px, py)
            pen.dot(22, "gold")
            pen.goto(px, py - 6)
            pen.pencolor("black")
            pen.write(pt["name"], align="center", font=("Arial", 8, "bold"))

    # 6. Bus-Ambulance (Composite: Scale -> Rotate -> Translate) + Moving Label
    amb_pts = transform_ambulance(ambulance, size, angle, x, y)
    amb_fill = "lime" if on_board > 0 else "tomato"
    draw_polygon(amb_pts, "white", amb_fill, 2)

    cx, cy = transform_ambulance([(-6, 0)], size, angle, x, y)[0]
    font_size = max(6, int(6 * size))
    pen.penup()
    pen.goto(cx, cy - font_size * 0.65)
    pen.pencolor("black" if on_board > 0 else "white")
    pen.write("1122", align="center", font=("Arial", font_size, "bold"))

    # 7. Mini-map in top-right corner (Viewport Mapping)
    vx1, vy1, vx2, vy2 = VIEW
    draw_polygon([(vx1, vy1), (vx2, vy1), (vx2, vy2), (vx1, vy2)], "white", "#1e293b", 2)
    pen.penup()
    pen.goto((vx1 + vx2) / 2, vy2 + 4)
    pen.pencolor("white")
    pen.write("MAP", align="center", font=("Arial", 9, "bold"))

    for road in roads:
        draw_polygon(to_viewport(road), "#334155", "#475569", 1)
    for body, _ in houses:
        draw_polygon(to_viewport(body), "#94a3b8", "#64748b", 1)
    draw_polygon(to_viewport(hospital_poly), "white", "red", 1)
    for pt in patients:
        if not pt["picked"]:
            mpx, mpy = to_viewport([pt["pos"]])[0]
            pen.penup()
            pen.goto(mpx, mpy)
            pen.dot(7, "gold")
    draw_polygon(to_viewport(amb_pts), "white", amb_fill, 1)

    # 8. Status Banner (top-left)
    pen.penup()
    pen.goto(-305, 205)
    pen.pencolor("lime" if mission_done else "gold")
    pen.write(status_msg, align="left", font=("Arial", 10, "bold"))

    # 9. Keys Instructions (bottom-left)
    pen.goto(-305, -208)
    pen.pencolor("#cbd5e1")
    pen.write(
        "Keys Instructions: Up=Drive | Left/Right=Turn | +/-=Size | R=Restart",
        align="left",
        font=("Arial", 9, "normal"),
    )

    # 10. Big Restart Button (bottom-right)
    bx1, by1, bx2, by2 = BTN
    draw_polygon([(bx1, by1), (bx2, by1), (bx2, by2), (bx1, by2)], "white", "#dc2626", 2)
    pen.penup()
    pen.goto((bx1 + bx2) / 2, by1 + 9)
    pen.pencolor("white")
    pen.write("RESTART", align="center", font=("Arial", 11, "bold"))

    screen.update()


# --- Controls & HCI Logic ---
def drive_forward():
    global x, y, on_board, delivered, mission_done, status_msg
    if mission_done:
        return

    a = math.radians(angle)
    nx = x + 10 * math.cos(a)
    ny = y + 10 * math.sin(a)

    # Keep the ambulance inside the city
    hit_wall = nx < -285 or nx > 285 or ny < -185 or ny > 185
    x = max(-285, min(285, nx))
    y = max(-185, min(185, ny))

    # Check pickup for each patient
    picked_name = None
    for pt in patients:
        if not pt["picked"] and math.dist((x, y), pt["pos"]) < 30:
            pt["picked"] = True
            on_board += 1
            picked_name = pt["name"]

    # Check hospital drop-off (works for 1, 2, or all 3 patients at once)
    dropped_off = False
    if on_board > 0 and math.dist((x, y), HOSPITAL_POS) < 40:
        delivered += on_board
        on_board = 0
        dropped_off = True

    remaining = sum(1 for pt in patients if not pt["picked"])

    if delivered == len(patients):
        mission_done = True
        status_msg = "SUCCESS: All 3 patients saved at HOSPITAL!"
    elif dropped_off:
        status_msg = f"STATUS: Saved! {remaining} patient(s) left"
    elif picked_name:
        if remaining == 0:
            status_msg = f"STATUS: Picked {picked_name}! Drive to HOSPITAL"
        else:
            status_msg = f"STATUS: Picked {picked_name}! ({on_board} on board, {remaining} left)"
    elif hit_wall:
        status_msg = "STOPPED: City edge reached! Turn back."
    elif remaining == 0:
        status_msg = "STATUS: All 3 picked up! Drive to HOSPITAL"
    else:
        status_msg = f"STATUS: Pick patients ({delivered} saved, {on_board} on board)"

    draw_scene()


def turn_left():
    global angle
    if not mission_done:
        angle = (angle + 15) % 360
        draw_scene()


def turn_right():
    global angle
    if not mission_done:
        angle = (angle - 15) % 360
        draw_scene()


def scale_up():
    global size
    size = min(2.5, round(size + 0.25, 2))
    draw_scene()


def scale_down():
    global size
    size = max(1.0, round(size - 0.25, 2))
    draw_scene()


def on_click(cx, cy):
    bx1, by1, bx2, by2 = BTN
    if bx1 <= cx <= bx2 and by1 <= cy <= by2:
        reset_game()


# --- Lab Check Values ---
start_nose = transform_ambulance(ambulance, size, angle, x, y)[2]
print("Start nose (world):", (round(start_nose[0], 1), round(start_nose[1], 1)))
print("Start nose (mini-map):", to_viewport([start_nose])[0])

# --- Key and Mouse Bindings ---
screen.onkeypress(drive_forward, "Up")
screen.onkeypress(turn_left, "Left")
screen.onkeypress(turn_right, "Right")
screen.onkeypress(scale_up, "plus")
screen.onkeypress(scale_up, "equal")
screen.onkeypress(scale_down, "minus")
screen.onkeypress(reset_game, "r")
screen.onkeypress(reset_game, "R")
screen.onclick(on_click)
screen.listen()

draw_scene()
screen.mainloop()