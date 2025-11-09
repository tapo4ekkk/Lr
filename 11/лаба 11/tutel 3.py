import turtle
t = turtle.Turtle()
t.speed(0) # 1:slowest, 3:slow, 5:normal, 10:fast, 0:fastest
colors=['red','green','blue','yellow']
t.penup()
t.goto(-210,200)
t.pendown()
for i in range (10):
  t.color(colors[i%4])
  t.begin_fill()
  t.circle(30)
  t.end_fill()
  t.penup()
  t.forward(30)
  t.pendown()