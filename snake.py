from turtle import Turtle

STARTING_POSITIONS = [(0,0), (-20,0),(-40,0)]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake:
    def __init__(self):
        self.segment = []
        self.create_snake()
        self.head = self.segment[0]
    
    def create_snake(self):
        for position in STARTING_POSITIONS:
            self.add_segment(position)
           

    def add_segment(self, position):
        wiggleton = Turtle(shape="square")
        wiggleton.color("white")
        wiggleton.penup()
        wiggleton.goto(position)
        self.segment.append(wiggleton)
         

    def extent_snake(self):
        self.add_segment(self.segment[-1].position())

    def move(self):
          for seg_num in range(len(self.segment)-1 , 0 , -1): #this is to move snake in a continous form and not by breaking the body of the snake 
            new_x =self.segment[seg_num - 1].xcor()   # the idea over here is telling last segment to fo to one segment ahead is basically used over here
            new_y= self.segment[seg_num - 1].ycor()
            self.segment[seg_num].goto(new_x,new_y)
          self.head.forward(MOVE_DISTANCE)
         
    def up_move(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)
        
    def down_move(self):
         if self.head.heading() != UP:
            self.head.setheading(DOWN)
    
    def left_move(self):
         if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right_move(self):
         if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)




    





