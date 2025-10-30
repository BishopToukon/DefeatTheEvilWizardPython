# Base Character class
import random
class Character:

    def __init__(self, name, health, attack_power):

        self.name = name

        self.health = health

        self.attack_power = attack_power

        self.max_health = health  



    def attack(self, opponent):
        damage = random.randint(0, self.attack_power)
        opponent.health -= damage
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")

        if opponent.health <= 0:

            print(f"{opponent.name} has been defeated!")

    def heal(self, opponent):

        heal_amount = int(self.max_health * 0.2)

        self.health = min(self.max_health, self.health + heal_amount)

        print(f"{self.name} heals for {heal_amount} health! Current health: {self.health}/{self.max_health}")



    def display_stats(self):

        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")



# Warrior class (inherits from Character)

class Warrior(Character):

    def __init__(self, name):

        super().__init__(name, health=140, attack_power=25)
    
    def Berserk(self, opponent):

        damage = int(self.attack_power * 1.5)

        opponent.health -= damage

        print(f"{self.name} uses Berserk on {opponent.name} for {damage} damage!")
        if opponent.health <=0:

            print(f"{opponent.name} has been defeated!")

    def ShieldBlock(self):
        self.health += 10 # Temporary health boost for next attack
        print(f"{self.name} uses Shield Block, increasing health by 10 for the next attack! Current health: {self.health}/{self.max_health}")



# Mage class (inherits from Character)

class Mage(Character):

    def __init__(self, name):

        super().__init__(name, health=100, attack_power=35)
    
    def Fireball(self, opponent):

        damage = int(self.attack_power * 1.5)

        opponent.health -= damage

        print(f"{self.name} casts Fireball on {opponent.name} for {damage} damage!")
        if opponent.health <= 0:

            print(f"{opponent.name} has been defeated!")

    def IceShield(self):

        self.health += 15
        print(f"{self.name} uses Ice Shield, increasing health by 15 for the next attack! Current health: {self.health}/{self.max_health}")



# EvilWizard class (inherits from Character)

class EvilWizard(Character):

    def __init__(self, name):

        super().__init__(name, health=150, attack_power=15)

    def Curse(self, opponent):

        damage = int(self.attack_power * 1.2)

        opponent.health -= damage

        print(f"{self.name} casts Curse on {opponent.name} for {damage} damage!")
        if opponent.health <= 0:

            print(f"{opponent.name} has been defeated!")



    def regenerate(self):

        self.health += 5

        print(f"{self.name} regenerates 5 health! Current health: {self.health}/{self.max_health}")

    def SummonMinion(self, opponent):

        damage = 10

        opponent.health -= damage
        print(f"{self.name} summons a minion to attack {opponent.name} for {damage} damage!")
        if opponent.health <= 0:

            print(f"{opponent.name} has been defeated!")



# Create Archer class
class Archer(Character):
    def __init__(self, name):

        super().__init__(name, health=120, attack_power=30)

    # Archer special abilities
    def QuickShot(self, opponent):

        damage = int(self.attack_power * 0.75)

        opponent.health -= damage

        print(f"{self.name} uses Quick Shot on {opponent.name}, firing double arrows for {damage} damage!")
        if opponent.health <= 0:

            print(f"{opponent.name} has been defeated!")
    def Evade(self):

        print(f"{self.name} uses Evade, evading the next attack!")


# Create Paladin class 
class Paladin(Character):
    def __init__(self, name):

        super().__init__(name, health=160, attack_power=20)
    
    # Paladin special abilities
    def HolyStrike(self, opponent):

        damage = int(self.attack_power * 1.5)

        opponent.health -= damage 

        print(f"{self.name} uses Holy Strike on {opponent.name} dealing bonus {damage} damage!")
        if opponent.health <= 0:

            print(f"{opponent.name} has been defeated!")
    
    def DivineShield(self):

        print(f"{self.name} uses Divine Shield, blocking the next incoming attack!")

# Create WyvernRider class
class WyvernRider(Character):
    def __init__(self, name):

        super().__init__(name, health=130, attack_power=38)

    # WyvernRider special abilities
    def DragonBreath(self, opponent):

        damage = int(self.attack_power * 1.4)

        opponent.health -= damage
        print(f"{self.name} uses Dragon Breath on {opponent.name} for {damage} damage!")
        if opponent.health <= 0:

            print(f"{opponent.name} has been defeated!")

    def WingBuffet(self, opponent):
        opponent.attack_power -= 5
        print(f"{self.name} uses Wing Buffet, reducing {opponent.name}'s attack power by 5!")


def create_character():

    print("Choose your character class:")

    print("1. Warrior")

    print("2. Mage")

    print("3. Archer") 

    print("4. Paladin")  

    print("5. Wyvern Rider")

    class_choice = input("Enter the number of your class choice: ")

    name = input("Enter your character's name: ")



    if class_choice == '1':

        return Warrior(name)

    elif class_choice == '2':

        return Mage(name)

    elif class_choice == '3':

        return Archer(name)

    elif class_choice == '4':

        return Paladin(name)

    else:

        print("Invalid choice. Defaulting to Warrior.")

        return Warrior(name)



def battle(player, wizard):

    while wizard.health > 0 and player.health > 0:

        print("\n--- Your Turn ---")

        print("1. Attack")

        print("2. Use Special Ability")

        print("3. Heal")

        print("4. View Stats")



        choice = input("Choose an action: ")



        if choice == '1':

            player.attack(wizard)

        elif choice == '2':

            player.special_ability(wizard)

        elif choice == '3':

            player.heal(wizard)

        elif choice == '4':

            player.display_stats()

        else:

            print("Invalid choice. Try again.")



        if wizard.health > 0:

            wizard.regenerate()

            wizard.attack(player)



        if player.health <= 0:

            print(f"{player.name} has been defeated!")

            break



    if wizard.health <= 0:

        print(f"Victory!The wizard {wizard.name} has been defeated by {player.name}!")



def main():

    player = create_character()

    wizard = EvilWizard("The Dark Wizard")

    battle(player, wizard)



if __name__ == "__main__":

    main()