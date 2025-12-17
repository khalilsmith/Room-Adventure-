#Main File: My Santa Game 

#The program skips over the fight scenes which is at the willis tower and at wringley field
#Need help implementing my ascii pictures 

#Import libraries
from time import sleep
from Place import Place
from FightSceneAgainstTheGrinch import *
from FightSceneAtTheWillisTower import *


#The supported vocabulary verbs 
VERBS = [ "run", "gaze", "pickup" ]
#The supported quit commands
QUIT_COMMANDS = [ "exit", "terminate", "goodbye"] 

#Creating the the places 
def popularChicago():
    
    #Creating a list of places to be used within the game
    #This will store all the places the user has visited
    #Places 1-9 are places within Chicago
    places = []

    #Creating the places to be referenced within the game
    p1 = Place("Museum of Science and Industry")
    p2 = Place("Soldier Field")
    p3 = Place("Navy Pier")
    p4 = Place("Millennium Park")
    p5 = Place("Willis Tower")
    p6 = Place("Michigan Avenue")
    p7 = Place("Gold Coast")
    p8 = Place("Lincoln Park Zoo")
    p9 = Place("Wrigley Field")
    
    #Place 1: Museum of Science and Industry
    p1.description = "You are starting at the Museum of Science and Industry, one of Chicago's most famous museums. You look around and see a giant snowflake fall from the sky and land next to what Santa would wear on his head. Something that keeps you warm covers one side of the snow flake making it hard for you to see."
    p1.addExit("north", p2)
    p1.addGrabbable("hat", "It’s worn on Santa's head, often in the winter to keep warm!")
    p1.addGrabbable("coat", "Santa might where this to keep out the cold and keep from dying of hypothermia!")
    p1.addItem("snowflake", "It is a snowy night in Chicago, proceed with caution.")
    p1.addTemp(True)
    places.append(p1)
    
    #Place 2: Soldier Field
    p2.description ="You are at Soldier Field, home of The Chicago Bears. You look around and see an oval shaped object with a white stripe running down the center next to Santa's flashing red sleigh."
    p2.addExit("north", p3)
    p2.addExit("south", p1)
    p2.addGrabbable("football", "This is what Soldier Field is known for and it is thrown during games often on a grassy field!")
    p2.addItem("santa_sleigh", "Santa's sleigh was abandoned at Soldier Field, nothing is there but a football and Santa's sleigh.")
    p2.addTemp(False)
    places.append(p2)
    
    #Place 3: Navy Pier
    #add another fight scene
    p3.description ="You are at Navy Pier, one of Chicago's famous attractions. You look around and see a giant chirstmas tree with bright lights on the tree, shiny decorations, and a glowing star at the top of the christmas tree. Also, you look around and see a giant farris wheel filled with people."
    p3.addExit("north", p4)
    p3.addExit("south", p2)
    p3.addGrabbable("topper", "It is something that goes at the top of a christmas tree and Santa might see it shining from the top of the tree!")
    p3.addGrabbable("ornaments", "It is something that you decorate the christmas tree with and it comes in all shapes and sizes, often shiny or glittery!")
    p3.addGrabbable("lights", "It is something that you decorate your house with and They twinkle and glow, sometimes in multiple colors!")
    p3.addItem("tree", "There is a well lit christmas tree with christmas lights on it. Retrieve the tree topper and christmas lights from the giant christmas tree.")
    p3.addItem("farris_wheel", "There is a giant farris wheel full of riders having a great time. Retrieve the ordiamemt from the farris wheel without causing a scene.")
    p3.addTemp(False)
    places.append(p3)
    
    #Place 4: Millennium Park
    p4.decription = "You are in Millinnium Park, home of the Cloud Gate(The Bean). You look around and see an iceskating rink where people are wearing shoes that stick into the ice. You look around and see Santa's reideers in which they have have natural grown accessories on their heads. Lastly, you look around and see an angry snowman stopping you from going to the next loaction."
    p4.addExit("north", p5)
    p4.addExit("south", p3)
    p4.addGrabbable("skate", "Santa might lace these up for a spin on the North Pole ice rink and It has a sharp edge on the bottom for gliding gracefully!")
    p4.addGrabbable("antler", "They grow on Santa's reindeers that pull Santa’s sleigh through the night!")
    p4.addItem("reideers", "Get on Santa's reideers to help guide you to the next destination")
    p4.addItem("iceskating_rink", "There is a iceskating rink with people skating. Retrieve an ice skate from the ice skating rink")
    p4.addItem("snowman", "There is an angry snowman stopping you from getting to the next loaction to save santa. Fight the snowman to get to the next location")
    p4.addTemp(True)
    places.append(p4)
    
    #Place 5: Willis Tower
    #Fight scene is located here 
    p5.description = "You are in the Willis Tower, Chicago's most famous tower. You look around and see a lot of shiny gold things that can ring, hanging shiny and sparkling christmas decorations, and something that keeps you warm is hanging on an elf statue."
    p5.addExit("north", p6)
    p5.addExit("south", p4)
    p5.addGrabbable("bell", "It is a christmas song and you would typically ring this! Also, Santa's sleigh is covered in these, jingling as he flies!")
    p5.addGrabbable("ornaments", "It is something that you decorate the christmas tree with and it comes in all shapes and sizes, often shiny or glittery!!")
    p5.addGrabbable("coat", "It keeps out the cold and keeps you from dying of hypothermia")
    p5.addItem = ("elf_statue", "While you are in the Willis Tower, you see an elf statue that will lead you to where Santa maybe. Keep the statue in mind as a clue when going to the next location")
    p5.addTemp(False)
    places.append(p5)
    
    #Place 6: Michigan Avenue
    p6.description = "You are on Michigan Avenue, one of the most famous streets in Chicago filled with up scale shops, historical landmarks, and cultural attractions. You look around and see white and red striped candy on each door, and little wrapped surprises left in front of each door. Lastly, you observe people walking around with something to keep them warm."
    p6.addExit("north", p7)
    p6.addExit("south", p5)
    p6.addGrabbable("candycane", "It is something that is very minty and you can use this as decoration!")
    p6.addGrabbable("gift", "This is something you give to someone!")
    p6.addGrabbable("coat", "Santa might wear this to keep out the cold and keep from dying of hypothermia")
    p6.addItem("doors", "On Michigan Avenue there are many historical landmarks with a variety of doors. These doors are not removable.")
    p6.addTemp(True)
    places.append(p6)
    
    #Place 7: Gold Coast
    p7.description = "You are at Gold Coast Chicago, one of Chicago's most famous towns filled with timeless charm and elegance. You look around and see something that you can shake and snow usually floats, a wooden figure that often wears a uniformc under the christmas decorations."
    p7.addExit("north", p8)
    p7.addExit("south", p6)
    p7.addGrabbable("globe", "It is something that you can shake and snow usually floats! Also, it’s made of glass and filled with water and glitter!")
    p7.addGrabbable("nutcraker", "Santa might leave this under the tree for someone who loves classic decor! Also, it’s a wooden figure that often wears a uniform!")
    p7.addItem("christmas_decorations", "On the streets of Gold Coast, there is a bunch of christmas decorations. These christmas decorations are not removable.")
    p7.addTemp(False)
    places.append(p7)
    
    #Place 8: Lincoln Park Zoo
    p8.description = "You are at the Lincoln Park Zoo, one of the most famous zoos in Chicago. You look around and see a christmas wreath with things that ring hanging on it at the entrance, and a holiday staple leaf assembly."
    p8.addExit("north", p9)
    p8.addExit("south", p7)
    p8.addGrabbable("mistletoe", "Its a holiday staple in all the Hallmark movies and you hang it above a doorway during the holidays!")
    p8.addGrabbable("bell", "It is a christmas song and you would typically ring this! Also, Santa's sleigh is covered in these, jingling as he flies!")
    p8.addItem("christmas_wreath", "There is a christmas wreath hanging at the entrance to the Lincoln Park Zoo. This christmas wreath is not removable")
    p8.addTemp(False)
    places.append(p8)
    
    #Plpace 9: Wrigley Field
    #Fight scene is located here
    
    p9.descrpition = "You are in Wringley Field, the home of the Chicago Cubs baseball team. You look around and see Santa on the jumbo screen next to something shaped like something Santa would wear on his feet with Santa's name on it. On the jumbo screen you see the Grinch tossing something you could hit with a bat and it can be caught with a glove, stopping you from resucing Santa."
    p9.addExit("south", p8)
    p9.addGrabbable("stocking", "It is something every person in your family has with their name on it, that is hung around Christmas time! Also, it’s shaped like something Santa would wear on his feet!")
    p9.addGrabbable("baseball", "This is what Wingley Field is known for, home of the Chicago White Soxs! Also, it’s hit with a bat and caught with a glove.")
    p9.addItem("grinch", "The grinch is standing in your way holding santa hostage. Fight the grinch to save santa once and for all")
    p9.addItem("jumbo_screen", "On the jumbo screen you see the grinch holding Santa hostage and Santa pleading for your help.")
    p9.addTemp(False)
    places.append(p9)
    
    #Set place 1 as the current place at the beginning of the game
    currentPlace = p1

    return places, currentPlace


# MAIN
# START THE GAME!!!
#Creating an empty list to add inventory to
inventory = []
#Adding the places to the game
places, currentPlace = popularChicago()

#Introduction
print("WELCOME TO MY ROOM ADVENTURE GAME!!!")



while(True):
    print(f"Current place is {currentPlace.name}.")
    print(f"The available exits are {[exit for exit in currentPlace.exits]}")
    print("Instructions: Read the descriptions for clues on what items you can pickup or gaze at!")
    status = "{}\nWhile on your journey through this game, you are carrying a personal sack that has: {}\n".format(currentPlace, inventory)

    #If the current room is None, the player is captured
    #If the player goes south while at the Museum of Science and Industry
    #If the plater goes north while at Wringley Field
    if (currentPlace == None):
        print("GAME OVER")
        #captured()
        break
    print("=" * 80)
    print(status)
    
    #Asking the user for valid verbs and valid nouns
    action = input("What would like to explore?")
    
    action = action.lower().strip()
    #Exit the game when the player wants to quit because its too hard (supports quit, exit, and bye)
    if (action in QUIT_COMMANDS):
        print("YOU DECIDED TO LEAVE THE GAME BECAUSE IT WAS TOO HARD")
        break
    
    response = "Try again. Try a verb or a noun. Valid verbs are {}.".format(",".join(VERBS))
    words = action.split()
    if (len(words) == 2):
        verb = words[0].strip()
        noun = words[1].strip()
        if (verb in VERBS):
            if (verb == "run"):
                response = "You can't run in that direction."
                if (noun in currentPlace.exits):
                    i = currentPlace.exits.index(noun)
                    #Giving the player a hint if their inventory is less than 5 itens to grab more items
                    if (currentPlace.name == "Lincoln Park Zoo" and noun == "north" and len(inventory) < 5) or (currentPlace.name == "Millennium Park" and noun == "north" and len(inventory) < 5):
                        response = "Maybe you would want to grab enough items???"
                    elif currentPlace.name == "Lincoln Park Zoo" and noun == "north" and len(inventory) >= 5:
                        currentPlace = currentPlace.exitLocations[i]
                        response = "You ran {} and entered another place. Get ready to fight for your life against the angry snowman!".format(noun)
                        gameStart = start(inventory)
                        fightseq(gameStart[0], gameStart[1], gameStart[2])
                        #Calling the fight sequence when the player runs to Wringley Field
                    elif currentPlace.name == "Lincoln Park Zoo" and noun != "north" :
                        currentPlace = currentPlace.exitLocations[i]
                        response = "You ran {} and entered another place.".format(noun)
                    elif currentPlace.name == "Millennium Park" and noun == "north" and len(inventory) >= 5:
                        currentPlace = currentPlace.exitLocations[i]
                        response = "You ran {} and entered another place. Santa needs your help, get ready to defeat the Grinch to save Christmas!".format(noun)
                        startGame = start(inventory)
                        fightseq(startGame[0], startGame[1], startGame[2])
                    elif currentPlace.name == "Millennium Park" and noun != "north" :
                        currentPlace = currentPlace.exitLocations[i]
                        response = "You ran {} and entered another place.".format(noun)
                    elif currentPlace.name != "Millennium Park" and currentPlace.name != "Lincoln Park Zoo":
                        currentPlace = currentPlace.exitLocations[i]
                        response = "You ran {} and entered another place.".format(noun)
                    
                    if not currentPlace.warm and "coat" in inventory:
                        response = ("Good thing you have a coat, the temperature is about to drop!")
                    elif not currentPlace.warm and "coat" not in inventory:
                        print("You died of hypothermia because you froze!!\n")
                        print("START OVER")
                        break
                    else:
                        print("It is a warm place so you don't even need a coat, but good thing you have it just in case!")
                    
            elif (verb == "gaze"):
                response = "Don't think about touching or gazing at that item"
                if (noun in currentPlace.items):
                    i = currentPlace.items.index(noun)
                    response = currentPlace.itemDescriptions[i]
                if (noun in currentPlace.grabbables):
                    i = currentPlace.grabbables.index(noun)
                    response = currentPlace.grabbablesDescriptions[i]
            elif (verb == "pickup"):
                response = f"You can't pickup {noun} in this room!"
                if (noun in currentPlace.grabbables and noun not in inventory):
                    # get its index
                    i = currentPlace.grabbables.index(noun)
                    # add the grabbable item to the player's inventory
                    inventory.append(currentPlace.grabbables[i])
                    # set the response (success)
                    response = "You pickup {}.".format(noun)
                    
    if (currentPlace != None):
        print("=" * 80)
        print(response)
    









    