import turtle
t = turtle.Turtle()
t.speed(5) # 1:slowest, 3:slow, 5:normal, 10:fast, 0:fastest
sq=turtle.Turtle()
sq.shape('square')
for i in range (100):
  x,y=sq.position()
  sq.goto(x+1,y+1)
for i in range (100):
  x,y=sq.position()
  sq.goto(x+1,y-1)