import turtle
t = turtle.Turtle()
t.speed(0) # 1:slowest, 3:slow, 5:normal, 10:fast, 0:fastest
colors=['red','green','blue','yellow']
t.penup()
a=0
b=-200
c=200
t.goto(b,c)
t.pendown()
for i in range (10):
  t.color(colors[i%4])
  t.begin_fill()
  t.circle(a)
  t.end_fill()
  t.penup()
  t.goto(b,c)
  t.pendown()
  a+=7
  b+=40
  c-=40