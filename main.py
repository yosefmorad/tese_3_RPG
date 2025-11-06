from core.player import Player
from game import Game

user_name = input("enter your name")
player = Player(user_name)
print(player.speak())

monster = Game.choose_random_monster("bob")


Game.battle(player ,monster)
