from turtle import Turtle


FONT = ("Calibri", 20, "normal")


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.goto(0, 250)
        self.penup()
        self.color("white")
        self.score = 0
        file = open("../../Desktop/high_scores.txt")
        self.high_score = int(file.read())
        file.close()
        self.write(f"Score = {self.score}", False, 'center', FONT)
        self.update_score()

    def update_score(self):
        self.clear()
        self.write(f"Score = {self.score}    High Score {self.high_score}", False, 'center', FONT)

    def increase_score(self):
        self.score += 1
        self.update_score()

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open("../../Desktop/high_scores.txt", mode="w") as new_save:
                new_save.write(str(self.high_score))
        self.score = 0
        self.update_score()

    # def game_over(self):
    #     self.goto(0, 0)
    #     self.write("GAME OVER", False, "center", FONT)
