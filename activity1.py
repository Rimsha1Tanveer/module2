import turtle    #importing library
turtle.Screen().bgcolor("orange")
turtle.Screen().setup(300,400)
polygon = turtle.Turtle() #defined variable
 
num_sides = 6 #variable
side_length = 70
#iterate loop for total number of side
for i in range(1,num_sides+1):
    polygon.forward(side_length)
    polygon.right(60)
     
turtle.done()

