from core.Monster_class import Monster
import game
import random
class Goblin(Monster):

    def __init__(self, name):
        super().__init__(name)
        self.hp = 20
        self.type = "godlin"
        self.speed = random.randint(5, 10)
        self.power = random.randint(5, 10)
        self.armor_rating = 1

    def attack(self):
        damage = game.Game.roll_dice(6)
        if self.weapon == "knife":
            self.power += damage * 0.5
        elif self.weapon == "sword":
            self.weapon += damage
        elif self.weapon == "exe":
            self.weapon += damage * 1.5