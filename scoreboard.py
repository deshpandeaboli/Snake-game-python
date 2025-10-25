from turtle import Turtle
ALLIGNMENT = "center"
FONT = ('courier', 20, 'normal')
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("white")
        self.penup()
        self.goto(0,260)
      
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
          self.write(f"score : {self.score}" , align= ALLIGNMENT ,  font = FONT)

    def game_over_oncollision(self):
         self.goto(0,0)
         self.write("OOPS!!You hit the wall. Game Over😥" , align= ALLIGNMENT ,  font =  ('courier', 15, 'normal'))

    def game_over_onhittin(self):
         self.goto(0,0)
         self.write("OOPS!!You hit the tail. Game Over😥" , align= ALLIGNMENT ,  font =  ('courier', 15, 'normal'))


    def increase_score(self):
        self.score += 1
        self.clear()
        self.update_scoreboard()

       
