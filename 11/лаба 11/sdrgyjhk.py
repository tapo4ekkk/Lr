import turtle
t = turtle.Turtle()
t.speed(0) # 1:slowest, 3:slow, 5:normal, 10:fast, 0:fastest
a=0
b=0
c=0
t.color("black")
t.penup()
t.goto(-200,200)
t.pendown()
t.right(90)
t.forward(360)
for i in range (3):
  t.left(90)
  t.forward(360)
t.left(90)
for i in range (8):
  t.forward(45)
  t.left(90)
  t.forward(360)
  t.left(180)
  t.forward(360)
  t.left(90)
t.left(90)
t.forward(45)
t.left(90)
for i in range (70):
    if b==8:
      b=0
      t.left(180)
      t.forward(360)
      t.left(90)
      t.forward(45)
      t.left(90)
      c+=1
      if c%2!=0:
        t.forward(45)
      else:
        t.left(180)
        t.forward(45)
        t.left(180)
    else:
      if a%2==0:
          t.begin_fill()
          for i in range (4):
              t.forward(45)
              t.left(90)
          t.end_fill()
          a+=1
          b+=1
      else:
          t.forward(90)
          a+=1
          b+=1