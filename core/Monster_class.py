import random


class Monster:
    weapon = ["knife" ,"sword" ,"exe"]

    def __init__(self ,name):
        self.name = name


        self.weapon = Monster.weapon[random.randint(0, 2)]

    def speak(self):
        return f"the {self.name}  ,{self.type}is angry"


