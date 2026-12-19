import turtle

# Create drawing window
window = turtle.Screen()
window.title("Koch Snowflake Fractal")
window.setup(width=800, height=800)

# Initialize turtle pen
t = turtle.Turtle()
t.speed(0)
t.pensize(2)
t.pencolor("blue")


# Recursive function for Koch curve
def draw_koch(size, level):

    if level == 0:
        t.forward(size)

    else:
        segment = size / 3

        # Draw four recursive segments
        draw_koch(segment, level - 1)

        t.left(60)
        draw_koch(segment, level - 1)

        t.right(120)
        draw_koch(segment, level - 1)

        t.left(60)
        draw_koch(segment, level - 1)


# Set starting position
t.penup()
t.goto(-150, 100)
t.pendown()

# Snowflake parameters
side_length = 300
recursion_level = 4

# Draw all three sides of the snowflake
for side in range(3):
    draw_koch(side_length, recursion_level)
    t.right(120)

window.exitonclick()