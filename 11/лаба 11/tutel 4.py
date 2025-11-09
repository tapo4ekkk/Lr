import turtle
t = turtle.Turtle()
t.speed(0) # 1:slowest, 3:slow, 5:normal, 10:fast, 0:fastest
colors=['red','green','blue','yellow']
t.penup()
a=0
b=0
t.goto(0,0)
t.pendown()
for i in range (50):
  t.color(colors[i%4])
  t.circle(a)
  t.penup()
  t.goto(0,b)
  t.pendown()
  a+=5
  b-=5