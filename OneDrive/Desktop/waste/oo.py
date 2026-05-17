import turtle
import random
t=turtle.Turtle
def maketriangle():
    t=pendown()
    t.color('gray')
    t=begin_fill()
for i in range(5):
    

 t.left(144)
 t.forward(30)
 t.end_fill()

 return
print("kaam shuru ho gaya... h....")
for i in range(20):
    t.penup()
    x=random.randint(-200,200)
    y=random.randint(-120,120)
    t.setpas(x,y)
    maketriangle()
