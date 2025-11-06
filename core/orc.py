import random
import game
from core.Monster_class import Monster
class Orc(Monster):
    def __init__(self  ,name):
        super().__init__(name)
        self.hp = 50
        self.type = "Orc"
        self.speed = random.randint(0, 5)
        self.power = random.randint(10, 15)
        self.armor_rating = random.randint(2, 8)

    def attack(self):
        damage = game.Game.roll_dice(6)
        if self.weapon == "knife":
            self.power += damage * 0.5
        elif self.weapon == "sword":
            self.weapon += damage
        elif self.weapon == "exe":
            self.weapon += damage * 1.5