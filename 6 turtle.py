from turtle import *
lt(90)
s = 30
screensize(2000, 2000)
tracer(0)
down()
lt(40)
for i in range(2):
    lt(95)
    fd(12 * s)
    lt(45)
    fd(8 * s)
    lt(40)
up()
for x in range(-20, 20):
    for y in range(-20, 20):
        setpos(x * s, y * s)
        dot(4, 'red')
done()