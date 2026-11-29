from turtle import *
lt(90)
tracer(0)
s = 50
begin_fill()
lt(40)
for i in range(3):
    lt(95)
    fd(12 * s)
    lt(45)
    fd(8 * s)
    lt(40)
end_fill()
canvas = getcanvas()
k = 0
for x in range(-20, 20):
    for y in range(-20, 20):
        if canvas.find_overlapping(x * s, y * s, x * s, y * s):   # == (5,) если не надо учитывать точки на линии, но не всегда работает
            k += 1
print(k)