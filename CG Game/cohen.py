import turtle
import time

# Configure the graphics screen
window = turtle.Screen()
window.title("Cohen-Sutherland Clipping Algorithm")
window.setup(width=1000, height=800)
window.setworldcoordinates(-500, -400, 500, 400)

# Main turtle for clipped line and rectangle
pen = turtle.Turtle()
pen.speed(1)
pen.pensize(2)
pen.hideturtle()

# Separate turtle for original line
red_pen = turtle.Turtle()
red_pen.speed(1)
red_pen.pensize(2)
red_pen.color("red")
red_pen.hideturtle()


# Define clipping window coordinates
left = -100
right = 200
bottom = -100
top = 150


# Draw the rectangular clipping boundary
pen.color("black")
pen.penup()
pen.goto(left, bottom)
pen.pendown()

for corner in [
    (right, bottom),
    (right, top),
    (left, top),
    (left, bottom)
]:
    pen.goto(corner)

pen.penup()


# Generate 4-bit region code
def get_code(px, py):
    value = 0

    if px < left:
        value |= 1
    if px > right:
        value |= 2
    if py < bottom:
        value |= 4
    if py > top:
        value |= 8

    return value


# Implement Cohen-Sutherland clipping
def line_clipping(ax, ay, bx, by):
    first_code = get_code(ax, ay)
    second_code = get_code(bx, by)

    while True:

        if first_code == 0 and second_code == 0:
            return ax, ay, bx, by

        if first_code & second_code:
            return None

        if first_code != 0:
            outside_code = first_code
        else:
            outside_code = second_code

        # Find intersection with clipping boundary
        if outside_code & 8:
            ix = ax + (bx - ax) * (top - ay) / (by - ay)
            iy = top

        elif outside_code & 4:
            ix = ax + (bx - ax) * (bottom - ay) / (by - ay)
            iy = bottom

        elif outside_code & 2:
            iy = ay + (by - ay) * (right - ax) / (bx - ax)
            ix = right

        elif outside_code & 1:
            iy = ay + (by - ay) * (left - ax) / (bx - ax)
            ix = left

        # Update the outside endpoint
        if outside_code == first_code:
            ax, ay = ix, iy
            first_code = get_code(ax, ay)

        else:
            bx, by = ix, iy
            second_code = get_code(bx, by)


# Original line coordinates
start_x, start_y = -300, -250
end_x, end_y = 350, 300

# Draw the original line in red
red_pen.penup()
red_pen.goto(start_x, start_y)
red_pen.pendown()
red_pen.goto(end_x, end_y)

# Calculate the clipped line
clipped_result = line_clipping(
    start_x, start_y, end_x, end_y
)

# Draw the clipped portion
if clipped_result:
    cx1, cy1, cx2, cy2 = clipped_result

    pen.color("blue")
    pen.penup()
    pen.goto(cx1, cy1)
    pen.pendown()
    pen.goto(cx2, cy2)
    pen.penup()

    # Mark intersection points
    pen.goto(cx1, cy1)
    pen.dot(10, "green")

    pen.goto(cx2, cy2)
    pen.dot(10, "green")

# Wait before removing the original line
time.sleep(2)

# Remove only the red original line
red_pen.clear()

window.exitonclick()