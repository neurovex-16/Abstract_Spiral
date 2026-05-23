import turtle
import colorsys
from PIL import ImageGrab

s = turtle.Screen()
s.bgcolor("black")
s.setup(width=800, height=800)

t = turtle.Turtle()
t.speed(0)
t.width(2)
turtle.tracer(0)

h = 0
n = 120

for i in range(360):
    c = colorsys.hsv_to_rgb(h, 1, 1)
    h += 1 / n
    t.pencolor(c)
    t.forward(i * 2)
    t.circle(i * 0.6, 90)
    t.left(179)
    t.forward(i * 0.2)
    t.width(i / 100 + 1)
    turtle.update()

x = s.window_width()
y = s.window_height()
canvas = s.getcanvas()
root = canvas.winfo_toplevel()
root.update()
x0 = root.winfo_rootx()
y0 = root.winfo_rooty()
x1 = x0 + x
y1 = y0 + y
ImageGrab.grab().crop((x0, y0, x1, y1)).save("quantum_art.png")
print("Saved as quantum_art.png")
turtle.done()