#Fight Scene At The Willis Tower 
###########################################################################################
#Importing random 
import random
from ReindeerAsciiArt import reindeer

#Creating my character list
class Character:
    #The constructor for the character class
    def __init__(self, name, scars, strength):
        self.name = name
        self.scars = scars
        self.strength = strength
        
    
    
    #Craeting a subroutine for when the user attacks or when the Angry Snowman attacks 
    def attack(self, other):
        #When the user attacks the Angry Snowman, the Angry Snowman scars increase
        other.scars += 5
        #When the user attacks the Angry Snowman, the user's strength increase
        self.strength += 5
        #When the user attacks the Angry Snowman, the Angry Snowman strength decrease
        other.strength -= 5
        #Printing who attacked who and the increase of the scars of the Angry Snowman
        print(f"{self.name} attacked {other.name}")
        print(f"{other.name}'s scars increased to {other.scars}.")
        
    #Creating a subroutine for when the user defends or when the Angry Snowman defends
    def defend(self, other):
        #If the Angry Snowman attacks and the user defends, the user's strength decrease
        self.strength -= 5
        #If the Angry Snowman attacks and the user defends, the Angry Snowman strength increases
        other.strength += 5
        #If the Angry Snowman attacks the user, the user's scars increase
        self.scars += 5
        print(f"{self.name} is in defense mode while they are being attacked by {other.name}")
        print(f"{self.name} has lost 5 in strength and gained 10 scars.")
        print(f"{other.name} has gained 5 in strength")
    
    #Creating a subroutine that checks if the players are still alive 
    def alive(self):
        #If the user gains more than 25 scars they are no longer alive 
        return self.scars <= 25
        
    #Returning the name of the user when the user input a name 
    def __str__(self):
        return (self.name)
###########################################################################################
#Creating a subroutine outside the class to start the game
def start(inventory):
    #Input statement to as for the user's name
    #This is one of the players 
    name = input("Enter your name: ")
    #Welcome statememt for when the fight is called as the user enters The Willis Tower
    print(f"Welcome to The Willis Tower {name}! You have now entered a battle zone. In order to go to the next place defeat the Angry Snowman!")
    #Creating the user character with their strength and scars 
    userCharacter = Character(f"{name}", 0, 100)
    #Creating the Angry Snowman character with their strength and scars
    #Only one opponent being the Angry Snowman
    angry_SnowmanCharacter = Character("Angry Snowman", 0, 50)
    #Returning the characters created and the inventory from the main file
    return userCharacter, angry_SnowmanCharacter, inventory
        
########################################################################################### 
#Staring the main fight scene 
def fightseq(userCharacter, angry_SnowmanCharacter, inventory):
    #Creating the round counter
    round_counter = 1
    #Creating a list for when the user character chooses to attack or defend each round
    userchoices = []
    #Creating a while loop that will run as long as both characters are alive
    
    #Starts the user off as a winner in the beginning 
    youWin = True
    
    while userCharacter.alive() and angry_SnowmanCharacter.alive():
        #Print the round format
        print(f"-Round {round_counter}-")
        #Printing what items the user character has left 
        print(f"{userCharacter.name} you have these items in their inventory: {inventory}")
        #If statement that will run if both characters strength is above 0
        if userCharacter.strength > 0 and angry_SnowmanCharacter.strength > 0:
            #If the user chooses to attack and the number of times the user attacked is above 3 the game starts over
            if userchoices.count("a") > 3:
                #Print statement you will get when the user attacks to many times 
                print("You lost. You have attacked to many times and now you will never go to the next place.")
                #This is a statement that the user would lose and makes the youWin statement false
                youWin = False
                break
            #If the user chooses to attack, this is the third time their attacking, and its the third round
            elif userchoices.count("a") == 3 and round_counter >= 3:
                #Print statement with a hint
                print("Maybe you want to defend some more.")
                
            #If the user chooses to attack and its less than 2 times and the round is greater of less than three
            elif userchoices.count("a") < 2 and round_counter >= 3:
                #Print statement to give the player a hint
                print("You have the option to a or d.")
                
            #If the user chooses to defend two times 
            elif userchoices.count("d") == 2 :
                #Print statement to give the user a hint
                print("Gain some momentum and attack!")
                
            #If the user chooses to defend less than two times the game starts over  
            elif userchoices.count("d") > 2:
                print("You lost. You are way too defensive, know how to attack")
                #This is a statement that the user would lose and makes the youWin statement false
                youWin = False
                break
            
            #Asks the user if they would like to attack or defend
            userChoice = input("Do you want to (a)ttack or (d)efend? ")
            
            #Making sure the input of the user is either a or d
            #If not asking the questions again to the user
            if not (userChoice in ["a", "d"]):
                continue
            #Adds the user choice to a list
            userchoices.append(userChoice)
            #The Angry Snowman is randomly choosing to defend or attack
            angry_SnowmanAction = random.choice(["a", "d"])
            #Printing what both users decided to do 
            print(f"{userCharacter} choose to {userChoice} and the {angry_SnowmanCharacter} choose to {angry_SnowmanAction}")
                

            
            #If statement for when teh user decides to attack
            if userChoice == "a":
                userAction = "attack"
                #Printing the decision of the user
                print(f"{userCharacter} is attacking the Angry Snowman and the Angry Snowman has choosen to {angry_SnowmanAction}!")
                #Checking if the user has anymore grabbables to throw at the Angry Snowman
                if not inventory:
                    #Print statement for when the user has no more grabbables left to throw
                    print(f"You have no grabbables left to throw! The Angry Snowman has defeated you! You will never go to the next place!")
                    return
                #Starting the inventory from the first item in the list
                item = inventory[0]
                #Everytime the user throw an item it will be removed from the inventory list
                inventory.remove(inventory[0])
                print(f"You threw {item} at the Angry Snowman")
                #Calling the attack subroutine for when the user is attacking the Grinch
                userCharacter.attack(angry_SnowmanCharacter)
                #If statement for when the user and the Grinch attack each other
                if angry_SnowmanAction == "a":
                    print("The Angry Snowman has decided to attack you!!")
                    #Calling the attack routine for the Angry Snowman is attacking the user
                    angry_SnowmanCharacter.attack(userCharacter)
                    #Adds a count after this round is over
                    round_counter+=1 
                #Else the Angry Snowman is defending against the user's attack    
                else:
                    print("The Angry Snowman has decided to defend against your firepower")
                    #Calls the defend subroutine for when the Grinch is defending 
                    angry_SnowmanCharacter.defend(userCharacter)
                    #Adds a count after this round is over
                    round_counter+=1
                    
                
           
            #Else the user is defendning against the Angry Snowman's attack
            #I am not making it possible for the Angry Snowman and the user to defend at the same time 
            else:
                #If statement for when the user is defending against the Angry Snowman's attack
                if angry_SnowmanAction == "(a)ttack":
                     #If the user is defedning against the Angry Snowman's attack, the user's strength decreases
                     userCharacter.strength -= 5
                     #If the user is defedning against the Angry Snowman's attack, the user's scars increases
                     userCharacter.scars += 5
                     #If the user is defedning against the Angry Snowman's attack, the Grinch's strength increases
                     angry_SnowmanCharacter.strength += 5
                     print("The Angry Snowman is attacking {userCharacter.name}. The Angry Snowman has gained 5 in stregnth.")
                     print("{userCharacter} has lost 5 in strength and gained 5 scars.")
                     #Adds a count after this round is over
                     round_counter+=1
            #Prints the amount of strength and scars both players have left
            #Prints the inventory the user has left 
            print(f"{userCharacter.name} has {userCharacter.strength} strength left, and has {userCharacter.scars} scars after this round.")
            print(f"{angry_SnowmanCharacter.name} has {angry_SnowmanCharacter.strength} strength left, and has {angry_SnowmanCharacter.scars} scars after this round.")
            print(f"{userCharacter.name} you have {inventory} left!!")
    #Making a if statement to make sure the print statement only prints when the user wins 
    if youWin == True:
        print("Congratulations! You have defeated the Angry Snowman and now you can go to the next place!")
        reindeer()
         
            
            
            
            
            
            
            
            
       
