import random
from core.goblin import Goblin
from core.orc import Orc


class Game:
    monstrs = [Orc ,Goblin]
    @staticmethod
    def start():
        return Game.show_menu

    @staticmethod
    def show_menu():
        user_input = input("fight or exit")
        return user_input

    @staticmethod
    def choose_random_monster(name):
        monster = Game.monstrs[random.randint(0 ,1)](name)
        return monster

    @staticmethod
    def roll_dice(sides):

        return random.randint(1, sides)




    @staticmethod
    def battle(player, monster):
        active_player = player
        mo_active_player = monster
        while mo_active_player.hp > 0:
            if Game.show_menu() == "exit":
                print('end the game')
                return ""

            player.speed += Game.roll_dice(6)
            monster.speed += Game.roll_dice(6)
            if monster.speed > player.speed:
                print("monster start")
                active_player = monster
                mo_active_player = player


            else:
                print("player start")
                print(player.speak())

            active_player.speed += Game.roll_dice(20)
            if active_player.speed > mo_active_player.armor_rating:
                print("boom")
                player.attack()
                print(f"speed player{player.speed}")
                mo_active_player.hp -= active_player.power

            else:
                print("no boom")
                active_player, mo_active_player = mo_active_player, active_player

                if mo_active_player.hp <= 0:
                    print(f"{mo_active_player} lose ,end")
                    break
                # bonos Continue

