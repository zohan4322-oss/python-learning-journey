class GameCharacter:
    def __init__(self, name, health, level):
        self.name = name
        self.level = level
        self.__health = health
    def display(self):
        print("The name of player is: ",self.name)
        print("Current level is: ",self.level)
        print("Health of player is: ",self.__health)
    def get_health(self):
        return self.__health
    def set_health(self,new_health):
        if 0 <= new_health <= 100:
            self.__health=new_health
            print("New health of the player is: ",new_health)
        else:
            print("Invalid health is entered!")
    def take_damage(self, amount):
        if amount <= 0:
            print("Invalid damage amount!")
            return

        self.__health -= amount

        if self.__health < 0:
            self.__health = 0
    def heal(self, amount):
        if amount <= 0:
            print("Invalid healing amount!")
            return

        self.__health += amount

        if self.__health > 100:
            self.__health = 100
char1=GameCharacter("Warrior",100,5)
char2=GameCharacter("Mage",70,8)
char3=GameCharacter("Archer",85,6)
char1.display()   
char2.display()        
char3.display()   
char1.take_damage(30)
char2.take_damage(90)           
char3.heal(20)
char1.display()   
char2.display()        
char3.display() 
char1.set_health(120)
char2.set_health(-20)
char3.set_health(95)
char1.display()   
char2.display()        
char3.display()

