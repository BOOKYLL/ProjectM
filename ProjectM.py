
import turtle
import random

t = turtle.Turtle()
w = turtle.Screen()
t.speed(0)

w.bgcolor("black")
t.color("white")

#background
def stars():
    for i in range(5):
        t.fd(10)
        t.right(144)
for i in range(100):
    x = random.randint(-640, 640)
    y = random.randint(-330, 330)
    stars()
    t.up()
    t.goto(x, y)
    t.down()

t.up()
t.goto(0, 170)
t.down()
t.color("white")
t.begin_fill()


turtle.tracer(0, 0)

t.pu()
t.goto(0,-290)
t.pd()
def curve1(a,c):
  for me in range(c):
    t.rt(a)
    t.fd(1)

def curve2(a,c):
  for you in range(c):
    t.lt(a)
    t.fd(1)



#Body
t.width(2)
t.lt(100)
curve1(0.1,200)
t.lt(65)
t.fd(50)
t.rt(90)
curve1(0.1,50)
t.lt(90)
t.fd(80)
t.rt(90)
t.bk(55)
t.lt(90)
t.fd(80)
t.lt(90)
t.fd(50)
curve2(0.1,155)
t.pu()
t.goto(0,-290)
t.lt(295)
t.fd(50)
t.lt(-90)
t.pd()
curve1(0.1,100)
t.lt(90)
t.pu()
t.fd(180)
t.lt(90)
t.pd()
t.bk(80)
t.fd(80)
curve1(0.1,100)

#Eyeball
t.pu()
t.goto(-53,100)
t.pd()
t.begin_fill()
t.color('grey')
t.circle(100)
t.end_fill()
#Iris
t.pu()
t.goto(128,20)
t.lt(180)
t.pd()
t.begin_fill()
t.color('white')
t.width(1)
t.circle(80)
t.end_fill()
#Pupil
t.pu()
t.goto(120,20)
t.pd()
t.begin_fill()
t.color('#333333')
t.circle(50)
t.end_fill()
#Button
t.pu()
t.goto(-53,-23)
t.pd()
t.lt(90)
t.color("#EFBF04")
t.width(5)
for _ in range(3):
    t.circle(3)
    t.pu()
    t.lt(100)
    t.fd(90)
    t.pd()
    t.rt(90)

#smaller pupil
t.color("black")
t.width(1)
t.pu()
t.goto(100,0)
t.pd()
t.begin_fill()
t.color('black')
t.lt(200)
t.circle(30)
t.end_fill()

w.update() 
turtle.done()

