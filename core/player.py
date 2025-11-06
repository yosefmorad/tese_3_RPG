import random

import game


class Player:
    profession = ["warrior" ,"healer"]

    def __init__(self   ,name):
        self.name = name
        self.hp = 50
        self.speed = random.randint(5 ,10)
        self.power = random.randint(5 ,10)
        self.armor_rating = random.randint(5 ,15)
        self.profession = Player.profession[ random.randint(0 ,1)]
        if self.profession == "warrior":
            self.power += 2




    def speak(self):
        return f"name :{self.name} profession : {self.profession}going to fight"


    def attack(self):
        damage = game.Game.roll_dice(6)
        self.power += damage










