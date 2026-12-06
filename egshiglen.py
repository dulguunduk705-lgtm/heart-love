
import turtle
import math
import random
import time

# Screen
screen = turtle.Screen()
screen.setup(800, 750)
screen.bgcolor("#090914")
screen.title("For Egshiglen ❤️")
screen.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)

# Draw heart
def draw_heart(size, color):
    pen.penup()
    pen.goto(0, -size * 15)
    pen.color(color)
    pen.pendown()
    pen.begin_fill()

    for i in range(361):
        t = math.radians(i)
        x = 16 * math.sin(t)**3
        y = (13 * math.cos(t)
             - 5 * math.cos(2*t)
             - 2 * math.cos(3*t)
             - math.cos(4*t))
        pen.goto(x * size, y * size)

    pen.end_fill()
    pen.penup()

# Text
def write_text(y, text, size, color):
    pen.penup()
    pen.goto(0, y)
    pen.color(color)
    pen.write(
        text,
        align="center",
        font=("Arial", size, "bold")
    )

# Floating hearts
hearts = []

for i in range(22):
    hearts.append([
        random.randint(-360, 360),
        random.randint(-350, 350),
        random.uniform(1, 2.5)
    ])

def draw_particles():
    for h in hearts:
        pen.penup()
        pen.goto(h[0], h[1])
        pen.color("#ff668e")
        pen.write("♥", align="center",
                  font=("Arial", 12, "normal"))

        h[1] += h[2]

        if h[1] > 370:
            h[1] = -370
            h[0] = random.randint(-360, 360)

# Letter
letter = [
    "Egshiglen...",
    "",
    "Nadad gantskhan bolomj olgoj,",
    "negkhen udaa itgeed,",
    "busad zuilsees emeehgui,",
    "aikh zuilgui harj uzeech.",
    "",
    "Bi chamaas ih zuil huseegui.",
    "Zugeer l nadad neg bolomj",
    "olgoj uzeerei.",
    "",
    "With love ❤️"
]

# Animation
frame = 0
shown_lines = 0
last_time = time.time()

while True:
    pen.clear()

    # Heart pulse
    pulse = 8.5 + 0.4 * math.sin(frame * 0.12)
    draw_heart(pulse, "#ff1744")

    # Name
    write_text(280, "E G S H I G L E N",
               25, "#ffb6ce")

    # Particles
    draw_particles()

    # Letter appears gradually
    if time.time() - last_time > 1.5:
        if shown_lines < len(letter):
            shown_lines += 1
        last_time = time.time()

    start_y = -205

    for i in range(shown_lines):
        write_text(
            start_y - i * 25,
            letter[i],
            15,
            "#ffffff"
        )

    screen.update()
    frame += 1
    time.sleep(0.04)
