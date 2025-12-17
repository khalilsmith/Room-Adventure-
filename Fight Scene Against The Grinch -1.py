#Fight Scene

#Importing random 
import random

#Creating my character list
class Character:
    #The constructor for the character class
    def __init__(self, name, scars, strength):
        self.name = name
        self.scars = scars
        self.strength = strength
        
    
    
    
    def attack(self, other):
        #When the user attacks the grinch, the snowman's scars increase
        other.scars += 10
        #When the user attacks the grinch, the user's strength increase
        self.strength += 10
        other.strength -= 10
        
        print(f"{self.name} attacked {other.name} for {damage:.2f} damage!")
        print(f"{other.name}'s scars increased to {other.scars}.")
        
    #Should the name be self or userCharacter if its being called in the subroutine?
    def defend(self, other):
        self.strength -= 10
        other.strength += 10
        self.scars += 10
        print(f"{self.name} is in defense mode while they are being attacked by the {other.name}")
        print(f"{self.name} has lost 10 in strength and gained 10 scars.")
        print(f"{other.name} has gained 10 in strength")
    
  
    def alive(self):
        #If the user gains more than 50 scars they are no longer alive 
        return self.scars <= 50
        
    #Do I still need this statement because the fight is only between two people?
    def __str__(self):
        return (self.name + " is a fighting {grinchCharacter.name}")


def start(): #Would not need to choose a class because the user is fighting as themselves
    name = input("Enter your name: ")
    #Calls the fight when the user enters Wringley Field
    print("Welcome to Wringley Field {name}! You have now entered a battle zone. In order to rescue Santa defeat the evil snowman!")
    #Creating the user character with their strength 
    userCharacter = Character("{name}", 0, 200, 1.2, 150)
    #Creating the opponent character with their strength
    #Only one opponent being the grinch
    #Do I still need numbers for defend and attack because these numbers won't be affected 
    grinchCharacter = Character("Grinch", 0, 100, 0.6, 75)
    return userCharacter, grinchCharacter
        
 

def fightseq(userCharacter, grinchCharacter):
    round_counter = 1
    userchoices = []
    #The grabbables from the places the user explore throughout their journey
    inventory = ["santa_Hat", "football", "tree_Topper", "ordiament", "christmas_Lights", "ice_Skate", "reindeer_Antler", "jingle_Bell", "ordiament", "candy_Cane", "gift", "snow_Globe", "nutcracker", "mistletoe", "bell", "stocking", "baseball"]
    while userCharacter.alive() and grinchCharacter.alive():
        print(f"-Round {round_counter}-")
        print(f"{userCharacter.name} have these items in their inventory: {inventory}")
        if userCharacter.strength > 0 and grinchCharacter.strength > 0:
            
            if userchoices.count("a") > 3:
                print("gamne over you have atacjed way tpo  many ties, try defending more")
                break
            elif userchoices.count("a") == 3 and round_counter >= 3:
                print("Maybe do some defense???")
            elif userchoices.count("a") < 2 and round_counter >= 3:
                print("You can maybe go for both a or d???")
            elif userchoices.count("d") == 2 :
                print("Time to attack????")
            elif userchoices.count("d") > 2:
                print("You are way too defensive, know to atatack.. ")
                break
            
            
            
            userChoice = input("Do you want to (a)ttack or (d)efend? ")
            print(f"{userChoice}")
            if not (userChoice in ["a", "d"]):
                continue
            userchoices.append(userChoice)
            grinchAction = random.choice(["a", "d"])
            
                

            
            
            if userChoice == "a":
                userAction = "attack"
                print(f"{userCharacter} is attacking the grinch and the Grinch has choosen to {grinchAction}!")
                if not inventory:
                    print(f"You have no grabbables left to throw! The grinch has defeated you! Santa is captured forever!")
                    return
                item = inventory[0]
                inventory.remove(inventory[0])
                print("You threw {item} at the grinch")
                userCharacter.attack(grinchCharacter)
        
                if grinchAction == "a":
                    print("The grinch has decided to attack you!!")
                    grinchCharacter.attack(userCharacter)
                    round_counter+=1 
                    
                else:
                    print("The grinch has decided to defend against your firepower")
                    grinchCharacter.defend(userCharacter)
                    round_counter+=1
                    
                
            #Finishes the argumement for when the user chooses to defend
            #The only option for the grinch in this option is to attack because at the begining I made it impossible for both characters to attack at the same time 
            else:
                if grinchAction == "(a)ttack":
                     userCharacter.strength -= 10
                     userCharacter.scars += 10
                     grinchCharacter.strength += 10
                     print("The grinch is attacking {userCharacter.name}. The grinch has gained 10 in stregnth.")
                     print("{userCharacter} has lost 10 in strength and gained 10 scars.")
                     round_counter+=1
            print("{userCharacter.name} has {userCharacter.strength} strength left, and has {userCharacter.scars} after this round.")
            print("{grinchCharacter.name} has {grinchCharacter.strength} strength left, and has {grinchCharacter.scars} after this round.")
            print("{userCharacter.name} have {inventory} left!!")
            
    print("Congragulations! You have defeated the grinch and has recued Santa! Christmas is saved!")
            
            
            
            
            
            
            
            
            
            
            
       