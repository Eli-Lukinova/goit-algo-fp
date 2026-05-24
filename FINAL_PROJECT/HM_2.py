from turtle import Turtle, Screen
import colorsys

t = Turtle()
screen = Screen()

screen.title("Pythagoras Tree - Gradient")
screen.bgcolor("white")

try:
    depth = int(input("Введіть рівень рекурсії (3–10): "))

    if depth < 1:
        depth = 5
    elif depth > 12:
        depth = 10

except ValueError:
    depth = 5


t.speed(0)
t.penup()
t.setposition(0, -250)
t.setheading(90)
t.pendown()


def draw_branch(length, depth_level, max_depth):

    # нормалізація глибини (0 → 1)
    hue = depth_level / max_depth
    rgb = colorsys.hsv_to_rgb(hue * 0.33, 1, 1)  # зелено-коричневий спектр
    t.pencolor(rgb)

    if depth_level == 0:
        return

    t.forward(length)

    t.left(45)
    draw_branch(length * 0.7, depth_level - 1, max_depth)

    t.right(90)
    draw_branch(length * 0.7, depth_level - 1, max_depth)

    t.left(45)
    t.backward(length)


draw_branch(150, depth, depth)

screen.mainloop()