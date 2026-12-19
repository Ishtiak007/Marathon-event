import turtle
import math

# Create the graphics window
window = turtle.Screen()
window.title("2D Rotation Transformation")
window.setup(width=800, height=600)
window.setworldcoordinates(-200, -200, 200, 200)

# Initialize turtle
pen = turtle.Turtle()
pen.speed(2)
pen.pensize(2)

# Draw X and Y coordinate axes
pen.color("gray")

pen.penup()
pen.goto(-200, 0)
pen.pendown()
pen.goto(200, 0)

pen.penup()
pen.goto(0, -200)
pen.pendown()
pen.goto(0, 200)
pen.penup()


# Function to draw a polygon
def display_shape(vertices, shade):
    pen.color(shade)
    pen.penup()
    pen.goto(vertices[0])
    pen.pendown()

    pen.begin_fill()

    for vertex in vertices[1:]:
        pen.goto(vertex)

    pen.goto(vertices[0])
    pen.end_fill()
    pen.penup()


# Function for rotating points around the origin
def perform_rotation(vertices, degrees):
    rotated_points = []

    radians = math.radians(degrees)
    cosine = math.cos(radians)
    sine = math.sin(radians)

    for old_x, old_y in vertices:
        rotated_x = old_x * cosine - old_y * sine
        rotated_y = old_x * sine + old_y * cosine

        rotated_points.append((rotated_x, rotated_y))

    return rotated_points


# Define original triangle coordinates
triangle_points = [
    (-40, -40),
    (40, -40),
    (0, 60)
]

# Draw the initial triangle
display_shape(triangle_points, "black")

# Apply 45-degree rotation
rotation_angle = 75
result_triangle = perform_rotation(triangle_points, rotation_angle)

# Draw the rotated triangle
display_shape(result_triangle, "green")

window.exitonclick()