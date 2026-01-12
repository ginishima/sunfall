import random, inquirer, csv
from SunfallFunctions import *

if __name__ == '__main__':
    print("""             
                                       -_/\_-
                                       -\__/-
                         ____         __   ___  ___
                        |____  |   | |  | |__  |___| |    |
                         ____| |___| |  | |    |   | |___ |___""")
    bootmenu = [inquirer.List( 'Start Menu', message="Select an option", choices=["New", "Load", "Quit"],),]
    boot = inquirer.prompt(bootmenu)

    while True:
        if boot['Start Menu'] == 'Load': # Load a saved game
            locdict = {}
            inventorydict = {}
            questNamedict = {}
            questNumberdict = {}
            arenadict = {}
            with open("save1stats.csv") as l:
                reader = csv.reader(l)
                for row in reader:
                    if len(row) == 0:
                        pass
                    else:
                        player = Player(*row)
            with open('save1inventory.csv', 'r') as l3:
                reader = csv.reader(l3)
                for row in reader:
                    inventorydict[row[0]] = int(row[1]) # Assigning keys to their values in the csv file
            with open('save1questname.csv', 'r') as l4:
                reader = csv.reader(l4)
                for row in reader:
                    questNamedict[row[0]] = row[1] # Assigning keys to their values in the csv file
            with open('save1questnumber.csv', 'r') as l5:
                reader = csv.reader(l5)
                for row in reader:
                    questNumberdict[row[0]] = int(row[1]) # Assigning keys to their values in the csv file
            with open('save1arena.csv', 'r') as l6:
                reader = csv.reader(l6)
                for row in reader:
                    arenadict[row[0]] = int(row[1]) # Assigning keys to their values in the csv file
            break

        elif boot['Start Menu'] == 'New': # Start a new game
            # Sets up player stats as Level 1
            playername = input("Please type the name of your character, then press [Enter]:\n*OR* press [Enter] to accept the default character name of Brynn.\n").strip() # Player enters their char's name
            if playername == '':
                playername = 'Brynn' # Default name, tribute for a passed dog of a friend
            player = Player(playername, 'Under Heaven Inn', 1, 40, 40, 15, 15, 0, 15, 15, 0, 5, 8, 0, 0, 'Commoner Clothing', 0, 0, 'Iron Longsword', 5, 5, 0, 0, 0, 'No', 30, 0, 0, 'None', 'Normal', 'Normal')
            inventorydict = {'Potion' : 1, 'Ether' : 0} # Used for misc inventory items and currency
            questNamedict = {'Quest Item' : 'None', 'Player Home' : 'No'} # Holds quest items, also holds player home ownership status
            questNumberdict = {'Quests' : 0, 'Quest Amount' : 0, 'Quest Pay' : 0} # Holds number related quest things
            arenadict = {'Matches Won' : 0} # arena dict for tracking arena stats for player
            diffmenu = [inquirer.List( 'Difficulty Menu', message="Would you like to play on Normal or Easy mode? Easy mode increases player defense. ", choices=["Normal", "Easy"],),]
            diffchoice = inquirer.prompt(diffmenu)
            if diffchoice['Difficulty Menu'] == 'Normal':
                player.difficulty = 'Normal'
            else:
                player.difficulty = 'Easy'

            input("""\nYou cross the large stone gate into the 'Stone Quarter' of Archades. Archades is the capitol of the Grand Archadian Empire, you happen to
be in the filthiest part of the sprawling stone metropolis. You are in the 'slums', as it were. Towers of stone and glass dot the 'skyscape', where it isn't just
blocks of stone overhead. There is an awful stench around you that you can't quite place. This area has a way of making you feel like a caged animal, despite
there being gates to the outside in the east and the west. You arrive at a lively, but run down, Tavern in the lower levels of Archades called "The Under Heaven Inn". 
There are people playing cards around you, a board with various requests from the local populace, and a ragged-clothed bard singing in the corner.

A hooded figure bumps into you as you enter the Tavern. You now hold a hastily scrawled note in your hands:
                     ________
                   _/        \____
                  | Meet me       \__
                  |    in Stonebridge\_ 
                   \_/\____/-_|\_______|
                   
                  
Press [Enter] to continue.\n""")
            break
        
        elif boot['Start Menu'] == 'Quit':
            exit()

    # Main Code
    while int(player.health) > 0: # Always running until quit cmd is given by the user in choices or player death
        player.level = int(player.level)               # 1
        player.health = int(player.health)             # 2
        player.max_health = int(player.max_health)     # 3
        player.magic = int(player.magic)               # 4
        player.max_magic = int(player.max_magic)       # 5
        player.ap = int(player.ap)                     # 6
        player.max_ap = int(player.max_ap)             # 7
        player.atk = int(player.atk)                   # 8
        player.magatk = int(player.magatk)             # 9
        player.defense = int(player.defense)           # 10
        player.extradefense = int(player.extradefense) # 11
        player.extradamage = int(player.extradamage)   # 12
        player.extramagic = int(player.extramagic)     # 13
        player.magcost = int(player.magcost)           # 14
        player.experience = int(player.experience)     # 15
        player.renown = int(player.renown)             # 16
        player.gold = int(player.gold)                 # 17
        player.mainquest = int(player.mainquest)       # 18
        player.ap_focus = int(player.ap_focus)         # 19
        player.magic_focus = int(player.magic_focus)   # 20
        player.apcost = int(player.apcost)             # 21

        if player.difficulty == "Easy":
            player.extradefense = player.level
        else:
            player.extradefense = 0

        if player.experience >= 300 and player.level == 1: # Level up to 2
            player.levelstatus = 'Level Up'
                
        if player.experience >= 900 and player.level == 2: # Level up to 3
            player.levelstatus = 'Level Up'
                
        if player.experience >= 2700 and player.level == 3: # level up to 4
            player.levelstatus = 'Level Up'
            
        if player.experience >= 6500 and player.level == 4: # level up to 5
            player.levelstatus = 'Level Up'
        
        if player.experience >= 14000 and player.level == 5: # level up to 6
            player.levelstatus = 'Level Up'

        if player.experience >= 23000 and player.level == 6: # level up to 7
            player.levelstatus = 'Level Up'
        
        if player.experience >= 34000 and player.level == 7: # level up to 8
            player.levelstatus = 'Level Up'
        
        if player.experience >= 48000 and player.level == 8: # level up to 9
            player.levelstatus = 'Level Up'
        
        if player.experience >= 64000 and player.level == 9: # level up to 10
            player.levelstatus = 'Level Up'

        if player.experience >= 85000 and player.level == 10: # Level up to 11
            player.levelstatus = 'Level Up'

        if player.experience >= 100000 and player.level == 11: # Level up to 12
            player.levelstatus = 'Level Up'

        if player.experience >= 120000 and player.level == 12: # Level up to 13
            player.levelstatus = 'Level Up'

        if player.experience >= 140000 and player.level == 13: # Level up to 14
            player.levelstatus = 'Level Up'
            
        if player.experience >= 165000 and player.level == 14: # Level up to 15
            player.levelstatus = 'Level Up'

        if player.levelstatus == 'Level Up': # Level up code block
            player.level += 1
            player.max_health += 5
            player.health = player.max_health # Restore player health upon leveling
            levelmenu = [inquirer.List( 'Level Menu', message=f"You leveled up to level {player.level}! Health + 5! Choose a focus: (+5/+2)", choices=[f"Action Points : {player.max_ap}", f"Magic : {player.max_magic}"],),]
            levelchoice = inquirer.prompt(levelmenu)

            if levelchoice['Level Menu'] == f"Action Points : {player.max_ap}": # Player chooses to increase AP more than MP
                confirmmenu = [inquirer.List( 'Confirm Menu', message="Action Points prioritized (+5). Are you sure? Selecting no will apply +5 to Magic.", choices=["Yes", "No"],),]
                confirmchoice = inquirer.prompt(confirmmenu)

                if confirmchoice['Confirm Menu'] == 'Yes': # AP Pri
                    player.ap_focus += 1
                    if player.ap_focus == 2:
                        input("The Guard ability has been unlocked! It raises your defense by + 2 for the duration of combat when used. Press [Enter] to continue.\n")
                    elif player.ap_focus == 7:
                        input("The Double Slash ability has been unlocked! It lets you attack an enemy twice in a turn. Press [Enter] to continue.\n")
                    player.max_ap += 5 # Adds 5 AP
                    player.ap = player.max_ap # Restores Action points to max
                    player.max_magic += 2 # Adds 2 MP
                    player.magic = player.max_magic # restores player magic upon leveling up
                    levelmenu2 = [inquirer.List( 'Level Menu', message="Action Points prioritized. Choose a focus: (+2/+1)", choices=[f"Attack : {player.atk}", f"Magic Attack : {player.magatk}"],),]
                    levelchoice2 = inquirer.prompt(levelmenu2)

                    if levelchoice2['Level Menu'] == f"Attack : {player.atk}":
                        confirmmenu = [inquirer.List( 'Confirm Menu', message="Attack prioritized (+2). Are you sure? Selecting no will apply +2 to Magic Attack.", choices=["Yes", "No"],),]
                        confirmchoice = inquirer.prompt(confirmmenu)

                        if confirmchoice['Confirm Menu'] == 'Yes':
                            player.atk += 2
                            player.magatk += 1
                            print("Attack prioritized.\n")
                
                        else:
                            player.atk += 1
                            player.magatk += 2
                            print("Magic Attack prioritized.\n")

                    else: 
                        confirmmenu = [inquirer.List( 'Confirm Menu', message="Magic Attack prioritized (+2). Are you sure? Selecting no will apply +2 to Attack.", choices=["Yes", "No"],),]
                        confirmchoice = inquirer.prompt(confirmmenu)

                        if confirmchoice['Confirm Menu'] == 'Yes':
                            player.atk += 1
                            player.magatk += 2
                            print("Magic Attack prioritized.\n")

                        else:
                            player.atk += 2
                            player.magatk += 1
                            print("Attack prioritized.\n")
                
                else: # MP Pri
                    player.magic_focus += 1
                    if player.magic_focus == 3: # lvl 4
                        input("Windblade has been unlocked! It can deal high damage and execute enemies, but costs high MP (7). Press [Enter] to continue.\n")
                    elif player.magic_focus == 7: # lvl 8
                        input("Thunderclap has been unlocked! It can deal high damage and stun enemies, but costs moderate MP (6). Press [Enter] to continue.\n")
                    player.max_ap += 2 # Adds 2 AP
                    player.ap = player.max_ap # Restores Action points to max
                    player.max_magic += 5 # Adds 5 MP
                    player.magic = player.max_magic # restores player magic upon leveling up
                    levelmenu2 = [inquirer.List( 'Level Menu', message="Magic prioritized (+5). Choose a focus: ", choices=[f"Attack : {player.atk}", f"Magic Attack : {player.magatk}"],),]
                    levelchoice2 = inquirer.prompt(levelmenu2)

                    if levelchoice2['Level Menu'] == f"Attack : {player.atk}":
                        confirmmenu = [inquirer.List( 'Confirm Menu', message="Attack prioritized (+2). Are you sure? Selecting no will apply +2 to Magic Attack.", choices=["Yes", "No"],),]
                        confirmchoice = inquirer.prompt(confirmmenu)

                        if confirmchoice['Confirm Menu'] == 'Yes':
                            player.atk += 2
                            player.magatk += 1
                            print("Attack prioritized.\n")
                
                        else:
                            player.atk += 1
                            player.magatk += 2
                            print("Magic Attack prioritized.\n")

                    else:
                        confirmmenu = [inquirer.List( 'Confirm Menu', message="Magic Attack prioritized (+2). Are you sure? Selecting no will apply +2 to Attack.", choices=["Yes", "No"],),]
                        confirmchoice = inquirer.prompt(confirmmenu)

                        if confirmchoice['Confirm Menu'] == 'Yes':
                            player.atk += 1
                            player.magatk += 2
                            print("Magic Attack prioritized.\n")

                        else:
                            player.atk += 2
                            player.magatk += 1
                            print("Attack prioritized.\n")

            else: # Otherwise, they prioritize MP
                confirmmenu = [inquirer.List( 'Confirm Menu', message="Magic prioritized (+5). Are you sure? Selecting no will apply +5 to Action Points.", choices=["Yes", "No"],),]
                confirmchoice = inquirer.prompt(confirmmenu)

                if confirmchoice['Confirm Menu'] == 'Yes': # MP Pri
                    player.magic_focus += 1
                    if player.magic_focus == 3: # lvl 4
                        input("Windblade has been unlocked! It can deal high damage and execute enemies, but costs high MP (7). Press [Enter] to continue.\n")
                    elif player.magic_focus == 7: # lvl 8
                        input("Thunderclap has been unlocked! It can deal high damage and stun enemies, but costs moderate MP (6). Press [Enter] to continue.\n")
                    player.max_ap += 2 # Adds 2 AP
                    player.ap = player.max_ap # Restores player AP upon levling up
                    player.max_magic += 5 # Adds 5 MP
                    player.magic = player.max_magic # restores player magic upon leveling up
                    levelmenu2 = [inquirer.List( 'Level Menu', message="Magic prioritized (+5). Choose a focus: ", choices=[f"Attack : {player.atk}", f"Magic Attack : {player.magatk}"],),]
                    levelchoice2 = inquirer.prompt(levelmenu2)

                    if levelchoice2['Level Menu'] == f"Attack : {player.atk}":
                        confirmmenu = [inquirer.List( 'Confirm Menu', message="Attack prioritized (+2). Are you sure? Selecting no will apply +2 to Magic Attack.", choices=["Yes", "No"],),]
                        confirmchoice = inquirer.prompt(confirmmenu)

                        if confirmchoice['Confirm Menu'] == 'Yes':
                            player.atk += 2
                            player.magatk += 1
                            print("Attack prioritized.\n")
                
                        else:
                            player.atk += 1
                            player.magatk += 2
                            print("Magic Attack prioritized.\n")

                    else:
                        confirmmenu = [inquirer.List( 'Confirm Menu', message="Magic Attack prioritized (+2). Are you sure? Selecting no will apply +2 to Attack.", choices=["Yes", "No"],),]
                        confirmchoice = inquirer.prompt(confirmmenu)

                        if confirmchoice['Confirm Menu'] == 'Yes':
                            player.atk += 1
                            player.magatk += 2
                            print("Magic Attack prioritized.\n")

                        else:
                            player.atk += 2
                            player.magatk += 1
                            print("Attack prioritized.\n")

                else: #AP Pri
                    player.ap_focus += 1
                    if player.ap_focus == 2: # Lvl 3
                        input("The Guard ability has been unlocked! It raises your defense by + 2 for the duration of combat when used. Press [Enter] to continue.\n")
                    elif player.ap_focus == 7: # lvl 8
                        input("The Double Slash ability has been unlocked! It lets you attack an enemy twice in a turn. Press [Enter] to continue.\n")
                    player.max_ap += 5 # Adds 5 AP
                    player.ap = player.max_ap # Restores player AP upon levling up
                    player.max_magic += 2 # Adds 2 MP
                    player.magic = player.max_magic # restores player magic upon leveling up
                    levelmenu2 = [inquirer.List( 'Level Menu', message="Action Points prioritized (+5). Choose a focus: (+2/+1)", choices=[f"Attack : {player.atk}", f"Magic Attack : {player.magatk}"],),]
                    levelchoice2 = inquirer.prompt(levelmenu2)

                    if levelchoice2['Level Menu'] == f"Attack : {player.atk}":
                        confirmmenu = [inquirer.List( 'Confirm Menu', message="Attack prioritized (+2). Are you sure? Selecting no will apply +2 to Magic Attack.", choices=["Yes", "No"],),]
                        confirmchoice = inquirer.prompt(confirmmenu)

                        if confirmchoice['Confirm Menu'] == 'Yes':
                            player.atk += 2
                            player.magatk += 1
                            print("Attack prioritized.\n")
                
                        else:
                            player.atk += 1
                            player.magatk += 2
                            print("Magic Attack prioritized.\n")

                    else:
                        confirmmenu = [inquirer.List( 'Confirm Menu', message="Magic Attack prioritized (+2). Are you sure? Selecting no will apply +2 to Attack.", choices=["Yes", "No"],),]
                        confirmchoice = inquirer.prompt(confirmmenu)

                        if confirmchoice['Confirm Menu'] == 'Yes':
                            player.atk += 1
                            player.magatk += 2
                            print("Magic Attack prioritized.\n")

                        else:
                            player.atk += 2
                            player.magatk += 1
                            print("Attack prioritized.\n")
            
            player.levelstatus = 'Normal' # Reverts status back to normal
            # Input statement to show player a summary of their choices
            input(f"""Summary of increases:
                  
Health = {player.max_health}
Magic = {player.max_magic}
Action Points = {player.max_ap}
Attack = {player.atk}
Magic Attack = {player.magatk}

Press [Enter] to continue.\n""")

        # All Weapons in game and their associated values
        weapons = {'Iron Longsword' : {'Damage' : 0, 'Cost' : 5, 'Price' : 0}, 'Steel Longsword' : {'Damage' : 1, 'Cost' : 5, 'Price' : 100}, 
        'Silver Longsword' : {'Damage' : 3, 'Cost' : 5, 'Price' : 350}, 'Mythril Longsword' : {'Damage' : 6, 'Cost' : 5, 'Price' : 1000},
                   
        'Steel Mace' : {'Damage' : 2, 'Cost' : 6, 'Price' : 135}, 'Silver Mace' : {'Damage' : 4, 'Cost' : 6, 'Price' : 400},
        'Mythril Mace' : {'Damage' : 7, 'Cost' : 6, 'Price' : 1350},
                   
        'Steel Greatsword' : {'Damage' : 4, 'Cost' : 8, 'Price' : 210}, 'Silver Greatsword' : {'Damage' : 6, 'Cost' : 8, 'Price' : 635},
        'Mythril Greatsword' : {'Damage' : 9, 'Cost' : 8, 'Price' : 1700}}

        # All magic weapons in game *** Damage being the increase in magic attack, cost being the increase in mana cost
        magic_weapons = {'Oak Staff' : {'Damage' : 2, 'Cost' : 5, 'Price' : 65}, 'Hickory Staff' : {'Damage' : 5, 'Cost' : 6, 'Price' : 400},
        'Mahogany Staff' : {'Damage' : 8, 'Cost' : 7, 'Price' : 925}, 'Ebony Staff' : {'Damage' : 12, 'Cost' : 9, 'Price' : 2000}}

        # All Armors in the game and their associated values
        armors = {'Commoner Clothing' : {'Defense' : 0}, 'Iron Armor' : {'Defense' : 2, 'Price' : 125},
        'Steel Armor' : {'Defense' : 4, 'Price' : 425}, 'Mythril Armor' : {'Defense' : 7, 'Price' : 1500}}

        # All magical armors in the game and their associated values
        magic_armors = {'Novice Robe' : {'Cost' : 4, 'Defense' : 0, 'Price' : 90}, 'Silk Robe' : {'Cost' : 4, 'Defense' : 1, 'Price' : 450}, 
        'Mythril Robe' : {'Cost' : 3, 'Defense' : 2, 'Price' : 1650}}

        if player.weapon in weapons: # This assigns extra damage values according to the weapon in equipped slot
            player.extradamage = weapons[player.weapon]['Damage']
            player.apcost = weapons[player.weapon]['Cost']
        else:
            player.extradamage = 0

        if player.weapon in magic_weapons: # This assigns extra damage values according to the weapon in equipped slot
            if player.armor in magic_armors:
                player.extramagic = magic_weapons[player.weapon]['Damage']
                player.magcost = magic_weapons[player.weapon]['Cost'] - (5 - magic_armors[player.armor]['Cost']) # Oak Staff/Novice Robe makes cure cost 3, Mythril/Ebony should be 6, (2 - -4)
                player.defense = magic_armors[player.armor]['Defense'] + player.extradefense
            else:
                player.extramagic = magic_weapons[player.weapon]['Damage']
                player.magcost = magic_weapons[player.weapon]['Cost']

        else: # If player is not using a staff, no extra mag atk and no spell cost increase
            if player.armor in magic_armors: # Check for magic armor on player if no weapon
                player.extramagic = 0
                player.magcost = magic_armors[player.armor]['Cost']
                player.defense = magic_armors[player.armor]['Defense'] + player.extradefense
            else:
                player.extramagic = 0

        if player.armor in armors: # This assigns defense values according to the armor in equipped slot
           player.defense = armors[player.armor]['Defense'] + player.extradefense
        else:
           player.defense = 0 + player.extradefense

        # Action Lists, choices dictated by location    
        if player.location == 'Under Heaven Inn' and player.renown <= (-15) or player.location == 'Stone Quarter Market' and player.renown <= (-15): # Guard Accost Check
            enemy = town_guard
            enemy_health = enemy.health
            input(f"""A hearty voice calls out to you as you step into the {player.location}. You turn around to see a {enemy.name} standing before you.
{enemy.name}: "Halt citizen! You have committed crimes against Archades and her people. We can do this the easy way, or the hard way. Your choice." """)
            player.location = 'Accost'
            moralepos = (player.renown * (-1))

            # Guard Accost Choice
            if moralepos <= player.gold: # Bribe choice shows if player has enough money
                print(f"\nBribe cost: {moralepos}")
                menu = [inquirer.List( 'Menu', message="Select an option", choices=["Jail", "Fight", "Bribe", "Run"],),]
                choice = inquirer.prompt(menu)
            else:
                menu = [inquirer.List( 'Menu', message="Select an option", choices=["Jail", "Fight", "Run"],),]
                choice = inquirer.prompt(menu)

        elif player.location == 'Stone Quarter Market' or player.location == 'Eastport Market': # Market choices include the shop option
            menu = [inquirer.List( 'Menu', message="Select an option", choices=["Travel", "Shop", "Status", "Equipment", "Inventory", "Save/Load", "Quit"],),]
            choice = inquirer.prompt(menu)

        elif player.location == 'Under Heaven Inn': # Under Heaven choices include the notice board option
            if player.mainquest == 2:
                print("You see Calielle in the corner of the inn, similar to the corner she hid in while you were in Stonebridge.\n")
                menu = [inquirer.List( 'Menu', message="Select an option", choices=["Travel", "Talk to Calielle", "Rest", "Status", "Equipment", "Inventory", "Save/Load", "Quit"],),]
                choice = inquirer.prompt(menu)
            else:
                menu = [inquirer.List( 'Menu', message="Select an option", choices=["Travel", "Fight", "Notice Board", "Rest", "Status", "Equipment", "Inventory", "Save/Load", "Quit"],),]
                choice = inquirer.prompt(menu)

        elif player.location == 'Eastside Inn':
            menu = [inquirer.List( 'Menu', message="Select an option", choices=["Travel", "Fight", "Rest", "Status", "Equipment", "Inventory", "Save/Load", "Quit"],),]
            choice = inquirer.prompt(menu)
        
        elif player.location == 'Home': # Home choices
            menu = [inquirer.List( 'Menu', message="Select an option", choices=["Travel", "Rest", "Status", "Equipment", "Inventory", "Save/Load", "Quit"],),]
            choice = inquirer.prompt(menu)

        elif player.location == 'Arena': # Arena choices
            menu = [inquirer.List( 'Menu', message="Welcome! Be ye challenger, or gambler? ", choices=["Travel", "Challenger", "Gambler", "Save/Load", "Quit"],),]
            choice = inquirer.prompt(menu)

        elif player.location == 'Arena Pit': # Arena Fight Choices
            print(f"Arena Rank : {player.arenarank}")
            menu = [inquirer.List( 'Menu', message=f"You ready to fight, {player.arenarank}?", choices=["Travel", "Fight", "Status", "Equipment", "Save/Load", "Quit"],),]
            choice = inquirer.prompt(menu)
        
        elif player.location == 'Jail': # Jail actions
            menu = [inquirer.List( 'Menu', message="You are in the dungeon. Select an option ", choices=["Serve", "Escape", "Status", "Save/Load", "Quit"],),]
            choice = inquirer.prompt(menu)

        elif player.location == 'Main Gate': # Main Gate actions
            menu = [inquirer.List( 'Menu', message="Select an option ", choices=["Travel", "Status", "Equipment", "Save/Load", "Quit"],),]
            choice = inquirer.prompt(menu)
        
        elif player.location == 'Stonebridge': # Stonebridge Actions
            menu = [inquirer.List( 'Menu', message="Select an option ", choices=["Travel", "Status", "Equipment", "Save/Load", "Quit"],),]
            choice = inquirer.prompt(menu)

        elif player.location == 'Stonebridge Inn': # Stonebridge Inn Actions
            if player.mainquest == 0:
                menu = [inquirer.List( 'Menu', message="Select an option ", choices=["Travel", "Rest", "Approach Hooded Figure", "Status", "Equipment", "Save/Load", "Quit"],),]
                choice = inquirer.prompt(menu)
            else:
                menu = [inquirer.List( 'Menu', message="Select an option ", choices=["Travel", "Rest", "Status", "Equipment", "Save/Load", "Quit"],),]
                choice = inquirer.prompt(menu)

        elif player.location == "Calielle's Cave": # Cal's Cave
            menu = [inquirer.List( 'Menu', message="Select an option ", choices=["Enter the Cave", "Travel", "Status", "Equipment", "Save/Load", "Quit"],),]
            choice = inquirer.prompt(menu)

        elif player.location == "Investigating the Cave":
            input("""You dealt the killing blow to the strange cultist. On his corpse, you found a set of Sun Priest Prayer Beads.
These are usually used by Archadian Sun Priest's during their preachings. Strange. You stow the beads.

You look ahead into the chamber the dead cultist was peering into. You see an ornately robed man standing, waiting for you.

He is grinning.
    
Press [Enter] to continue.
""")
            menu = [inquirer.List( 'Menu', message="Select an option ", choices=["Proceed", "Status", "Equipment", "Save/Load", "Quit"],),]
            choice = inquirer.prompt(menu)

        else: # Normal actions do not include any above exclusive actions
            menu = [inquirer.List( 'Menu', message="Select an option", choices=["Travel", "Fight", "Rest", "Status", "Equipment", "Inventory", "Save/Load", "Quit"],),]
            choice = inquirer.prompt(menu)

        if choice['Menu'] == 'Travel':
            if player.location == 'Under Heaven Inn': # Under Heaven Travel
                travelmenu = [inquirer.List( 'Travel Menu', message="Select your travel destination", choices=["Stone Quarter Market", "Back"],),]
                travel = inquirer.prompt(travelmenu)

            elif player.location == 'Stone Quarter Market': # Stone Quarter Market Travel
                travelmenu = [inquirer.List( 'Travel Menu', message="Select your travel destination", choices=["Under Heaven Inn", "Home", "Arena", "Main Gate", "Eastern Plains", "Back"],),]
                travel = inquirer.prompt(travelmenu)

            elif player.location == 'Arena': # Stone Quarter Arena Travel
                travelmenu = [inquirer.List( 'Travel Menu', message="Select your travel destination", choices=["Stone Quarter Market", "Back"],),]
                travel = inquirer.prompt(travelmenu)

            elif player.location == 'Home': # Home Travel
                travelmenu = [inquirer.List( 'Travel Menu', message="Select your travel destination", choices=["Stone Quarter Market", "Back"],),]
                travel = inquirer.prompt(travelmenu)

            elif player.location == 'Forest': # Forest Travel
                if player.mainquest != 1:
                    travelmenu = [inquirer.List( 'Travel Menu', message="Select your travel destination", choices=["Archades", "Stonebridge", "Back"],),]
                    travel = inquirer.prompt(travelmenu)
                else:
                    travelmenu = [inquirer.List( 'Travel Menu', message="Select your travel destination", choices=["Archades", "Stonebridge", "Calielle's Cave", "Back"],),]
                    travel = inquirer.prompt(travelmenu)

            elif player.location == 'Arena Pit': # Arena Pit Travel
                travelmenu = [inquirer.List( 'Travel Menu', message="Select your travel destination", choices=["Arena", "Back"],),]
                travel = inquirer.prompt(travelmenu)

            elif player.location == 'Main Gate': # Archades Gate Travel
                travelmenu = [inquirer.List( 'Travel Menu', message="Select your travel destination", choices=["Stone Quarter Market", "Topaz District", "Forest", "Back"],),]
                travel = inquirer.prompt(travelmenu)

            elif player.location == 'Stonebridge': # Stonebridge Travel
                travelmenu = [inquirer.List( 'Travel Menu', message="Select your travel destination", choices=["Stonebridge Inn", "Forest", "Back"],),]
                travel = inquirer.prompt(travelmenu)

            elif player.location == 'Stonebridge Inn': # Stonebridge Inn Gate Travel
                travelmenu = [inquirer.List( 'Travel Menu', message="Select your travel destination", choices=["Stonebridge", "Back"],),]
                travel = inquirer.prompt(travelmenu)

            elif player.location == 'Eastern Plains': # Eastern Plains Travel
                travelmenu = [inquirer.List( 'Travel Menu', message="Select your travel destination", choices=["Archades", "Eastport", "Back"],),]
                travel = inquirer.prompt(travelmenu)

            elif player.location == 'Eastport Market': # Eastport Market Travel
                travelmenu = [inquirer.List( 'Travel Menu', message="Select your travel destination", choices=["Eastside Inn", "Eastern Plains", "Back"],),]
                travel = inquirer.prompt(travelmenu)

            elif player.location == 'Eastside Inn': # Eastside Inn Travel
                travelmenu = [inquirer.List( 'Travel Menu', message="Select your travel destination", choices=["Eastport Market", "Back"],),]
                travel = inquirer.prompt(travelmenu)

            if travel['Travel Menu'] == 'Stone Quarter Market':
                player.location = 'Stone Quarter Market'
                random_encounter = random.randint(1, 20) # Roll a d20 for a random encounter
                if random_encounter >= 19: # Stone Quarter Market Random Encounter
                    random_market_list = []
                    if player.level >= 1 and player.level <= 3: # If level one to three, player will encounter these enemies
                        random_market_list.append(mugger)
                    elif player.level >= 3 and player.level <= 6: # If level 3 to 6, player can encounter these enemies
                        random_market_list.append(thief3)
                    elif player.level >= 6 and player.level <= 9: # If level 6 to 9, player can encounter these enemies
                        random_market_list.append(thief6)
                    elif player.level >= 9 and player.level <= 12: # If level 9 to 12, player can encounter these enemies
                        random_market_list.append(thief9)
                    enemy = random.choice(random_market_list)
                    enemy_health = enemy.health # Variable to attempt to solve enemies dying forever
                    item_used = 'N' # Item used tracker
                    input(f"As you enter the {player.location}, you are approached by a {enemy.name} brandishing a dagger! Press [Enter] to start combat.\n")

                    while enemy_health > 0: # Verifies enemy not dead
                        enemyhit = 'N'
                        enemy.condition = 'Normal'

                        if player.health <= 0: # Player Death Check
                            print("You have died!\n[GAME OVER]")
                            break
                        
                        print(f"\n{enemy.name} HP : {enemy_health}\n") # Enemy Status print statement
                        print(f"""{player.name} HP : {player.health} / {player.max_health} | {player.name} MP : {player.magic} / {player.max_magic}
{player.name} AP : {player.ap} / {player.max_ap}\n""") # Player Status Print
                        fightmenu = [inquirer.List( 'Fight Menu', message = "Select an option", choices=["Attack", "Skills", "Magic", "Items", "Run"],),]
                        fightchoice = inquirer.prompt(fightmenu)

                        if fightchoice['Fight Menu'] == 'Attack': # Normal Weapon Attack
                            enemy_health -= player.hit(enemy)
                            enemyhit = 'Y'

                        elif fightchoice['Fight Menu'] == 'Skills': # Melee Skills
                            print(f"Player AP : {player.ap} / {player.max_ap}\n")
                            if player.ap_focus < 2: # If player has sepc'd AP less than 2 times (level 3 is when they can unlock Guard)
                                apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", "Back"],),]
                                apchoice = inquirer.prompt(apmenu)
                            elif player.ap_focus >= 2 and player.ap_focus < 7: # If player has sepc'd AP less than 5 times, adds Guard
                                apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", f"Guard : {player.apcost + 1} AP", "Back"],),]
                                apchoice = inquirer.prompt(apmenu)
                            elif player.ap_focus >= 7: # If player has sepc'd AP 5 times, adds double hit
                                apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", f"Guard : {player.apcost + 1} AP", f"Double Slash : {player.apcost + 2}", "Back"],),]
                                apchoice = inquirer.prompt(apmenu)

                            if apchoice['AP Menu'] == f'Critical Slash : {player.apcost} AP':
                                if player.apcost > player.ap:
                                    print("You do not have enough AP to do this!\n")
                                else:
                                    player.ap -= player.apcost # Subtracts critcost from AP
                                    enemy_health -= player.critical_slash(enemy)
                                    enemyhit = 'Y'

                            elif apchoice['AP Menu'] == f"Steal : {player.apcost - 1} AP":
                                if (player.apcost - 1) > player.ap:
                                    print("You do not have enough AP to do this!\n")
                                else:
                                    player.ap -= (player.apcost - 1) # Subtracts stealcost from AP
                                    if type(enemy) != Enemy:
                                        roll = random.randint(1, 20)
                                        if roll >= 13:
                                            if enemy.loot not in inventorydict: # Checks to see if loot item is already in inventory
                                                inventorydict[enemy.loot] = 1 # Sets value and adds to inventory if not in
                                            else:
                                                inventorydict[enemy.loot] += 1 # Adds one loot item to inventory if in
                                            input(f"You stole 1 {enemy.loot} from the {enemy.name}! Press [Enter] to continue.\n")
                                        else: 
                                            input(f"You were unable to steal anything from the {enemy.name}. Press [Enter] to continue.")
                                    else:
                                        input(f"You tried to steal from the {enemy.name}, but it had nothing to steal! Press [Enter] to continue.\n")
                                    enemyhit = 'Y'

                            elif apchoice['AP Menu'] == f"Guard : {player.apcost + 1} AP": # To function this, you would need to make the player class accept armor as an argument
                                if (player.apcost + 1) > player.ap:
                                    print("You do not have enough AP to do this!\n")
                                else:
                                    player.ap -= (player.apcost + 1) # Subtracts guardcost from AP
                                    player.guard()
                                    enemyhit = 'Y'

                            elif apchoice['AP Menu'] == f"Double Slash : {player.apcost + 2} AP":
                                if player.apcost > player.ap:
                                    print("You do not have enough AP to do this!\n")
                                else:
                                    player.ap -= (player.apcost + 1) # Subtracts doublehit from AP
                                    enemy_health -= player.double_hit(enemy)
                                    enemyhit = 'Y'

                            elif apchoice['AP Menu'] == 'Back':
                                pass

                        elif fightchoice['Fight Menu'] == 'Magic': # Magic Attack
                            print(f"{player.name} HP : {player.health} / {player.max_health} | {player.name} MP : {player.magic} / {player.max_magic}\n")
                            if player.magic_focus <= 2:
                                magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", "Back"],),]
                                magchoice = inquirer.prompt(magicmenu)
                            elif player.magic_focus > 2 and player.magic_focus <= 5: # lvl 4
                                magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", f"Windblade : {player.magcost + 2} MP", "Back"],),]
                                magchoice = inquirer.prompt(magicmenu)
                            elif player.magic_focus >= 7: # lvl 8
                                magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", f"Windblade : {player.magcost + 2} MP", f"Thunderclap : {player.magcost + 1} MP", "Back"],),]
                                magchoice = inquirer.prompt(magicmenu)

                            if magchoice['Magic Menu'] == f"Cure : {player.magcost - 1} MP":
                                if player.magic_heal() == 'Y':
                                    enemyhit = 'Y'

                            elif magchoice['Magic Menu'] == f"Firebolt : {player.magcost} MP":
                                if player.magic < player.magcost:
                                    input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                                else:
                                    enemy_health -= player.fire(enemy)
                                    enemyhit = 'Y'

                            elif magchoice['Magic Menu'] == f"Windblade : {player.magcost + 2} MP":
                                if player.magic < (player.magcost + 2):
                                    input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                                else:
                                    enemy_health -= player.windblade(enemy)
                                    enemyhit = 'Y'

                            elif magchoice['Magic Menu'] == f"Thunderclap : {player.magcost + 1} MP":
                                if player.magic < (player.magcost + 1):
                                    input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                                else:
                                    enemy_health -= player.thunderclap(enemy)
                                    enemyhit = 'Y'

                            elif magchoice['Magic Menu'] == 'Back':
                                pass

                        elif fightchoice['Fight Menu'] == 'Items':
                            itemmenu = [inquirer.List( 'Item Menu', message="Select an option", choices=[f"Potion : {inventorydict['Potion']}", f"Ether : {inventorydict['Ether']}", "Back"],),]
                            itemchoice = inquirer.prompt(itemmenu)

                            if itemchoice['Item Menu'] == f"Potion : {inventorydict['Potion']}":
                                if inventorydict['Potion'] >= 1: # Checks to ensure player actually has a potion to use
                                    inventorydict['Potion'] -= 1 # Subtracts a potion from player inventory
                                    healamount = random.randint(3, 10) # Healing amount
                                    player.health += healamount # Adds healing amt to health
                                    if player.health >= player.max_health: # Checks if player exceeded their max health, then reverts to max if so
                                        print(f"You healed to max health.\n")
                                        player.health = player.max_health
                                    else: # Tells player their healing amount if not max
                                        print(f"You healed for {healamount} health.\n")
                                    
                                    if item_used == 'Y': # Enemy Hit if an item has been used this combat
                                        enemyhit = 'Y'

                                    else: # Changes item_used to 'Y', items are free actions if not used in combat yet
                                        item_used = 'Y'
                                else:
                                    print("You do not have any potions to use.\n")

                            elif itemchoice['Item Menu'] == f"Ether : {inventorydict['Ether']}":
                                if inventorydict['Ether'] >= 1: # Checks player inventory for an ether
                                    inventorydict['Ether'] -= 1 # Subtracts an ether
                                    etheramount = random.randint(2, 8) # MP restore amt
                                    player.magic += etheramount # Adds MP to Magic pool
                                    if player.magic >= player.max_magic: # Checks for max, restores to max if exceeded
                                        input(f"You restored to max magic.\n")
                                        player.magic = player.max_magic
                                    else: # Tells restoration amt if not max
                                        input(f"You restored {etheramount} magic.\n")

                                    if item_used == 'Y': # Enemy Hit if an item has been used this combat
                                        enemyhit = 'Y'

                                    else: # Changes item_used to 'Y', items are free actions if not used in combat yet
                                        item_used = 'Y'
                                else: # Else for if the player attempts to use an item they don't have
                                    print("You do not have any ether.\n")

                            elif itemchoice['Item Menu'] == "Back": # Goes back to fight options
                                continue

                        if enemy.condition == 'Burning':
                            burn_damage = random.randint(1, 4)
                            enemy_health -= burn_damage
                            input(f"The {enemy.name} was set on fire, they took {burn_damage} damage!\nPress [Enter] to continue.\n")

                        if enemy_health <= 0: # Win scenario checker, enemy death
                            player.experience += enemy.experience

                            if type(enemy) != Enemy: # Win Statements
                                if type(enemy) == Human_Enemy: # Checks enemy being of the human class (for loot AND gold)
                                    player.gold += (enemy.gold)
                                    print(f"The {enemy.name} was defeated! {enemy.experience} EXP gained.\n1 {enemy.loot} gained.\n{enemy.gold} Gold gained!\n")
                                else:
                                    print(f"The {enemy.name} was defeated! {enemy.experience} EXP gained.\n1 {enemy.loot} gained.\n")
                            
                                if enemy.loot not in inventorydict: # Checks to see if loot item is already in inventory
                                    inventorydict[enemy.loot] = 1 # Sets value and adds to inventory if not in
                                else:
                                    inventorydict[enemy.loot] += 1 # Adds one loot item to inventory if in
                            else:
                                print(f"The {enemy.name} was defeated! {enemy.experience} EXP gained.\n")
                            break

                        # Enemy Hit
                        if enemyhit == 'Y': # If player selects 'Back' they won't be hit
                            if enemy.condition == 'Stunned':
                                input(f"As the lightning strikes the {enemy.name}, their body convulses and they fall to the ground, stunned.\nPress [Enter] to continue.\n")
                            else:
                                enemy.hit(player)

                        elif fightchoice['Fight Menu'] == 'Run':
                            enemy.run_hit(player)
                            
                            if player.health <= 0: # run player death checker
                                print("You have died!\n[GAME OVER]")
                                exit()
                            else:
                                print(f"You escape the {enemy.name}!\n")
                                break 
                else:
                    input(f"""You go to the bustling streets of the {player.location}. Business is conducted 
from ramshackle stalls and well-kept stalls alike. Press [Enter] to continue.\n""")

            elif travel['Travel Menu'] == 'Under Heaven Inn':
                player.location = 'Under Heaven Inn'

                if questNumberdict['Quests'] > 0: # Checks quest count for a quest
                    if questNamedict['Quest Item'] in inventorydict: # Checks for the quest item in the player inventory
                        questItem = questNamedict['Quest Item'] # Temp Var to take quest items from players inv
                        if inventorydict[questItem] >= questNumberdict['Quest Amount']: # If to check if the value of questItem is the amount req'd by quest
                            player.renown += (1 * player.level) # Morality gained by completing quests
                            player.gold += questNumberdict['Quest Pay'] # Pays the player
                            input(f"You return trimphantly to the Under Heaven with your quest complete. You hand in your bounty and receive {questNumberdict['Quest Pay']} Gold.\nPress [Enter] to continue.\n")
                            inventorydict[questItem] -= questNumberdict['Quest Amount']
                            questNumberdict['Quests'] -= 1 # removes the quest from the players stats
                            del questItem, questNamedict['Quest Item'], questNumberdict['Quest Amount'], questNumberdict['Quest Pay']

                        else: # Tri else statements to handle all failed if's above. Impemented with quests
                            input(f"""You return to the Stone Quarter {player.location}. There are patrons drinking ale, a board with various requests from the 
townsfolk, and a bard plucking strings on the stage.\nPress [Enter] to continue.\n""")
                    else:
                        input(f"""You return to the Stone Quarter {player.location}. There are patrons drinking ale, a board with various requests from the 
townsfolk, and a bard plucking strings on the stage.\nPress [Enter] to continue.\n""")
                else:
                    input(f"""You return to the Stone Quarter {player.location}. There are patrons drinking ale, a board with various requests from the 
townsfolk, and a bard plucking strings on the stage.\nPress [Enter] to continue.\n""")
                
            elif travel['Travel Menu'] == 'Forest':
                player.location = 'Forest'
                input(f"""You are surrounded by lush coniferous trees, the {player.location} beckons you deeper with songs of woodland birds. Fallen logs
and sticks litter the ground. You are in the Western Archadian Forest. Press [Enter] to continue.\n""")
                
            elif travel['Travel Menu'] == 'Eastern Plains':
                if player.location == 'Stone Quarter Market':
                    input(f"""You make your way through the market toward the Eastern Gate. Guards look on as you pass through
the massive gate. Before you is a large section of wheat fields and rolling hills, with few trees in sight. 
Farmer homes are spread sparsely throughout the plains.
                      
Press [Enter] to continue.\n""")
                    
                elif player.location == 'Eastport Market':
                    input(f"You depart Eastport. The fields of wheat and grass belonging to the Eastern Plains are all your eyes behold.\nPress [Enter] to continue.\n\n")
                player.location = 'Eastern Plains'
                
            elif travel['Travel Menu'] == 'Eastport':
                if player.location == 'Eastside Inn':
                    input("""You departed the Eastside Inn and are now in the Eastport Market. Press [Enter] to continue.""")
                elif player.location == 'Eastern Plains':
                    input("""You travelled far on the long road from Archades to Eastport, but you have arrived. Whether or not
your journey was peaceful, you are happy to be off the road and in the market of Eastport.
                          
Press [Enter] to continue.""")
                player.location = 'Eastport Market'

            elif travel['Travel Menu'] == 'Arena': # Arena location, to be built
                player.location = 'Arena'
                print(f"You go to the {player.location}.\n")
                input(f"As you arrive at the arena, you approach the Arena Coordinator. Press [Enter] to continue.\n") 

            elif travel['Travel Menu'] == 'Home': # Player home location
                if questNamedict['Player Home'] == 'No':
                    print(f"Gold : {player.gold}")
                    buyhomemenu = [inquirer.List( 'Buy Home Menu', message="You do not own a home yet. Would you like to purchase a home for 500 gold?", choices=["Yes", "No"],),]
                    buyhomechoice = inquirer.prompt(buyhomemenu)
                    
                    if buyhomechoice['Buy Home Menu'] == 'Yes': # Buy option for 500g
                        if player.gold >= 500: # Checks to make sure the player has at least 500 gold
                            player.gold -= 500 # Subtracts the gold from the player's inventory
                            questNamedict['Player Home'] = 'Y'
                            print("You now own a home in the slums. You may use this location to rest for free.\n")

                        else:
                            print("You do not have enough gold for the home.\n")
                    else:
                        print("You chose not to buy the home.\n")
                else:
                    player.location = 'Home'
                    print(f"You go to your home.\n")

            elif travel['Travel Menu'] == 'Eastside Inn':
                player.location = 'Eastside Inn'
                print("You enter the Eastside Inn. There are beautiful glass windows looking out over the Agrean Ocean.\n")

            elif travel['Travel Menu'] == 'Stonebridge':
                if player.mainquest == 0: # If first visit to Stonebridge
                    player.location = 'Stonebridge'
                    input(f"""After hours of wandering the forest roads, you have finally arrived to {player.location}. It is a quaint village built on the
banks of the Erastes River. Stonebridge is named after the large stone bridge spanning the Erastes. You look around, but find no trace of the strange hooded
figure from whom you received the note telling you to meet them. You notice an Inn on the western side of the village, 'The Stonebridge Inn'. How original.
                          
Press [Enter] to continue.\n""")
                elif player.location == 'Stonebridge Inn':
                    print(f"You depart the {player.location}.")
                    player.location = 'Stonebridge'
                else:
                    player.location = 'Stonebridge'
                    input(f"You arrive in the peaceful village of {player.location}. Press [Enter] to continue.\n")

            elif travel['Travel Menu'] == 'Stonebridge Inn':
                player.location = 'Stonebridge Inn'
                if player.mainquest == 0: # If first visit to Stonebridge Inn
                    input(f"""Stonebridge is a rather unimpressive village, but every great Empire needs their share of unimpressive villages. You enter the Stonebridge Inn. There aren't many people around,
perhaps it is the time of day. You assess the room. You see an innkeeper behind the serving counter, and a hooded figure sporting a familiar cloak in the corner of the Inn, pretending to
not notice your arrival.
                          
Press [Enter] to continue.\n""")
                else:
                    input(f"You walk into the {player.location}. Press [Enter] to continue.\n")

            elif travel['Travel Menu'] == 'Archades':
                if player.location == 'Forest':
                    player.location = 'Main Gate'
                    input(f"You find yourself at the {player.location} of Archades. A vast and imposing wall encircles tri-mountain city. Press [Enter] to continue.\n")
                elif player.location == 'Eastern Plains':
                    player.location = 'Stone Quarter Market'
                    input(f"You travel back to the {player.location}, it is a much busier sight than the plains you just came from. A vast and imposing wall encircles tri-mountain city.\nPress [Enter] to continue.\n")

            elif travel['Travel Menu'] == 'Main Gate':
                player.location = 'Main Gate'
                input(f"""You find yourself at the {player.location} of Archades. It leads West, to the forest. Behind the gate are two other gates, 
one to the Stone Quarter in the lower city, and one leading up to the Topaz District of the upper city. Press [Enter] to continue.\n""")

            elif travel['Travel Menu'] == 'Topaz District':
                print(f'Archadian Soldier: "Halt! Do you have your citizenship forms to enter the upper city?"')
                if player.citizen == 'No':
                    menu = [inquirer.List( 'Menu', message="Select an option : ", choices=["Yes [Lie]", "No"],),]
                    choice = inquirer.prompt(menu)
                else:
                    menu = [inquirer.List( 'Menu', message="Select an option : ", choices=["Yes", "No"],),]
                    choice = inquirer.prompt(menu)

                if choice['Menu'] == 'Yes [Lie]':
                    player.health -= 3
                    print(f'Archadian Soldier: "Lying to me was a mistake, slave! Get out of my sight!" 3 Damage taken as the soldier slaps you with his metal gauntlets.\n')

                elif choice['Menu'] == 'Yes':
                    player.location = 'Topaz District'
                    print(f"You're free to go to the {player.location}, citizen.\n")

                else:
                    print('Archadian Soldier: "Then leave my sight until you do, scum."\n')

            elif travel['Travel Menu'] == "Calielle's Cave":
                player.location = "Calielle's Cave"
                input("""You make your way to the area detailed by Calielle. You're now deep in the Forest. Sure enough, there is a cave right where she said there would be.
You see faint traces of light coming from the mouth of the cave. It beckons you forward.

Press [Enter] to continue.""")

        elif choice['Menu'] == 'Challenger': # Arena Challenger options
            while True:
                if player.arenarank == 'None':
                    print("Looks like you're new here! I'll get you registered with the Arena.\nYour new rank is 'Rookie'.\n")
                    player.arenarank = 'Rookie'
                else:
                    player.location = 'Arena Pit'
                    print("You take the doors leading to the underbelly of the arena. You see your team's handler and approach him.\n")
                    break

        elif choice['Menu'] == 'Gambler': # Arena Betting options
            print(f"Your gold: {player.gold}")
            gamblemenu = [inquirer.List( 'Gamble Menu', message="What's your wager? ", choices=["10", "25", "50", "100", "Back"],),]
            gamblechoice = inquirer.prompt(gamblemenu)
            wager = 0

            if gamblechoice['Gamble Menu'] == '10':
                if 10 > player.gold:
                    print("You don't have that much gold, friend. Try makin' some in the arena.")
                else:
                    wager = 10
                    player.gold -= wager

            elif gamblechoice['Gamble Menu'] == '25':
                if 25 > player.gold:
                    print("You don't have that much gold, friend. Try a lower bet.")
                else:
                    wager = 25
                    player.gold -= wager

            elif gamblechoice['Gamble Menu'] == '50':
                if 50 > player.gold:
                    print("You don't have that much gold, friend. Try a lower bet.")
                else:
                    wager = 50
                    player.gold -= wager

            elif gamblechoice['Gamble Menu'] == '100':
                if 100 > player.gold:
                    print("You don't have that much gold, friend. Try a lower bet.")
                else:
                    wager = 100
                    player.gold -= wager

            else:
                print("You opted not to gamble.\n")

            if wager > 0:
                betmenu = [inquirer.List( 'Bet Menu', message="What team are you betting on? ", choices=["Red", "Yellow"],),]
                betchoice = inquirer.prompt(betmenu)

                arena_roll = random.randint(1, 100) # Roll a d100 for victory
                if arena_roll <= 50:
                    arena_victor = 'Yellow'
                else:
                    arena_victor = 'Red'
                
                if betchoice['Bet Menu'] == arena_victor:
                    if arena_roll <= 5 or arena_roll >= 96:
                        payout = 3 * wager
                        print(f"You won! You bet on the underdog too, so there's a bonus in it for you. Here's your {payout} gold.\n")
                    else:
                        payout = 2 * wager
                        print(f"You won! Here's your {payout} gold.\n")
                    player.gold += payout
                else:
                    print("You didn't win, friend. Better luck next time!\n")

        elif choice['Menu'] == 'Fight': # fight scenarios 

            if player.location == 'Arena Pit': # Arena Pit fight
                if player.arenarank != 'Grand Champion':
                    afightmenu = [inquirer.List( 'Arena Menu', message=f"Alright {player.arenarank}, you've got {arenadict['Matches Won']} fights under your belt. You ready for another? ", choices=["Yes", "No"],),]
                    afight = inquirer.prompt(afightmenu)

                    if afight['Arena Menu'] == 'Yes':
                        match player.arenarank: # Matches players rank w/ names of ranks to determine enemy

                            case 'Rookie':
                                enemy = rookie

                            case 'Pit Fighter':
                                enemy = pit_fighter

                            case 'Pit Hound':
                                enemy = pit_hound

                            case 'Myrmidon':
                                enemy = myrmidon

                            case 'Seneschal':
                                enemy = seneschal

                            case 'Champion':
                                if arenadict['Matches Won'] < 17:
                                    enemy = champion
                                else:
                                    enemy = boone

                        input("You enter the arena, ready to face your opponent... You hope.\nPress [Enter] to continue.\n")
                        enemy_health = enemy.health
                        item_used = 'N' # Item used tracker

                        while enemy_health > 0: # Verifies enemy not dead
                            enemyhit = 'N' # Inside while loop to reset enemy hit every iteration
                            enemy.condition = 'Normal'

                            if player.health <= 0: # Verifies player not dead
                                print()
                                print("You have died!\n[GAME OVER]")
                                break

                            print(f"{enemy.name} HP: {enemy_health}\n") # Enemy Status
                            print(f"""{player.name} HP : {player.health} / {player.max_health} | {player.name} MP : {player.magic} / {player.max_magic}
Player AP : {player.ap} / {player.max_ap}\n""") # Player Status Print
                            fightmenu = [inquirer.List( 'Fight Menu', message = "Select an option", choices=["Attack", "Skills", "Magic", "Items"],),]
                            fightchoice = inquirer.prompt(fightmenu)

                            if fightchoice['Fight Menu'] == 'Attack': # Normal Weapon Attack
                                enemy_health -= player.hit(enemy)
                                enemyhit = 'Y'

                            elif fightchoice['Fight Menu'] == 'Skills': # Melee Skills
                                print(f"Player AP : {player.ap} / {player.max_ap}\n")
                                if player.ap_focus < 2: # If player has sepc'd AP less than 2 times (level 3 is when they can unlock Guard)
                                    apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", "Back"],),]
                                    apchoice = inquirer.prompt(apmenu)
                                elif player.ap_focus >= 2 and player.ap_focus < 7: # If player has sepc'd AP less than 5 times, adds Guard
                                    apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", f"Guard : {player.apcost + 1} AP", "Back"],),]
                                    apchoice = inquirer.prompt(apmenu)
                                elif player.ap_focus >= 7: # If player has sepc'd AP 5 times, adds double hit
                                    apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", f"Guard : {player.apcost + 1} AP", f"Double Slash : {player.apcost + 2}", "Back"],),]
                                    apchoice = inquirer.prompt(apmenu)

                                if apchoice['AP Menu'] == f'Critical Slash : {player.apcost} AP':
                                    if player.apcost > player.ap:
                                        print("You do not have enough AP to do this!\n")
                                    else:
                                        player.ap -= player.apcost # Subtracts critcost from AP
                                        enemy_health -= player.critical_slash(enemy)
                                        enemyhit = 'Y'

                                elif apchoice['AP Menu'] == f"Steal : {player.apcost - 1} AP":
                                    if (player.apcost - 1) > player.ap:
                                        print("You do not have enough AP to do this!\n")
                                    else:
                                        player.ap -= (player.apcost - 1) # Subtracts stealcost from AP
                                        if type(enemy) != Enemy or type(enemy) != Arena_Enemy:
                                            roll = random.randint(1, 20)
                                            if roll >= 13:
                                                if enemy.loot not in inventorydict: # Checks to see if loot item is already in inventory
                                                    inventorydict[enemy.loot] = 1 # Sets value and adds to inventory if not in
                                                else:
                                                    inventorydict[enemy.loot] += 1 # Adds one loot item to inventory if in
                                                input(f"You stole 1 {enemy.loot} from the {enemy.name}! Press [Enter] to continue.\n")
                                            else: 
                                                input(f"You were unable to steal anything from the {enemy.name}. Press [Enter] to continue.\n")
                                        else:
                                            input(f"You tried to steal from the {enemy.name}, but it had nothing to steal! Press [Enter] to continue.\n")
                                        enemyhit = 'Y'

                                elif apchoice['AP Menu'] == f"Guard : {player.apcost + 1} AP": # To function this, you would need to make the player class accept armor as an argument
                                    if (player.apcost + 1) > player.ap:
                                        print("You do not have enough AP to do this!\n")
                                    else:
                                        player.ap -= (player.apcost + 1) # Subtracts guardcost from AP
                                        player.guard()
                                        enemyhit = 'Y'

                                elif apchoice['AP Menu'] == f"Double Slash : {player.apcost + 2} AP":
                                    if player.apcost > player.ap:
                                        print("You do not have enough AP to do this!\n")
                                    else:
                                        player.ap -= (player.apcost + 1) # Subtracts doublehit from AP
                                        enemy_health -= player.double_hit(enemy)
                                        enemyhit = 'Y'

                                elif apchoice['AP Menu'] == 'Back':
                                    pass

                            elif fightchoice['Fight Menu'] == 'Magic': # Magic Attack
                                print(f"{player.name} HP : {player.health} / {player.max_health} | {player.name} MP : {player.magic} / {player.max_magic}\n")
                                if player.magic_focus <= 2:
                                    magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", "Back"],),]
                                    magchoice = inquirer.prompt(magicmenu)
                                elif player.magic_focus > 2 and player.magic_focus <= 5: # lvl 4
                                    magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", f"Windblade : {player.magcost + 2} MP", "Back"],),]
                                    magchoice = inquirer.prompt(magicmenu)
                                elif player.magic_focus >= 7: # lvl 8
                                    magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", f"Windblade : {player.magcost + 2} MP", f"Thunderclap : {player.magcost + 1} MP", "Back"],),]
                                    magchoice = inquirer.prompt(magicmenu)

                                if magchoice['Magic Menu'] == f"Cure : {player.magcost - 1} MP":
                                    if player.magic_heal() == 'Y':
                                        enemyhit = 'Y'

                                elif magchoice['Magic Menu'] == f"Firebolt : {player.magcost} MP":
                                    if player.magic < player.magcost:
                                        input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                                    else:
                                        enemy_health -= player.fire(enemy)
                                        enemyhit = 'Y'

                                elif magchoice['Magic Menu'] == f"Windblade : {player.magcost + 2} MP":
                                    if player.magic < (player.magcost + 2):
                                        input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                                    else:
                                        enemy_health -= player.windblade(enemy)
                                        enemyhit = 'Y'

                                elif magchoice['Magic Menu'] == f"Thunderclap : {player.magcost + 1} MP":
                                    if player.magic < (player.magcost + 1):
                                        input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                                    else:
                                        enemy_health -= player.thunderclap(enemy)
                                        enemyhit = 'Y'

                                elif magchoice['Magic Menu'] == 'Back':
                                    pass

                            elif fightchoice['Fight Menu'] == 'Items':
                                itemmenu = [inquirer.List( 'Item Menu', message="Select an option", choices=[f"Potion : {inventorydict['Potion']}", f"Ether : {inventorydict['Ether']}", "Back"],),]
                                itemchoice = inquirer.prompt(itemmenu)

                                if itemchoice['Item Menu'] == f"Potion : {inventorydict['Potion']}":
                                    if inventorydict['Potion'] >= 1: # Checks to ensure player actually has a potion to use
                                        inventorydict['Potion'] -= 1 # Subtracts a potion from player inventory
                                        healamount = random.randint(3, 10) # Healing amount
                                        player.health += healamount # Adds healing amt to health
                                        if player.health >= player.max_health: # Checks if player exceeded their max health, then reverts to max if so
                                            print(f"You healed to max health.\n")
                                            player.health = player.max_health
                                        else: # Tells player their healing amount if not max
                                            print(f"You healed for {healamount} health.\n")
                                        
                                        if item_used == 'Y': # Enemy Hit if an item has been used this combat
                                            enemyhit = 'Y'

                                        else: # Changes item_used to 'Y', items are free actions if not used in combat yet
                                            item_used = 'Y'
                                    else:
                                        print("You do not have any potions to use.\n")

                                elif itemchoice['Item Menu'] == f"Ether : {inventorydict['Ether']}":
                                    if inventorydict['Ether'] >= 1: # Checks player inventory for an ether
                                        inventorydict['Ether'] -= 1 # Subtracts an ether
                                        etheramount = random.randint(2, 8) # MP restore amt
                                        player.magic += etheramount # Adds MP to Magic pool
                                        if player.magic >= player.max_magic: # Checks for max, restores to max if exceeded
                                            input(f"You restored to max magic.\n")
                                            player.magic = player.max_magic
                                        else: # Tells restoration amt if not max
                                            input(f"You restored {etheramount} magic.\n")

                                        if item_used == 'Y': # Enemy Hit if an item has been used this combat
                                            enemyhit = 'Y'

                                        else: # Changes item_used to 'Y', items are free actions if not used in combat yet
                                            item_used = 'Y'
                                    else: # Else for if the player attempts to use an item they don't have
                                        print("You do not have any ether.\n")

                                elif itemchoice['Item Menu'] == "Back": # Goes back to fight options
                                    continue

                            if enemy.condition == 'Burning':
                                burn_damage = random.randint(1, 4)
                                enemy_health -= burn_damage
                                input(f"The {enemy.name} was set on fire, they took {burn_damage} damage!\nPress [Enter] to continue.\n")

                            if enemy_health <= 0: # Win scenario checker
                                arenadict['Matches Won'] += 1
                                player.experience += enemy.experience
                                player.gold += enemy.gold
                                print(f"You won! {enemy.experience} EXP gained.\n")
                                match arenadict['Matches Won']:

                                    case 3:
                                        player.arenarank = 'Pit Fighter'
                                        input(f"You ranked up! You're a {player.arenarank} now. Here's your payment.\n{enemy.gold} gold gained.\n\nPress [Enter] to continue.\n")

                                    case 6:
                                        player.arenarank = 'Pit Hound'
                                        input(f"You did it! You're a {player.arenarank} now. Here's your payment.\n{enemy.gold} gold gained.\n\nPress [Enter] to continue.\n")

                                    case 9:
                                        player.arenarank = 'Myrmidon'
                                        input(f"You're in the big leagues! You're a {player.arenarank} now. Here's your payment.\n{enemy.gold} gold gained.\n\nPress [Enter] to continue.\n")

                                    case 12:
                                        player.arenarank = 'Seneschal'
                                        input(f"You are a marvel! You're a {player.arenarank} now. Here's your payment.\n{enemy.gold} gold gained.\n\nPress [Enter] to continue.\n")

                                    case 15:
                                        player.arenarank = 'Champion'
                                        input(f"Holy shit, you're a {player.arenarank} now! Incredible! Here's your payment.\n{enemy.gold} gold gained.\n\nPress [Enter] to continue.\n")

                                    case 18:
                                        player.arenarank = 'Grand Champion'
                                        input(f"I can't believe you defeated {enemy.name}. You're the {player.arenarank} now! Here's your well-earned payment.\n{enemy.gold} gold gained.\n\nPress [Enter] to continue.\n")

                                    case _:
                                        input(f"Congrats {player.arenarank}, here's your payment.\n{enemy.gold} gold gained.\n\nPress [Enter] to continue.\n")
                                break

                            # Enemy Hit
                            if enemyhit == 'Y': # If player selects 'Back' they won't be hit
                                if enemy.condition == 'Stunned':
                                    input(f"As the lightning strikes the {enemy.name}, their body convulses and they fall to the ground, stunned.\nPress [Enter] to continue.\n")
                                else:
                                    enemy.hit(player)

                            elif fightchoice['Fight Menu'] == 'Run':
                                enemy.run_hit(player)
                                
                                if player.health <= 0: # run player death checker
                                    print("You have died!\n[GAME OVER]")
                                    exit()
                                else:
                                    print(f"You escape the {enemy.name}!\n")
                                    break
                                        
                    else: # If player decides to not fight
                        if player.arenarank == 'Rookie':
                            print("Not ready, huh? Come back when you have a spine.\n")
                        else:
                            print("I get it, everyone needs rest. Come back when you want to fight")

                else: # Else for if the player has beaten the arena
                    print("You're the Grand Champion! There's no one left to beat!\n")

            elif player.location == 'Under Heaven Inn': # Tavern fight
                tfightmenu = [inquirer.List( 'Fight Menu', message="You are at the Under Heaven, do you wish to start a tavern brawl? ", choices=["Yes", "No"],),]
                tfight = inquirer.prompt(tfightmenu)

                if tfight['Fight Menu'] == 'Yes':
                    player.renown -= 1
                    # Set Up Enemy / First Hit
                    enemy = tavern_patron
                    enemy_health = enemy.health
                    punch = random.randint(1, 3) # Unarmed Stat
                    print(f"\nYou have started a Tavern Brawl with one of the {enemy.name}'s by slugging them in the face.")
                    enemy_health -= punch
                    input(f"{punch} damage done! Press [Enter] to continue.\n")

                    # Enemy Retaliation
                    player.health -= enemy.attack
                    input(f"\nThe {enemy.name} strikes back and deals {enemy.attack} damage to you. Press [Enter] to continue.\n")

                    if player.health <= 0: # Verifies player not dead
                        print("You have died!\n[GAME OVER]")
                        break

                    while enemy_health > 0: # Verifies enemy not dead

                        if player.health <= 0: # Verifies player not dead
                            print("You have died!\n[GAME OVER]")
                            break

                        print(f"{enemy.name} HP: {enemy_health}\n") # Enemy Status Print
                        print(f"{player.name} HP : {player.health} / {player.max_health}\n") # Player Status Print
                        fightmenu = [inquirer.List( 'Fight Menu', message="Please select an option", choices=["Punch", "Run"],),]
                        fightchoice = inquirer.prompt(fightmenu)

                        if fightchoice['Fight Menu'] == 'Punch': # Punch action
                            hit = random.randint(1, 20)
                            if hit == 20:
                                attack = (random.randint(1, 3) + 3)
                                print(f"You punch the {enemy.name} in the face, dealing {attack} damage.\n")
                            elif hit == 1:
                                attack = 0
                                print(f"You miss the {enemy.name}!\n")
                            else:
                                attack = random.randint(1, 3)
                                print(f"You punch the {enemy.name} in the gut, dealing {attack} damage.\n")
                            enemy_health -= attack
                            
                            if enemy_health <= 0: # Win scenario checker
                                player.experience += enemy.experience
                                player.renown += enemy.renown
                                player.gold += enemy.gold
                                print(f"The {enemy.name} falls to the floor, unconscious.\n\n{enemy.experience} EXP gained.\n{enemy.gold} Gold gained.\n")
                                break

                            # Enemy hit
                            player.health -= enemy.attack
                            input(f"\nThe {enemy.name} retaliates and deals {enemy.attack} damage to you. Press [Enter] to continue.\n")

                        elif fightchoice['Fight Menu'] == 'Run':
                            player.location = 'Stone Quarter Market' # player runs from fight to Stone Quarter Market
                            input(f"\nYou escape the {enemy.name} by slipping out of the Under Heaven door. You are now in the {player.location}. Press [Enter] to continue.\n")
                            break
                    
                else:
                    print("You did not start a Tavern Brawl.\n")

            elif player.location == 'Eastern Plains':
                enemy = player.plainsfight()
                enemy_health = enemy.health
                item_used = 'N' # Item used tracker

                print(f"You encounter a {enemy.name}!")
                while enemy_health > 0: # Verifies enemy not dead
                    enemyhit = 'N' # Enemy hit tracker
                    enemy.condition = 'Normal' # Resets enemy condition status

                    if player.health <= 0: # Player Death Check
                        print("You have died!\n[GAME OVER]")
                        break
                    
                    print(f"\n{enemy.name} HP : {enemy_health}\n") # Enemy Status print statement
                    print(f"""{player.name} HP : {player.health} / {player.max_health} | {player.name} MP : {player.magic} / {player.max_magic}
{player.name} AP : {player.ap} / {player.max_ap}\n""") # Player Status Print
                    fightmenu = [inquirer.List( 'Fight Menu', message = "Select an option", choices=["Attack", "Skills", "Magic", "Items", "Run"],),]
                    fightchoice = inquirer.prompt(fightmenu)

                    if fightchoice['Fight Menu'] == 'Attack': # Normal Weapon Attack
                        enemy_health -= player.hit(enemy)
                        enemyhit = 'Y'

                    elif fightchoice['Fight Menu'] == 'Skills': # Melee Skills
                        print(f"Player AP : {player.ap} / {player.max_ap}\n")
                        if player.ap_focus < 2: # If player has sepc'd AP less than 2 times (level 3 is when they can unlock Guard)
                            apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", "Back"],),]
                            apchoice = inquirer.prompt(apmenu)
                        elif player.ap_focus >= 2 and player.ap_focus < 7: # If player has sepc'd AP less than 5 times, adds Guard
                            apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", f"Guard : {player.apcost + 1} AP", "Back"],),]
                            apchoice = inquirer.prompt(apmenu)
                        elif player.ap_focus >= 7: # If player has sepc'd AP 5 times, adds double hit
                            apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", f"Guard : {player.apcost + 1} AP", f"Double Slash : {player.apcost + 2}", "Back"],),]
                            apchoice = inquirer.prompt(apmenu)

                        if apchoice['AP Menu'] == f'Critical Slash : {player.apcost} AP':
                            if player.apcost > player.ap:
                                print("You do not have enough AP to do this!\n")
                            else:
                                player.ap -= player.apcost # Subtracts critcost from AP
                                enemy_health -= player.critical_slash(enemy)
                                enemyhit = 'Y'

                        elif apchoice['AP Menu'] == f"Steal : {player.apcost - 1} AP":
                            if (player.apcost - 1) > player.ap:
                                print("You do not have enough AP to do this!\n")
                            else:
                                player.ap -= (player.apcost - 1) # Subtracts stealcost from AP
                                if type(enemy) != Enemy or type(enemy) != Arena_Enemy:
                                    roll = random.randint(1, 20)
                                    if roll >= 13:
                                        if enemy.loot not in inventorydict: # Checks to see if loot item is already in inventory
                                            inventorydict[enemy.loot] = 1 # Sets value and adds to inventory if not in
                                        else:
                                            inventorydict[enemy.loot] += 1 # Adds one loot item to inventory if in
                                        input(f"You stole 1 {enemy.loot} from the {enemy.name}! Press [Enter] to continue.\n")
                                    else: 
                                        input(f"You were unable to steal anything from the {enemy.name}. Press [Enter] to continue.\n")
                                else:
                                    input(f"You tried to steal from the {enemy.name}, but it had nothing to steal! Press [Enter] to continue.\n")
                                enemyhit = 'Y'

                        elif apchoice['AP Menu'] == f"Guard : {player.apcost + 1} AP": # To function this, you would need to make the player class accept armor as an argument
                            if (player.apcost + 1) > player.ap:
                                print("You do not have enough AP to do this!\n")
                            else:
                                player.ap -= (player.apcost + 1) # Subtracts guardcost from AP
                                player.guard()
                                enemyhit = 'Y'

                        elif apchoice['AP Menu'] == f"Double Slash : {player.apcost + 2} AP":
                            if player.apcost > player.ap:
                                print("You do not have enough AP to do this!\n")
                            else:
                                player.ap -= (player.apcost + 1) # Subtracts doublehit from AP
                                enemy_health -= player.double_hit(enemy)
                                enemyhit = 'Y'

                        elif apchoice['AP Menu'] == 'Back':
                            pass

                    elif fightchoice['Fight Menu'] == 'Magic': # Magic Attack
                            print(f"{player.name} HP : {player.health} / {player.max_health} | {player.name} MP : {player.magic} / {player.max_magic}\n")
                            if player.magic_focus <= 2:
                                magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", "Back"],),]
                                magchoice = inquirer.prompt(magicmenu)
                            elif player.magic_focus > 2 and player.magic_focus <= 5: # lvl 4
                                magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", f"Windblade : {player.magcost + 2} MP", "Back"],),]
                                magchoice = inquirer.prompt(magicmenu)
                            elif player.magic_focus >= 7: # lvl 8
                                magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", f"Windblade : {player.magcost + 2} MP", f"Thunderclap : {player.magcost + 1} MP", "Back"],),]
                                magchoice = inquirer.prompt(magicmenu)

                            if magchoice['Magic Menu'] == f"Cure : {player.magcost - 1} MP":
                                if player.magic_heal() == 'Y':
                                    enemyhit = 'Y'

                            elif magchoice['Magic Menu'] == f"Firebolt : {player.magcost} MP":
                                if player.magic < player.magcost:
                                    input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                                else:
                                    enemy_health -= player.fire(enemy)
                                    enemyhit = 'Y'

                            elif magchoice['Magic Menu'] == f"Windblade : {player.magcost + 2} MP":
                                if player.magic < (player.magcost + 2):
                                    input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                                else:
                                    enemy_health -= player.windblade(enemy)
                                    enemyhit = 'Y'

                            elif magchoice['Magic Menu'] == f"Thunderclap : {player.magcost + 1} MP":
                                if player.magic < (player.magcost + 1):
                                    input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                                else:
                                    enemy_health -= player.thunderclap(enemy)
                                    enemyhit = 'Y'

                            elif magchoice['Magic Menu'] == 'Back':
                                pass

                    elif fightchoice['Fight Menu'] == 'Items':
                        itemmenu = [inquirer.List( 'Item Menu', message="Select an option", choices=[f"Potion : {inventorydict['Potion']}", f"Ether : {inventorydict['Ether']}", "Back"],),]
                        itemchoice = inquirer.prompt(itemmenu)

                        if itemchoice['Item Menu'] == f"Potion : {inventorydict['Potion']}":
                            if inventorydict['Potion'] >= 1: # Checks to ensure player actually has a potion to use
                                inventorydict['Potion'] -= 1 # Subtracts a potion from player inventory
                                healamount = random.randint(3, 10) # Healing amount
                                player.health += healamount # Adds healing amt to health
                                if player.health >= player.max_health: # Checks if player exceeded their max health, then reverts to max if so
                                    print(f"You healed to max health.\n")
                                    player.health = player.max_health
                                else: # Tells player their healing amount if not max
                                    print(f"You healed for {healamount} health.\n")
                                
                                if item_used == 'Y': # Enemy Hit if an item has been used this combat
                                    enemyhit = 'Y'

                                else: # Changes item_used to 'Y', items are free actions if not used in combat yet
                                    item_used = 'Y'
                            else:
                                print("You do not have any potions to use.\n")

                        elif itemchoice['Item Menu'] == f"Ether : {inventorydict['Ether']}":
                            if inventorydict['Ether'] >= 1: # Checks player inventory for an ether
                                inventorydict['Ether'] -= 1 # Subtracts an ether
                                etheramount = random.randint(2, 8) # MP restore amt
                                player.magic += etheramount # Adds MP to Magic pool
                                if player.magic >= player.max_magic: # Checks for max, restores to max if exceeded
                                    input(f"You restored to max magic.\n")
                                    player.magic = player.max_magic
                                else: # Tells restoration amt if not max
                                    input(f"You restored {etheramount} magic.\n")

                                if item_used == 'Y': # Enemy Hit if an item has been used this combat
                                    enemyhit = 'Y'

                                else: # Changes item_used to 'Y', items are free actions if not used in combat yet
                                    item_used = 'Y'
                            else: # Else for if the player attempts to use an item they don't have
                                print("You do not have any ether.\n")

                        elif itemchoice['Item Menu'] == "Back": # Goes back to fight options
                            continue

                    if enemy.condition == 'Burning':
                        burn_damage = random.randint(1, 4)
                        enemy_health -= burn_damage
                        input(f"The {enemy.name} was set on fire, they took {burn_damage} damage!\nPress [Enter] to continue.\n")

                    if enemy_health <= 0: # Win scenario checker, enemy death
                        player.experience += enemy.experience

                        if type(enemy) != Enemy: # Win Statements
                            if type(enemy) == Human_Enemy: # Checks enemy being of the human class (for loot AND gold)
                                player.gold += (enemy.gold)
                                print(f"The {enemy.name} was defeated! {enemy.experience} EXP gained.\n1 {enemy.loot} gained.\n{enemy.gold} Gold gained!\n")
                            else:
                                print(f"The {enemy.name} was defeated! {enemy.experience} EXP gained.\n1 {enemy.loot} gained.\n")
                        
                            if enemy.loot not in inventorydict: # Checks to see if loot item is already in inventory
                                inventorydict[enemy.loot] = 1 # Sets value and adds to inventory if not in
                            else:
                                inventorydict[enemy.loot] += 1 # Adds one loot item to inventory if in
                        else:
                            print(f"The {enemy.name} was defeated! {enemy.experience} EXP gained.\n")
                        break

                    # Enemy Hit
                    if enemyhit == 'Y': # If player selects 'Back' they won't be hit
                        if enemy.condition == 'Stunned':
                            input(f"As the lightning strikes the {enemy.name}, their body convulses and they fall to the ground, stunned.\nPress [Enter] to continue.\n")
                        else:
                            enemy.hit(player)

                    elif fightchoice['Fight Menu'] == 'Run':
                        enemy.run_hit(player)
                        
                        if player.health <= 0: # run player death checker
                            print("You have died!\n[GAME OVER]")
                            exit()
                        else:
                            print(f"You escape the {enemy.name}!\n")
                            break

            elif player.location == 'Forest': # Forest fight
                # Set up enemy
                enemy = player.forest_fight()
                enemy_health = enemy.health # Variable to solve enemies dying forever
                item_used = 'N' # Item used tracker

                print(f"You encounter a {enemy.name}!")
                while enemy_health > 0: # Verifies enemy not dead
                    enemyhit = 'N' # Enemy hit tracker
                    enemy.condition = 'Normal' # Resets enemy condition status

                    if player.health <= 0: # Player Death Check
                        print("You have died!\n[GAME OVER]")
                        break
                    
                    print(f"\n{enemy.name} HP : {enemy_health}\n") # Enemy Status print statement
                    print(f"""{player.name} HP : {player.health} / {player.max_health} | {player.name} MP : {player.magic} / {player.max_magic}
{player.name} AP : {player.ap} / {player.max_ap}\n""") # Player Status Print
                    fightmenu = [inquirer.List( 'Fight Menu', message = "Select an option", choices=["Attack", "Skills", "Magic", "Items", "Run"],),]
                    fightchoice = inquirer.prompt(fightmenu)

                    if fightchoice['Fight Menu'] == 'Attack': # Normal Weapon Attack
                        enemy_health -= player.hit(enemy)
                        enemyhit = 'Y'

                    elif fightchoice['Fight Menu'] == 'Skills': # Melee Skills
                        print(f"Player AP : {player.ap} / {player.max_ap}\n")
                        if player.ap_focus < 2: # If player has sepc'd AP less than 2 times (level 3 is when they can unlock Guard)
                            apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", "Back"],),]
                            apchoice = inquirer.prompt(apmenu)
                        elif player.ap_focus >= 2 and player.ap_focus < 7: # If player has sepc'd AP less than 5 times, adds Guard
                            apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", f"Guard : {player.apcost + 1} AP", "Back"],),]
                            apchoice = inquirer.prompt(apmenu)
                        elif player.ap_focus >= 7: # If player has sepc'd AP 5 times, adds double hit
                            apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", f"Guard : {player.apcost + 1} AP", f"Double Slash : {player.apcost + 2}", "Back"],),]
                            apchoice = inquirer.prompt(apmenu)

                        if apchoice['AP Menu'] == f'Critical Slash : {player.apcost} AP':
                            if player.apcost > player.ap:
                                print("You do not have enough AP to do this!\n")
                            else:
                                player.ap -= player.apcost # Subtracts critcost from AP
                                enemy_health -= player.critical_slash(enemy)
                                enemyhit = 'Y'

                        elif apchoice['AP Menu'] == f"Steal : {player.apcost - 1} AP":
                            if (player.apcost - 1) > player.ap:
                                print("You do not have enough AP to do this!\n")
                            else:
                                player.ap -= (player.apcost - 1) # Subtracts stealcost from AP
                                if type(enemy) != Enemy or type(enemy) != Arena_Enemy:
                                    roll = random.randint(1, 20)
                                    if roll >= 13:
                                        if enemy.loot not in inventorydict: # Checks to see if loot item is already in inventory
                                            inventorydict[enemy.loot] = 1 # Sets value and adds to inventory if not in
                                        else:
                                            inventorydict[enemy.loot] += 1 # Adds one loot item to inventory if in
                                        input(f"You stole 1 {enemy.loot} from the {enemy.name}! Press [Enter] to continue.\n")
                                    else: 
                                        input(f"You were unable to steal anything from the {enemy.name}. Press [Enter] to continue.\n")
                                else:
                                    input(f"You tried to steal from the {enemy.name}, but it had nothing to steal! Press [Enter] to continue.\n")
                                enemyhit = 'Y'

                        elif apchoice['AP Menu'] == f"Guard : {player.apcost + 1} AP": # To function this, you would need to make the player class accept armor as an argument
                            if (player.apcost + 1) > player.ap:
                                print("You do not have enough AP to do this!\n")
                            else:
                                player.ap -= (player.apcost + 1) # Subtracts guardcost from AP
                                player.guard()
                                enemyhit = 'Y'

                        elif apchoice['AP Menu'] == f"Double Slash : {player.apcost + 2} AP":
                            if player.apcost > player.ap:
                                print("You do not have enough AP to do this!\n")
                            else:
                                player.ap -= (player.apcost + 1) # Subtracts doublehit from AP
                                enemy_health -= player.double_hit(enemy)
                                enemyhit = 'Y'

                        elif apchoice['AP Menu'] == 'Back':
                            pass

                    elif fightchoice['Fight Menu'] == 'Magic': # Magic Attack
                            print(f"{player.name} HP : {player.health} / {player.max_health} | {player.name} MP : {player.magic} / {player.max_magic}\n")
                            if player.magic_focus <= 2:
                                magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", "Back"],),]
                                magchoice = inquirer.prompt(magicmenu)
                            elif player.magic_focus > 2 and player.magic_focus <= 5: # lvl 4
                                magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", f"Windblade : {player.magcost + 2} MP", "Back"],),]
                                magchoice = inquirer.prompt(magicmenu)
                            elif player.magic_focus >= 7: # lvl 8
                                magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", f"Windblade : {player.magcost + 2} MP", f"Thunderclap : {player.magcost + 1} MP", "Back"],),]
                                magchoice = inquirer.prompt(magicmenu)

                            if magchoice['Magic Menu'] == f"Cure : {player.magcost - 1} MP":
                                if player.magic_heal() == 'Y':
                                    enemyhit = 'Y'

                            elif magchoice['Magic Menu'] == f"Firebolt : {player.magcost} MP":
                                if player.magic < player.magcost:
                                    input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                                else:
                                    enemy_health -= player.fire(enemy)
                                    enemyhit = 'Y'

                            elif magchoice['Magic Menu'] == f"Windblade : {player.magcost + 2} MP":
                                if player.magic < (player.magcost + 2):
                                    input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                                else:
                                    enemy_health -= player.windblade(enemy)
                                    enemyhit = 'Y'

                            elif magchoice['Magic Menu'] == f"Thunderclap : {player.magcost + 1} MP":
                                if player.magic < (player.magcost + 1):
                                    input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                                else:
                                    enemy_health -= player.thunderclap(enemy)
                                    enemyhit = 'Y'

                            elif magchoice['Magic Menu'] == 'Back':
                                pass

                    elif fightchoice['Fight Menu'] == 'Items':
                        itemmenu = [inquirer.List( 'Item Menu', message="Select an option", choices=[f"Potion : {inventorydict['Potion']}", f"Ether : {inventorydict['Ether']}", "Back"],),]
                        itemchoice = inquirer.prompt(itemmenu)

                        if itemchoice['Item Menu'] == f"Potion : {inventorydict['Potion']}":
                            if inventorydict['Potion'] >= 1: # Checks to ensure player actually has a potion to use
                                inventorydict['Potion'] -= 1 # Subtracts a potion from player inventory
                                healamount = random.randint(3, 10) # Healing amount
                                player.health += healamount # Adds healing amt to health
                                if player.health >= player.max_health: # Checks if player exceeded their max health, then reverts to max if so
                                    print(f"You healed to max health.\n")
                                    player.health = player.max_health
                                else: # Tells player their healing amount if not max
                                    print(f"You healed for {healamount} health.\n")
                                
                                if item_used == 'Y': # Enemy Hit if an item has been used this combat
                                    enemyhit = 'Y'

                                else: # Changes item_used to 'Y', items are free actions if not used in combat yet
                                    item_used = 'Y'
                            else:
                                print("You do not have any potions to use.\n")

                        elif itemchoice['Item Menu'] == f"Ether : {inventorydict['Ether']}":
                            if inventorydict['Ether'] >= 1: # Checks player inventory for an ether
                                inventorydict['Ether'] -= 1 # Subtracts an ether
                                etheramount = random.randint(2, 8) # MP restore amt
                                player.magic += etheramount # Adds MP to Magic pool
                                if player.magic >= player.max_magic: # Checks for max, restores to max if exceeded
                                    input(f"You restored to max magic.\n")
                                    player.magic = player.max_magic
                                else: # Tells restoration amt if not max
                                    input(f"You restored {etheramount} magic.\n")

                                if item_used == 'Y': # Enemy Hit if an item has been used this combat
                                    enemyhit = 'Y'

                                else: # Changes item_used to 'Y', items are free actions if not used in combat yet
                                    item_used = 'Y'
                            else: # Else for if the player attempts to use an item they don't have
                                print("You do not have any ether.\n")

                        elif itemchoice['Item Menu'] == "Back": # Goes back to fight options
                            continue

                    if enemy.condition == 'Burning':
                        burn_damage = random.randint(1, 4)
                        enemy_health -= burn_damage
                        input(f"The {enemy.name} was set on fire, they took {burn_damage} damage!\nPress [Enter] to continue.\n")

                    if enemy_health <= 0: # Win scenario checker, enemy death
                        player.experience += enemy.experience

                        if type(enemy) != Enemy: # Win Statements
                            if type(enemy) == Human_Enemy: # Checks enemy being of the human class (for loot AND gold)
                                player.gold += (enemy.gold)
                                print(f"The {enemy.name} was defeated! {enemy.experience} EXP gained.\n1 {enemy.loot} gained.\n{enemy.gold} Gold gained!\n")
                            else:
                                print(f"The {enemy.name} was defeated! {enemy.experience} EXP gained.\n1 {enemy.loot} gained.\n")
                        
                            if enemy.loot not in inventorydict: # Checks to see if loot item is already in inventory
                                inventorydict[enemy.loot] = 1 # Sets value and adds to inventory if not in
                            else:
                                inventorydict[enemy.loot] += 1 # Adds one loot item to inventory if in
                        else:
                            print(f"The {enemy.name} was defeated! {enemy.experience} EXP gained.\n")
                        break

                    # Enemy Hit
                    if enemyhit == 'Y': # If player selects 'Back' they won't be hit
                        if enemy.condition == 'Stunned':
                            input(f"As the lightning strikes the {enemy.name}, their body convulses and they fall to the ground, stunned.\nPress [Enter] to continue.\n")
                        else:
                            enemy.hit(player)

                    elif fightchoice['Fight Menu'] == 'Run':
                        enemy.run_hit(player)
                        
                        if player.health <= 0: # run player death checker
                            print("You have died!\n[GAME OVER]")
                            exit()
                        else:
                            print(f"You escape the {enemy.name}!\n")
                            break

            elif player.location == 'Accost':
                player.renown -= 3
                input(f'{enemy.name}: "You just made a big mistake!" Press [Enter] to continue.')
                while enemy_health > 0: # Verifies enemy not dead
                    enemyhit = 'N' # Enemy hit tracker
                    enemy.condition = 'Normal'
                            
                    if player.health <= 0: # Verifies player alive, kills game if not
                        print("You have died!\n[GAME OVER]")
                        break
                    
                    print(f"\n{enemy.name} HP : {enemy_health}\n") # Enemy Status print statement
                    print(f"""{player.name} HP : {player.health} / {player.max_health} | {player.name} MP : {player.magic} / {player.max_magic}
{player.name} AP : {player.ap} / {player.max_ap}\n""") # Player Status Print
                    fightmenu = [inquirer.List( 'Fight Menu', message = "Select an option", choices=["Attack", "Skills", "Magic", "Items"],),]
                    fightchoice = inquirer.prompt(fightmenu)

                    if fightchoice['Fight Menu'] == 'Attack': # Normal Weapon Attack
                        enemy_health -= player.hit(enemy)
                        enemyhit = 'Y'

                    elif fightchoice['Fight Menu'] == 'Skills': # Melee Skills
                        print(f"Player AP : {player.ap} / {player.max_ap}\n")
                        if player.ap_focus < 2: # If player has sepc'd AP less than 2 times (level 3 is when they can unlock Guard)
                            apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", "Back"],),]
                            apchoice = inquirer.prompt(apmenu)
                        elif player.ap_focus >= 2 and player.ap_focus < 7: # If player has sepc'd AP less than 5 times, adds Guard
                            apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", f"Guard : {player.apcost + 1} AP", "Back"],),]
                            apchoice = inquirer.prompt(apmenu)
                        elif player.ap_focus >= 7: # If player has sepc'd AP 5 times, adds double hit
                            apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", f"Guard : {player.apcost + 1} AP", f"Double Slash : {player.apcost + 2}", "Back"],),]
                            apchoice = inquirer.prompt(apmenu)

                        if apchoice['AP Menu'] == f'Critical Slash : {player.apcost} AP':
                            if player.apcost > player.ap:
                                print("You do not have enough AP to do this!\n")
                            else:
                                player.ap -= player.apcost # Subtracts critcost from AP
                                enemy_health -= player.critical_slash(enemy)
                                enemyhit = 'Y'

                        elif apchoice['AP Menu'] == f"Steal : {player.apcost - 1} AP":
                            if (player.apcost - 1) > player.ap:
                                print("You do not have enough AP to do this!\n")
                            else:
                                player.ap -= (player.apcost - 1) # Subtracts stealcost from AP
                                if type(enemy) != Enemy or type(enemy) != Arena_Enemy:
                                    roll = random.randint(1, 20)
                                    if roll >= 13:
                                        if enemy.loot not in inventorydict: # Checks to see if loot item is already in inventory
                                            inventorydict[enemy.loot] = 1 # Sets value and adds to inventory if not in
                                        else:
                                            inventorydict[enemy.loot] += 1 # Adds one loot item to inventory if in
                                        input(f"You stole 1 {enemy.loot} from the {enemy.name}! Press [Enter] to continue.\n")
                                    else: 
                                        input(f"You were unable to steal anything from the {enemy.name}. Press [Enter] to continue.\n")
                                else:
                                    input(f"You tried to steal from the {enemy.name}, but it had nothing to steal! Press [Enter] to continue.\n")
                                enemyhit = 'Y'

                        elif apchoice['AP Menu'] == f"Guard : {player.apcost + 1} AP": # To function this, you would need to make the player class accept armor as an argument
                            if (player.apcost + 1) > player.ap:
                                print("You do not have enough AP to do this!\n")
                            else:
                                player.ap -= (player.apcost + 1) # Subtracts guardcost from AP
                                player.guard()
                                enemyhit = 'Y'

                        elif apchoice['AP Menu'] == f"Double Slash : {player.apcost + 2} AP":
                            if player.apcost > player.ap:
                                print("You do not have enough AP to do this!\n")
                            else:
                                player.ap -= (player.apcost + 1) # Subtracts doublehit from AP
                                enemy_health -= player.double_hit(enemy)
                                enemyhit = 'Y'

                        elif apchoice['AP Menu'] == 'Back':
                            pass

                    elif fightchoice['Fight Menu'] == 'Magic': # Magic Attack
                        print(f"{player.name} HP : {player.health} / {player.max_health} | {player.name} MP : {player.magic} / {player.max_magic}\n")
                        if player.magic_focus <= 2:
                            magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", "Back"],),]
                            magchoice = inquirer.prompt(magicmenu)
                        elif player.magic_focus > 2 and player.magic_focus <= 5: # lvl 4
                            magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", f"Windblade : {player.magcost + 2} MP", "Back"],),]
                            magchoice = inquirer.prompt(magicmenu)
                        elif player.magic_focus >= 7: # lvl 8
                            magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", f"Windblade : {player.magcost + 2} MP", f"Thunderclap : {player.magcost + 1} MP", "Back"],),]
                            magchoice = inquirer.prompt(magicmenu)

                        if magchoice['Magic Menu'] == f"Cure : {player.magcost - 1} MP":
                            if player.magic_heal() == 'Y':
                                enemyhit = 'Y'

                        elif magchoice['Magic Menu'] == f"Firebolt : {player.magcost} MP":
                            if player.magic < player.magcost:
                                input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                            else:
                                enemy_health -= player.fire(enemy)
                                enemyhit = 'Y'

                        elif magchoice['Magic Menu'] == f"Windblade : {player.magcost + 2} MP":
                            if player.magic < (player.magcost + 2):
                                input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                            else:
                                enemy_health -= player.windblade(enemy)
                                enemyhit = 'Y'

                        elif magchoice['Magic Menu'] == f"Thunderclap : {player.magcost + 1} MP":
                            if player.magic < (player.magcost + 1):
                                input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                            else:
                                enemy_health -= player.thunderclap(enemy)
                                enemyhit = 'Y'

                        elif magchoice['Magic Menu'] == 'Back':
                            pass

                    elif fightchoice['Fight Menu'] == 'Items':
                        itemmenu = [inquirer.List( 'Item Menu', message="Select an option", choices=[f"Potion : {inventorydict['Potion']}", f"Ether : {inventorydict['Ether']}", "Back"],),]
                        itemchoice = inquirer.prompt(itemmenu)

                        if itemchoice['Item Menu'] == f"Potion : {inventorydict['Potion']}":
                            if inventorydict['Potion'] >= 1: # Checks to ensure player actually has a potion to use
                                inventorydict['Potion'] -= 1 # Subtracts a potion from player inventory
                                healamount = random.randint(3, 10) # Healing amount
                                player.health += healamount # Adds healing amt to health
                                if player.health >= player.max_health: # Checks if player exceeded their max health, then reverts to max if so
                                    print(f"You healed to max health.\n")
                                    player.health = player.max_health
                                else: # Tells player their healing amount if not max
                                    print(f"You healed for {healamount} health.\n")
                                
                                if item_used == 'Y': # Enemy Hit if an item has been used this combat
                                    enemyhit = 'Y'

                                else: # Changes item_used to 'Y', items are free actions if not used in combat yet
                                    item_used = 'Y'
                            else:
                                print("You do not have any potions to use.\n")

                        elif itemchoice['Item Menu'] == f"Ether : {inventorydict['Ether']}":
                            if inventorydict['Ether'] >= 1: # Checks player inventory for an ether
                                inventorydict['Ether'] -= 1 # Subtracts an ether
                                etheramount = random.randint(2, 8) # MP restore amt
                                player.magic += etheramount # Adds MP to Magic pool
                                if player.magic >= player.max_magic: # Checks for max, restores to max if exceeded
                                    input(f"You restored to max magic.\n")
                                    player.magic = player.max_magic
                                else: # Tells restoration amt if not max
                                    input(f"You restored {etheramount} magic.\n")

                                if item_used == 'Y': # Enemy Hit if an item has been used this combat
                                    enemyhit = 'Y'

                                else: # Changes item_used to 'Y', items are free actions if not used in combat yet
                                    item_used = 'Y'
                            else: # Else for if the player attempts to use an item they don't have
                                print("You do not have any ether.\n")

                        elif itemchoice['Item Menu'] == "Back": # Goes back to fight options
                            continue

                    if enemy.condition == 'Burning':
                        burn_damage = random.randint(1, 4)
                        enemy_health -= burn_damage
                        input(f"The {enemy.name} was set on fire, they took {burn_damage} damage!\nPress [Enter] to continue.\n")

                    if enemy_health <= 0: # Win scenario checker, enemy death
                        player.experience += enemy.experience
                        player.renown -= 5
                        player.gold += enemy.gold
                        print(f"The {enemy.name} lies dead at your feet.\n\n{enemy.experience} EXP gained.\n{enemy.gold} Gold gained.\n\n")
                        break

                    # Enemy Hit
                    if enemyhit == 'Y': # If player selects 'Back' they won't be hit
                        if enemy.condition == 'Stunned':
                            input(f"As the lightning strikes the {enemy.name}, their body convulses and they fall to the ground, stunned.\nPress [Enter] to continue.\n")
                        else:
                            enemy.hit(player)
            
        elif choice['Menu'] == 'Notice Board': # Added choice for the tavern, to pick up radiant quests
            input("""As you approach the notice board, you see a plethora of miscellaneous tasks by the local populace. Some
tasks describe needing to dispose of various beasts and some describe parcel delivery tasks. Not much, but it's honest work. 
Press [Enter] to continue.""")
            noticemenu = [inquirer.List( 'Notice Menu', message="Do you wish to take a notice from the board? ", choices=["Yes", "No"],),]
            noticechoice = inquirer.prompt(noticemenu)

            if noticechoice['Notice Menu'] == 'Yes' and questNumberdict['Quests'] < 1:
                # The lines in this if will gen a random quest for the player
                lootlist = []
                if player.level >= 1 and player.level <= 3: # If level one to three, player will encounter these three
                    lootlist.append(wolf.loot)
                    lootlist.append(forest_spider.loot)
                    lootlist.append(boar.loot)
                if player.level >= 2 and player.level <= 5: # If level 2 to 5, player can encounter these enemies
                    lootlist.append(dire_wolf.loot)
                    lootlist.append(winged_wind_serpent.loot)
                    lootlist.append(wood_runner.loot)
                    lootlist.append(bandit_miscreant.loot)
                if player.level >= 3 and player.level <= 6: # If level 3 to 6, player can encounter these enemies
                    lootlist.append(black_bear.loot)
                    lootlist.append(winged_fire_serpent.loot)
                if player.level >= 4 and player.level <= 7: # If level 4 to 7, player can encounter these enemies
                    lootlist.append(bandit_raider.loot)
                    lootlist.append(elfmage_apprentice.loot)
                    lootlist.append(badger.loot)
                if player.level >= 5 and player.level <= 8: # If level 5 to 8, player can encounter these enemies
                    lootlist.append(brown_bear.loot)
                    lootlist.append(Ftroll.loot)
                if player.level >= 6 and player.level <= 9: # If level 6 to 9, player can encounter these enemies
                    lootlist.append(skeleton_warrior.loot)
                    lootlist.append(Fogre.loot)
                    lootlist.append(elfmage_scholar.loot)
                    lootlist.append(Ptroll.loot)
                if player.level >= 7 and player.level <= 10: # If level 7 to 10, player can encounter these enemies
                    lootlist.append(skeleton_archer.loot)
                    lootlist.append(bandit_pillager.loot)
                    lootlist.append(psnake.loot)
                if player.level >= 8 and player.level <= 11: # If level 8 to 11, player can encounter these enemies
                    lootlist.append(minotaur.loot)
                if player.level >= 9 and player.level <= 12: # If level 8 to 11, player can encounter these enemies
                    if 'Steel Bar' not in lootlist:
                        lootlist.append(bandit_headtaker.loot)
                    if 'Drake Fang' not in lootlist:
                        lootlist.append(fire_drake.loot)
                if player.level >= 10 and player.level <= 13: # If level 8 to 11, player can encounter these enemies
                    if 'Steel Bar' not in lootlist:
                        lootlist.append(bandit_arsonist.loot)
                if player.level >= 11 and player.level <= 14: # If level 8 to 11, player can encounter these enemies
                    if 'Drake Fang' not in lootlist:
                        lootlist.append(poison_drake.loot)
                if player.level >= 13 and player.level <= 16: # If level 13 to 16, player can encounter these enemies
                    if 'Drake Fang' not in lootlist:
                        lootlist.append(wind_drake)

                questNumberdict['Quests'] += 1
                questNumberdict['Quest Amount'] = random.randint(2, 5)
                questNamedict['Quest Item'] = random.choice(lootlist)

                if questNamedict['Quest Item'] == 'Wolf Pelt' or questNamedict['Quest Item'] == 'Boar Tusk':
                    questNumberdict['Quest Pay'] = (questNumberdict['Quest Amount'] * 3)
                elif questNamedict['Quest Item'] == 'Spider Venom' or questNamedict['Quest Item'] == 'Elm Bark':
                    questNumberdict['Quest Pay'] = (questNumberdict['Quest Amount'] * 4)
                elif questNamedict['Quest Item'] == 'Iron Bar' or questNamedict['Quest Item'] == 'Dire Wolf Pelt' or questNamedict['Quest Item'] == 'Troll Tooth':
                    questNumberdict['Quest Pay'] = (questNumberdict['Quest Amount'] * 6)
                elif questNamedict['Quest Item'] == 'Black Bear Pelt' or questNamedict['Quest Item'] == 'Steel Bar' or questNamedict['Quest Item'] == 'Brown Bear Pelt' or questNamedict['Quest Item'] == 'Ogre Tooth':
                    questNumberdict['Quest Pay'] = (questNumberdict['Quest Amount'] * 12)
                elif questNamedict['Quest Item'] == 'Elven Ring' or questNamedict['Quest Item'] == 'Minotaur Horn' or questNamedict['Quest Item'] == 'Garnet Ring':
                    questNumberdict['Quest Pay'] = (questNumberdict['Quest Amount'] * 18)
                elif questNamedict['Quest Item'] == 'Pebble' or questNamedict['Quest Item'] == 'Bone':
                    questNumberdict['Quest Pay'] = (questNumberdict['Quest Amount'] * 1)

                if questNumberdict['Quest Amount'] > 1: # If statement to check questAmount to correctly gramatically format quest
                    input(f"Your quest is to obtain {questNumberdict['Quest Amount']} {questNamedict['Quest Item']}s. Return to the Under Heaven with the {questNumberdict['Quest Amount']} {questNamedict['Quest Item']}s to receive {questNumberdict['Quest Pay']} Gold.\nPress [Enter] to continue.\n")
                else:
                    input(f"Your quest is to obtain {questNumberdict['Quest Amount']} {questNamedict['Quest Item']}. Return to the Under Heaven with the {questNamedict['Quest Item']} to receive {questNumberdict['Quest Pay']} Gold.\nPress [Enter] to continue.\n")

            elif noticechoice['Notice Menu'] == 'No':
                print("You did not take a notice from the Notice Board.\n")
            else:
                print("You already have a notice! Your objective can be found in the Status Menu.\n")

        elif choice['Menu'] == 'Shop': # Shopping, yay! "Let's get some shoes."
            shoplocmenu = [inquirer.List( 'Shop Choice Menu', message="Where would you like to shop? ", choices=["Sure Strike Armaments", "Marl's Magic Emporium", "Stonewall Protections", "Isla's Apothecary", "Dalmek's Pawn", "Back"],),]
            shoplocchoice = inquirer.prompt(shoplocmenu)

            if shoplocchoice['Shop Choice Menu'] == 'Sure Strike Armaments': # Sure Strike Arms
                while True: # While loop to remain in store until you leave
                    shopmenu = [inquirer.List( 'Shop Menu', message="Welcome to Sure Strike Armaments! Only quality work is sold here. We have swords, maces, and greatswords! ", choices=["Swords", "Maces", "Greatswords", "Leave"],),]
                    shopchoice = inquirer.prompt(shopmenu)

                    if shopchoice['Shop Menu'] == 'Swords':
                        while True: # While loop to remain in buy until you select other options
                            print(f"Your gold: {player.gold}")
                            ssabuymenu = [inquirer.List( 'SSA Shop Menu', message="We offer a great selection, what would you like to buy? ", choices=["Steel Longsword", "Silver Longsword", "Mythril Longsword", "Other Options"],),]
                            ssabuychoice = inquirer.prompt(ssabuymenu)

                            if ssabuychoice['SSA Shop Menu'] == 'Steel Longsword':
                                if ssabuychoice['SSA Shop Menu'] in inventorydict or player.weapon == ssabuychoice['SSA Shop Menu']:
                                    print(f"You already have a {ssabuychoice['SSA Shop Menu']}!\n")
                                else:
                                    if player.gold < weapons[ssabuychoice['SSA Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {ssabuychoice['SSA Shop Menu']}, it costs {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the {ssabuychoice['SSA Shop Menu']} for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold? Attack + 2/AP Cost + 1", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= weapons[ssabuychoice['SSA Shop Menu']]['Price']
                                            inventorydict[player.weapon] = 1 # Adds old weapon to inventory
                                            player.weapon = f"{ssabuychoice['SSA Shop Menu']}"
                                            print(f"You purchased and equipped the {player.weapon} for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {ssabuychoice['SSA Shop Menu']}.\n")

                            elif ssabuychoice['SSA Shop Menu'] == 'Silver Longsword':
                                if ssabuychoice['SSA Shop Menu'] in inventorydict or player.weapon == ssabuychoice['SSA Shop Menu']:
                                    print(f"You already have a {ssabuychoice['SSA Shop Menu']}!\n")
                                else:
                                    if player.gold < weapons[ssabuychoice['SSA Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {ssabuychoice['SSA Shop Menu']}, it costs {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the {ssabuychoice['SSA Shop Menu']} for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold? Attack + 2/AP Cost + 1", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= weapons[ssabuychoice['SSA Shop Menu']]['Price']
                                            inventorydict[player.weapon] = 1 # Adds old weapon to inventory
                                            player.weapon = f"{ssabuychoice['SSA Shop Menu']}"
                                            print(f"You purchased and equipped the {player.weapon} for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {ssabuychoice['SSA Shop Menu']}.\n")

                            elif ssabuychoice['SSA Shop Menu'] == 'Mythril Longsword':
                                if ssabuychoice['SSA Shop Menu'] in inventorydict or player.weapon == ssabuychoice['SSA Shop Menu']:
                                    print(f"You already have a {ssabuychoice['SSA Shop Menu']}!\n")
                                else:
                                    if player.gold < weapons[ssabuychoice['SSA Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {ssabuychoice['SSA Shop Menu']}, it costs {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the {ssabuychoice['SSA Shop Menu']} for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold? Attack + 2/AP Cost + 1", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= weapons[ssabuychoice['SSA Shop Menu']]['Price']
                                            inventorydict[player.weapon] = 1 # Adds old weapon to inventory
                                            player.weapon = f"{ssabuychoice['SSA Shop Menu']}"
                                            print(f"You purchased and equipped the {player.weapon} for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {ssabuychoice['SSA Shop Menu']}.\n")

                            elif ssabuychoice['SSA Shop Menu'] == 'Other Options':
                                break

                    elif shopchoice['Shop Menu'] == 'Maces':
                        while True: # While loop to remain in buy until you select other options
                            print(f"Your gold: {player.gold}")
                            ssabuymenu = [inquirer.List( 'SSA Shop Menu', message="We offer a great selection, what would you like to buy? ", choices=["Steel Mace", "Silver Mace", "Mythril Mace", "Other Options"],),]
                            ssabuychoice = inquirer.prompt(ssabuymenu)

                            if ssabuychoice['SSA Shop Menu'] == 'Steel Mace':
                                if ssabuychoice['SSA Shop Menu'] in inventorydict or player.weapon == ssabuychoice['SSA Shop Menu']:
                                    print(f"You already have a {ssabuychoice['SSA Shop Menu']}!\n")
                                else:
                                    if player.gold < weapons[ssabuychoice['SSA Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {ssabuychoice['SSA Shop Menu']}, it costs {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the {ssabuychoice['SSA Shop Menu']} for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold? Attack + 2/AP Cost + 1", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= weapons[ssabuychoice['SSA Shop Menu']]['Price']
                                            inventorydict[player.weapon] = 1 # Adds old weapon to inventory
                                            player.weapon = f"{ssabuychoice['SSA Shop Menu']}"
                                            print(f"You purchased and equipped the {player.weapon} for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {ssabuychoice['SSA Shop Menu']}.\n")

                            elif ssabuychoice['SSA Shop Menu'] == 'Silver Mace':
                                if ssabuychoice['SSA Shop Menu'] in inventorydict or player.weapon == ssabuychoice['SSA Shop Menu']:
                                    print(f"You already have a {ssabuychoice['SSA Shop Menu']}!\n")
                                else:
                                    if player.gold < weapons[ssabuychoice['SSA Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {ssabuychoice['SSA Shop Menu']}, it costs {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the {ssabuychoice['SSA Shop Menu']} for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold? Attack + 4/AP Cost + 1", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= weapons[ssabuychoice['SSA Shop Menu']]['Price']
                                            inventorydict[player.weapon] = 1 # Adds old weapon to inventory
                                            player.weapon = f"{ssabuychoice['SSA Shop Menu']}"
                                            print(f"You purchased and equipped the {player.weapon} for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {ssabuychoice['SSA Shop Menu']}.\n")

                            elif ssabuychoice['SSA Shop Menu'] == 'Mythril Mace':
                                if ssabuychoice['SSA Shop Menu'] in inventorydict or player.weapon == ssabuychoice['SSA Shop Menu']:
                                    print(f"You already have a {ssabuychoice['SSA Shop Menu']}!\n")
                                else:
                                    if player.gold < weapons[ssabuychoice['SSA Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {ssabuychoice['SSA Shop Menu']}, it costs {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the {ssabuychoice['SSA Shop Menu']} for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold? Attack + 7/AP Cost + 1", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= weapons[ssabuychoice['SSA Shop Menu']]['Price']
                                            inventorydict[player.weapon] = 1 # Adds old weapon to inventory
                                            player.weapon = f"{ssabuychoice['SSA Shop Menu']}"
                                            print(f"You purchased and equipped the {player.weapon} for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {ssabuychoice['SSA Shop Menu']}.\n")

                            elif ssabuychoice['SSA Shop Menu'] == 'Other Options':
                                break

                    elif shopchoice['Shop Menu'] == 'Greatswords':
                        while True: # While loop to remain in buy until you select other options
                            print(f"Your gold: {player.gold}")
                            ssabuymenu = [inquirer.List( 'SSA Shop Menu', message="We offer a great selection, what would you like to buy? ", choices=["Steel Greatsword", "Silver Greatsword", "Mythril Greatsword", "Other Options"],),]
                            ssabuychoice = inquirer.prompt(ssabuymenu)

                            if ssabuychoice['SSA Shop Menu'] == 'Steel Greatsword':
                                if ssabuychoice['SSA Shop Menu'] in inventorydict or player.weapon == ssabuychoice['SSA Shop Menu']:
                                    print(f"You already have a {ssabuychoice['SSA Shop Menu']}!\n")
                                else:
                                    if player.gold < weapons[ssabuychoice['SSA Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {ssabuychoice['SSA Shop Menu']}, it costs {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the Steel Mace for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold? Attack + 4/AP Cost + 3", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= weapons[ssabuychoice['SSA Shop Menu']]['Price']
                                            inventorydict[player.weapon] = 1 # Adds old weapon to inventory
                                            player.weapon = f"{ssabuychoice['SSA Shop Menu']}"
                                            print(f"You purchased and equipped the {player.weapon} for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {ssabuychoice['SSA Shop Menu']}.\n")

                            elif ssabuychoice['SSA Shop Menu'] == 'Silver Greatsword':
                                if ssabuychoice['SSA Shop Menu'] in inventorydict or player.weapon == ssabuychoice['SSA Shop Menu']:
                                    print(f"You already have a {ssabuychoice['SSA Shop Menu']}!\n")
                                else:
                                    if player.gold < weapons[ssabuychoice['SSA Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {ssabuychoice['SSA Shop Menu']}, it costs {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the Steel Mace for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold? Attack + 6/AP Cost + 3", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= weapons[ssabuychoice['SSA Shop Menu']]['Price']
                                            inventorydict[player.weapon] = 1 # Adds old weapon to inventory
                                            player.weapon = f"{ssabuychoice['SSA Shop Menu']}"
                                            print(f"You purchased and equipped the {player.weapon} for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {ssabuychoice['SSA Shop Menu']}.\n")

                            elif ssabuychoice['SSA Shop Menu'] == 'Mythril Greatsword':
                                if ssabuychoice['SSA Shop Menu'] in inventorydict or player.weapon == ssabuychoice['SSA Shop Menu']:
                                    print(f"You already have a {ssabuychoice['SSA Shop Menu']}!\n")
                                else:
                                    if player.gold < weapons[ssabuychoice['SSA Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {ssabuychoice['SSA Shop Menu']}, it costs {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the Steel Mace for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold? Attack + 9/AP Cost + 3", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= weapons[ssabuychoice['SSA Shop Menu']]['Price']
                                            inventorydict[player.weapon] = 1 # Adds old weapon to inventory
                                            player.weapon = f"{ssabuychoice['SSA Shop Menu']}"
                                            print(f"You purchased and equipped the {player.weapon} for {weapons[ssabuychoice['SSA Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {ssabuychoice['SSA Shop Menu']}.\n")

                            elif ssabuychoice['SSA Shop Menu'] == 'Other Options':
                                break

                    elif shopchoice['Shop Menu'] == 'Leave':
                        print("Thank you for coming into Sure Strike Armaments!\n")
                        break

            elif shoplocchoice['Shop Choice Menu'] == "Marl's Magic Emporium": # Marl's Magic
                while True: # While loop to remain in store until you leave
                    shopmenu = [inquirer.List( 'Shop Menu', message="Welcome to Marl's Magic Emporium! I've got all sorts of items any mage could want! ", choices=["Staves", "Robes", "Leave"],),]
                    shopchoice = inquirer.prompt(shopmenu)

                    if shopchoice['Shop Menu'] == 'Staves':
                        while True:
                            print(f"Your gold: {player.gold}")
                            mmebuymenu = [inquirer.List( 'MME Shop Menu', message="Here are my staves! Would you like one? ", choices=["Oak Staff", "Hickory Staff", "Mahogany Staff", "Ebony Staff", "Other Options"],),]
                            mmebuychoice = inquirer.prompt(mmebuymenu)

                            if mmebuychoice['MME Shop Menu'] == 'Oak Staff':
                                if mmebuychoice['MME Shop Menu'] in inventorydict or player.weapon == mmebuychoice['MME Shop Menu']:
                                    print(f"You already have a {mmebuychoice['MME Shop Menu']}!\n")
                                else:
                                    if player.gold < weapons[mmebuychoice['MME Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {mmebuychoice['MME Shop Menu']}, it costs {weapons[mmebuychoice['MME Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the {mmebuychoice['MME Shop Menu']} for {weapons[mmebuychoice['MME Shop Menu']]['Price']} Gold? Magic Attack + 2", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= weapons[mmebuychoice['MME Shop Menu']]['Price']
                                            inventorydict[player.weapon] = 1 # Adds old weapon to inventory
                                            player.weapon = f"{mmebuychoice['MME Shop Menu']}"
                                            print(f"You purchased and equipped the {player.weapon} for {weapons[mmebuychoice['MME Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {mmebuychoice['MME Shop Menu']}.\n")

                            elif mmebuychoice['MME Shop Menu'] == 'Hickory Staff':
                                if mmebuychoice['MME Shop Menu'] in inventorydict or player.weapon == mmebuychoice['MME Shop Menu']:
                                    print(f"You already have a {mmebuychoice['MME Shop Menu']}!\n")
                                else:
                                    if player.gold < weapons[mmebuychoice['MME Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {mmebuychoice['MME Shop Menu']}, it costs {weapons[mmebuychoice['MME Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the {mmebuychoice['MME Shop Menu']} for {weapons[mmebuychoice['MME Shop Menu']]['Price']} Gold? Magic Attack + 5/MP Cost + 1", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= weapons[mmebuychoice['MME Shop Menu']]['Price']
                                            inventorydict[player.weapon] = 1 # Adds old weapon to inventory
                                            player.weapon = f"{mmebuychoice['MME Shop Menu']}"
                                            print(f"You purchased and equipped the {player.weapon} for {weapons[mmebuychoice['MME Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {mmebuychoice['MME Shop Menu']}.\n")
                            
                            elif mmebuychoice['MME Shop Menu'] == 'Mahogany Staff':
                                if mmebuychoice['MME Shop Menu'] in inventorydict or player.weapon == mmebuychoice['MME Shop Menu']:
                                    print(f"You already have a {mmebuychoice['MME Shop Menu']}!\n")
                                else:
                                    if player.gold < weapons[mmebuychoice['MME Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {mmebuychoice['MME Shop Menu']}, it costs {weapons[mmebuychoice['MME Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the {mmebuychoice['MME Shop Menu']} for {weapons[mmebuychoice['MME Shop Menu']]['Price']} Gold? Magic Attack + 8/MP Cost + 2", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= weapons[mmebuychoice['MME Shop Menu']]['Price']
                                            inventorydict[player.weapon] = 1 # Adds old weapon to inventory
                                            player.weapon = f"{mmebuychoice['MME Shop Menu']}"
                                            print(f"You purchased and equipped the {player.weapon} for {weapons[mmebuychoice['MME Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {mmebuychoice['MME Shop Menu']}.\n")

                            elif mmebuychoice['MME Shop Menu'] == 'Ebony Staff':
                                if mmebuychoice['MME Shop Menu'] in inventorydict or player.weapon == mmebuychoice['MME Shop Menu']:
                                    print(f"You already have a {mmebuychoice['MME Shop Menu']}!\n")
                                else:
                                    if player.gold < weapons[mmebuychoice['MME Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {mmebuychoice['MME Shop Menu']}, it costs {weapons[mmebuychoice['MME Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the {mmebuychoice['MME Shop Menu']} for {weapons[mmebuychoice['MME Shop Menu']]['Price']} Gold? Magic Attack + 12/MP Cost + 4", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= weapons[mmebuychoice['MME Shop Menu']]['Price']
                                            inventorydict[player.weapon] = 1 # Adds old weapon to inventory
                                            player.weapon = f"{mmebuychoice['MME Shop Menu']}"
                                            print(f"You purchased and equipped the {player.weapon} for {weapons[mmebuychoice['MME Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {mmebuychoice['MME Shop Menu']}.\n")
                            
                            elif mmebuychoice['MME Shop Menu'] == 'Other Options':
                                break

                    elif shopchoice['Shop Menu'] == 'Robes':
                        while True:
                            print(f"Your gold: {player.gold}")
                            mmebuymenu = [inquirer.List( 'MME Shop Menu', message="Here are my robes! Would you like one? ", choices=["Novice Robe", "Silk Robe", "Mythril Robe", "Other Options"],),]
                            mmebuychoice = inquirer.prompt(mmebuymenu)

                            if mmebuychoice['MME Shop Menu'] == 'Novice Robe':
                                if mmebuychoice['MME Shop Menu'] in inventorydict or player.armor == mmebuychoice['MME Shop Menu']:
                                    print(f"You already have a {mmebuychoice['MME Shop Menu']}!\n")
                                else:
                                    if player.gold < magic_armors[mmebuychoice['MME Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {mmebuychoice['MME Shop Menu']}, it costs {magic_armors[mmebuychoice['MME Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the {mmebuychoice['MME Shop Menu']} for {magic_armors[mmebuychoice['MME Shop Menu']]['Price']} Gold? MP Cost - 1", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= magic_armors[mmebuychoice['MME Shop Menu']]['Price']
                                            inventorydict[player.armor] = 1 # Adds old weapon to inventory
                                            player.armor = f"{mmebuychoice['MME Shop Menu']}"
                                            print(f"You purchased and equipped the {player.armor} for {magic_armors[mmebuychoice['MME Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {mmebuychoice['MME Shop Menu']}.\n")

                            elif mmebuychoice['MME Shop Menu'] == 'Silk Robe':
                                if mmebuychoice['MME Shop Menu'] in inventorydict or player.armor == mmebuychoice['MME Shop Menu']: # Checks player for attempted purchase
                                    print(f"You already have a {mmebuychoice['MME Shop Menu']}!\n")
                                else:
                                    if player.gold < magic_armors[mmebuychoice['MME Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {mmebuychoice['MME Shop Menu']}, it costs {magic_armors[mmebuychoice['MME Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the {mmebuychoice['MME Shop Menu']} for {magic_armors[mmebuychoice['MME Shop Menu']]['Price']} Gold? MP Cost - 1/Defense + 1 ", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= magic_armors[mmebuychoice['MME Shop Menu']]['Price']
                                            inventorydict[player.armor] = 1 # Adds old weapon to inventory
                                            player.armor = f"{mmebuychoice['MME Shop Menu']}"
                                            print(f"You purchased and equipped the {player.armor} for {magic_armors[mmebuychoice['MME Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {mmebuychoice['MME Shop Menu']}.\n")
                            
                            elif mmebuychoice['MME Shop Menu'] == 'Mythril Robe':
                                if mmebuychoice['MME Shop Menu'] in inventorydict or player.armor == mmebuychoice['MME Shop Menu']: # Checks player for attempted purchase
                                    print(f"You already have a {mmebuychoice['MME Shop Menu']}!\n")
                                else:
                                    if player.gold < magic_armors[mmebuychoice['MME Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {mmebuychoice['MME Shop Menu']}, it costs {magic_armors[mmebuychoice['MME Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the {mmebuychoice['MME Shop Menu']} for {magic_armors[mmebuychoice['MME Shop Menu']]['Price']} Gold? MP Cost - 2/Defense + 2 ", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= magic_armors[mmebuychoice['MME Shop Menu']]['Price']
                                            inventorydict[player.armor] = 1 # Adds old weapon to inventory
                                            player.armor = f"{mmebuychoice['MME Shop Menu']}"
                                            print(f"You purchased and equipped the {player.armor} for {magic_armors[mmebuychoice['MME Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {mmebuychoice['MME Shop Menu']}.\n")
                            
                            elif mmebuychoice['MME Shop Menu'] == 'Other Options':
                                break

                    elif shopchoice['Shop Menu'] == 'Leave':
                        print("Thank's for your visit to Marl's!\n")
                        break

            elif shoplocchoice['Shop Choice Menu'] == 'Stonewall Protections': # Stonewall Protections
                while True: # While loop to remain in store until you leave
                    shopmenu = [inquirer.List( 'Shop Menu', message="Welcome to Stonewall Protections! The right armor can get you out of a tough spot! ", choices=["Buy", "Leave"],),]
                    shopchoice = inquirer.prompt(shopmenu)

                    if shopchoice['Shop Menu'] == 'Buy':
                        while True:
                            print(f"Your gold: {player.gold}")
                            spbuymenu = [inquirer.List( 'SP Shop Menu', message="We offer a great selection, what would you like to buy? ", choices=["Iron Armor", "Steel Armor", "Mythril Armor", "Other Options"],),]
                            spbuychoice = inquirer.prompt(spbuymenu)

                            if spbuychoice['SP Shop Menu'] == 'Iron Armor':
                                if spbuychoice['SP Shop Menu'] in inventorydict or player.armor == spbuychoice['SP Shop Menu']:
                                    print(f"You already have a {spbuychoice['SP Shop Menu']}!\n")
                                else:
                                    if player.gold < armors[spbuychoice['SP Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {spbuychoice['SP Shop Menu']}, it costs {armors[spbuychoice['SP Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the {spbuychoice['SP Shop Menu']} for {armors[spbuychoice['SP Shop Menu']]['Price']} Gold? MP Cost - 1", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= magic_armors[spbuychoice['SP Shop Menu']]['Price']
                                            inventorydict[player.armor] = 1 # Adds old weapon to inventory
                                            player.armor = f"{spbuychoice['SP Shop Menu']}"
                                            print(f"You purchased and equipped the {player.armor} for {magic_armors[spbuychoice['SP Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {spbuychoice['SP Shop Menu']}.\n")

                            elif spbuychoice['SP Shop Menu'] == 'Steel Armor':
                                if spbuychoice['SP Shop Menu'] in inventorydict or player.armor == spbuychoice['SP Shop Menu']:
                                    print(f"You already have a {spbuychoice['SP Shop Menu']}!\n")
                                else:
                                    if player.gold < armors[spbuychoice['SP Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {spbuychoice['SP Shop Menu']}, it costs {armors[spbuychoice['SP Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the {spbuychoice['SP Shop Menu']} for {armors[spbuychoice['SP Shop Menu']]['Price']} Gold? MP Cost - 1", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= magic_armors[spbuychoice['SP Shop Menu']]['Price']
                                            inventorydict[player.armor] = 1 # Adds old weapon to inventory
                                            player.armor = f"{spbuychoice['SP Shop Menu']}"
                                            print(f"You purchased and equipped the {player.armor} for {magic_armors[spbuychoice['SP Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {spbuychoice['SP Shop Menu']}.\n")
                            
                            elif spbuychoice['SP Shop Menu'] == 'Mythril Armor':
                                if spbuychoice['SP Shop Menu'] in inventorydict or player.armor == spbuychoice['SP Shop Menu']:
                                    print(f"You already have a {spbuychoice['SP Shop Menu']}!\n")
                                else:
                                    if player.gold < armors[spbuychoice['SP Shop Menu']]['Price']: # Big call just to get price from dict
                                        print(f"You do not have enough to purchase the {spbuychoice['SP Shop Menu']}, it costs {armors[spbuychoice['SP Shop Menu']]['Price']} Gold.\n")
                                    else:
                                        print(f"Your gold: {player.gold}")
                                        confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Purchase and equip the {spbuychoice['SP Shop Menu']} for {armors[spbuychoice['SP Shop Menu']]['Price']} Gold? MP Cost - 1", choices=["Yes", "No"],),]
                                        confirmchoice = inquirer.prompt(confirmmenu)

                                        if confirmchoice['Confirm Menu'] == "Yes":
                                            player.gold -= magic_armors[spbuychoice['SP Shop Menu']]['Price']
                                            inventorydict[player.armor] = 1 # Adds old weapon to inventory
                                            player.armor = f"{spbuychoice['SP Shop Menu']}"
                                            print(f"You purchased and equipped the {player.armor} for {magic_armors[spbuychoice['SP Shop Menu']]['Price']} Gold.\n")
                                        else:
                                            print(f"You did not purchase the {spbuychoice['SP Shop Menu']}.\n")
                            
                            elif spbuychoice['SP Shop Menu'] == 'Other Options':
                                break
                                    
                    elif shopchoice['Shop Menu'] == 'Leave':
                        print("Thank you for coming into Stonewall Protections!\n")
                        break

            elif shoplocchoice['Shop Choice Menu'] == "Isla's Apothecary": # Isla's Apothecary
                while True: # While loop to remain in store until you leave
                    shopmenu = [inquirer.List( 'Shop Menu', message="Welcome to Isla\'s Apothecary! What would you like to do? ", choices=["Buy", "Leave"],),]
                    shopchoice = inquirer.prompt(shopmenu)

                    if shopchoice['Shop Menu'] == 'Buy':
                        while True:
                            print(f"Your gold: {player.gold}")
                            iabuymenu = [inquirer.List( 'IA Shop Menu', message="We offer a great selection, what would you like to buy? ", choices=["Potion : 15 Gold", "Ether : 25 Gold", "Other Options"],),]
                            iabuychoice = inquirer.prompt(iabuymenu)

                            if iabuychoice['IA Shop Menu'] == 'Potion : 15 Gold':
                                if player.gold < 15:
                                    print("You do not have enough gold for a Potion!\n")
                                else:
                                    player.gold -= 15
                                    inventorydict['Potion'] += 1
                                    print("You purchased 1 Potion!")

                            elif iabuychoice['IA Shop Menu'] == 'Ether : 25 Gold':
                                if player.gold < 25:
                                    print("You do not have enough gold for an Ether!\n")
                                else:
                                    player.gold -= 25
                                    inventorydict['Ether'] += 1
                                    print("You purchased 1 Ether!")

                            elif iabuychoice['IA Shop Menu'] == 'Other Options':
                                break

                    elif shopchoice['Shop Menu'] == 'Leave':
                        print("Thank you for coming into the Apothecary!\n")
                        break

            elif shoplocchoice['Shop Choice Menu'] == "Dalmek's Pawn": # Dalmek's Pawn
                lootsell = ['Pebble', 'Minotaur Horn', 'Bone', 'Steel Bar', 'Wolf Pelt', 'Boar Tusk', 'Spider Venom', 'Dire Wolf Pelt', 
                            'Elm Bark', 'Iron Bar', 'Black Bear Pelt', 'Brown Bear Pelt', 'Elven Ring', 'Troll Tooth', 'Ogre Tooth', 'Garnet Ring','Badger Claw',
                            'Snake Venom', 'Serpent Fang', 'Drake Fang', "Anguis' Fang"]
                while True: # While loop to remain in store until you leave
                    shopmenu = [inquirer.List( 'Shop Menu', message="Welcome to Dalmek's Pawn! We buy various odds and ends from adventurers like you.", choices=["Sell", "Leave"],),]
                    shopchoice = inquirer.prompt(shopmenu)

                    if shopchoice['Shop Menu'] == 'Sell': # Interactive menu for player inventory
                        lootinventory = ['Boar Tusk', 'Wolf Pelt', 'Dire Wolf Pelt', 'Spider Venom', 'Elm Bark', 'Iron Bar',
                                'Black Bear Pelt', 'Elven Ring', 'Brown Bear Pelt', 'Troll Tooth', 'Bone', 'Pebble', 
                                'Steel Bar', 'Minotaur Horn', 'Badger Claw', 'Snake Venom', 'Serpent Fang', 'Drake Fang',
                                "Anguis' Fang"]
                        for key in lootinventory: # This for loop deletes any loot items at or below 0
                            if key in inventorydict and inventorydict[key] <= 0:
                                del inventorydict[key]

                        sellmenu = [inquirer.List( 'Sell Menu', message="What are you selling? ", choices=[inventorydict][0],),]
                        sellchoice = inquirer.prompt(sellmenu)

                        if sellchoice['Sell Menu'] in lootsell:
                            sellamount = inventorydict[sellchoice['Sell Menu']]
                            if sellchoice['Sell Menu'] == 'Wolf Pelt' or sellchoice['Sell Menu'] == 'Boar Tusk' or sellchoice['Sell Menu'] == 'Serpent Fang':
                                sellprice = (sellamount * 4)
                            elif sellchoice['Sell Menu'] == 'Spider Venom' or sellchoice['Sell Menu'] == 'Elm Bark':
                                sellprice = (sellamount * 5)
                            elif sellchoice['Sell Menu'] == 'Iron Bar' or sellchoice['Sell Menu'] == 'Dire Wolf Pelt' or sellchoice['Sell Menu'] == 'Troll Tooth' or sellchoice['Sell Menu'] == 'Badger Claw':
                                sellprice = (sellamount * 8)
                            elif sellchoice['Sell Menu'] == 'Black Bear Pelt' or sellchoice['Sell Menu'] == 'Steel Bar' or sellchoice['Sell Menu'] == 'Brown Bear Pelt' or sellchoice['Sell Menu'] == 'Ogre Tooth' or sellchoice['Sell Menu'] == 'Snake Venom':
                                sellprice = (sellamount * 14)
                            elif sellchoice['Sell Menu'] == 'Elven Ring' or sellchoice['Sell Menu'] == 'Minotaur Horn' or sellchoice['Sell Menu'] == 'Garnet Ring':
                                sellprice = (sellamount * 21)
                            elif sellchoice['Sell Menu'] == 'Drake Fang':
                                sellprice = (sellamount * 30)
                            elif sellchoice['Sell Menu'] == "Anguis' Fang":
                                sellprice = (sellamount * 100)
                            elif sellchoice['Sell Menu'] == 'Pebble' or sellchoice['Sell Menu'] == 'Bone':
                                sellprice = (sellamount * 1)

                            if sellchoice['Sell Menu'] == sellchoice['Sell Menu']:
                                confirmmenu = [inquirer.List( 'Confirm Menu', message=f"Are you sure you want to sell your {inventorydict[sellchoice['Sell Menu']]} {sellchoice['Sell Menu']} for {sellprice} Gold? ", choices=["Yes", "No"],),]
                                confirmchoice = inquirer.prompt(confirmmenu)

                                if confirmchoice['Confirm Menu'] == 'Yes':
                                    player.gold += sellprice # Gives player gold based on their sales
                                    inventorydict[sellchoice['Sell Menu']] -= sellamount # Subtracts all items sold from inventory count
                                    print(f"You sold your {sellchoice['Sell Menu']} items for {sellprice} Gold.\n")
                                else:
                                    print(f"You chose not to sell your {sellchoice['Sell Menu']}.\n")
                            
                        else:
                            print(f"You cannot sell your {sellchoice['Sell Menu']} to me!\n")

                    elif shopchoice['Shop Menu'] == 'Leave':
                        print("Thank you for your visit to Dalmek's Pawn!\n")
                        break

            elif shoplocchoice['Shop Choice Menu'] == 'Back':
                pass
        
        elif choice['Menu'] == 'Rest':
            if player.location == 'Under Heaven Inn':
                restcost = (3 * player.level)
                print(f"Player Gold: {player.gold}")
                if player.renown < -5: # Increased price for players who beat the crap out of people
                    restcost = (2 * player.level) + abs(player.renown * 2)
                    restmenu = [inquirer.List( 'Rest Menu', message=f"*You* want a room? Fine. {restcost} gold.", choices=["Yes", "No"],),]
                    restchoice = inquirer.prompt(restmenu)
                elif player.renown > 15:
                    restcost = (2 * player.level) # Discounted for player having high renown
                    restmenu = [inquirer.List( 'Rest Menu', message=f"Local heroes get discounts! It'll be {restcost} gold.", choices=["Yes", "No"],),]
                    restchoice = inquirer.prompt(restmenu)
                else:
                    restmenu = [inquirer.List( 'Rest Menu', message=f"A room? Yeah, sure, it'll be {restcost} gold.", choices=["Yes", "No"],),]
                    restchoice = inquirer.prompt(restmenu)
                

                if restchoice['Rest Menu'] == 'Yes':

                    if player.gold >= restcost:
                        input("\nYou rest for the night. HP, AP, and MP restored. Press [Enter] to continue.\n")
                        player.gold -= restcost
                        player.health = player.max_health
                        player.magic = player.max_magic
                        player.ap = player.max_ap

                        if player.mainquest == 3:
                            pass

                    else:
                        print("You do not have enough gold to rest.")

                elif restchoice['Rest Menu'] == 'No':
                    print("\nYou choose not to rest.\n")

            elif player.location == 'Eastside Inn':
                restcost = (3 * player.level)
                print(f"Player Gold: {player.gold}")
                restmenu = [inquirer.List( 'Rest Menu', message=f"A room? Yeah, sure, it'll be {restcost} gold.", choices=["Yes", "No"],),]
                restchoice = inquirer.prompt(restmenu)
                
                if restchoice['Rest Menu'] == 'Yes':

                    if player.gold >= restcost:
                        input("\nYou rest for the night. HP, AP, and MP restored. Press [Enter] to continue.\n")
                        player.gold -= restcost
                        player.health = player.max_health
                        player.magic = player.max_magic
                        player.ap = player.max_ap

                    else:
                        print("You do not have enough gold to rest.")

                elif restchoice['Rest Menu'] == 'No':
                    print("\nYou choose not to rest.\n")
            
            elif player.location == 'Home':
                player.health = player.max_health
                player.magic = player.max_magic
                player.ap = player.max_ap
                print("You rest for the night. HP, AP, and MP restored.\n")

            elif player.location == 'Stonebridge Inn':
                restcost = (2 * player.level)
                restmenu = [inquirer.List( 'Rest Menu', message=f"A room? Yeah, sure, it'll be {restcost} gold.", choices=["Yes", "No"],),]
                restchoice = inquirer.prompt(restmenu)

                if restchoice['Rest Menu'] == 'Yes':

                    if player.gold >= restcost:
                        input("\nYou rest for the night. HP, AP, and MP restored. Press [Enter] to continue.\n")
                        player.gold -= restcost
                        player.health = player.max_health
                        player.magic = player.max_magic
                        player.ap = player.max_ap

                    else:
                        print("You do not have enough gold to rest.")

                elif restchoice['Rest Menu'] == 'No':
                    print("\nYou choose not to rest.\n")

            else:
                if questNamedict['Player Home'] == 'N': # Checks to see if the player owns a home, displays according message
                    print("You are not at a Tavern! Travel there to rest fully.\n")
                    print(f"\nHealth : {player.health} / Max Health : {player.max_health}\n[Cure : {player.magcost - 1} MP] | MP : {player.magic}")
                    healmenu = [inquirer.List( 'Heal Menu', message=f"Do you want to cure yourself?", choices=["Yes", "No"],),]
                    healchoice = inquirer.prompt(healmenu)

                    if healchoice['Heal Menu'] == 'Yes':
                        if player.magic < (player.magcost - 1):
                            print(f"You do not have enough Magic to do this!")
                        else:
                            player.magic -= (player.magcost - 1)
                            magheal = random.randint(player.magatk - 5, player.magatk) + player.extramagic
                            player.health += magheal

                            if player.health >= player.max_health:
                                player.health = player.max_health
                                print(f"You healed to your max health, {player.max_health}.\n")
                            else:
                                print(f"You healed yourself for {magheal}! HP : {player.health}\n")

                    elif choice == 'No':
                        continue

                else:
                    print("You are not at your home or a Tavern! Travel to either to rest fully.\n")
                    print(f"\nHealth : {player.health} / Max Health : {player.max_health}\n[Cure : {player.magcost - 1} MP] | MP : {player.magic}")
                    healmenu = [inquirer.List( 'Heal Menu', message=f"Do you want to cure yourself?", choices=["Yes", "No"],),]
                    healchoice = inquirer.prompt(healmenu)

                    if healchoice['Heal Menu'] == 'Yes':
                        if player.magic < (player.magcost - 1):
                            print(f"You do not have enough Magic to do this!")
                        else:
                            player.magic -= (player.magcost - 1)
                            magheal = random.randint(player.magatk - 5, player.magatk) + player.extramagic
                            player.health += magheal

                            if player.health >= player.max_health:
                                player.health = player.max_health
                                print(f"You healed to your max health, {player.max_health}.\n")
                            else:
                                print(f"You healed yourself for {magheal}! HP : {player.health}\n")

                    elif choice == 'No':
                        continue

        elif choice['Menu'] == 'Status':
            print(f"\n{player.name} Status:\n")
            print(f"Location : {player.location}")

            if player.weapon in weapons: # Displays attack with extra damage from sword
                print(f"""Level : {player.level} 
Health : {player.health} / {player.max_health}
Magic : {player.magic} / {player.max_magic}
Action Points : {player.ap} / {player.max_ap}
Attack : {player.atk + player.extradamage}
Magic Attack : {player.magatk}
Morality : {player.renown}
Experience : {player.experience}""") # Outside for loop, to print nicely
            else: # Displays mag atk with extra damage from staff
                print(f"""Level : {player.level} 
Health : {player.health} / {player.max_health}
Magic : {player.magic} / {player.max_magic}
Action Points : {player.ap} / {player.max_ap}
Attack : {player.atk}
Magic Attack : {player.magatk + player.extramagic}
Morality : {player.renown}
Experience : {player.experience}""") # Outside for loop, to print nicely
            
            if player.level < 9: # Checks to make sure player isn't max level
                if player.level == 1:
                    toGo = 300 - player.experience
                elif player.level == 2:
                    toGo = 900 - player.experience
                elif player.level == 3:
                    toGo = 2700 - player.experience
                elif player.level == 4:
                    toGo = 6500 - player.experience
                elif player.level == 5:
                    toGo = 14000 - player.experience
                elif player.level == 6:
                    toGo = 23000 - player.experience
                elif player.level == 7:
                    toGo = 34000 - player.experience
                elif player.level == 8:
                    toGo = 48000 - player.experience
                elif player.level == 9:
                    toGo = 64000 - player.experience
                # elif player.level == 10:
                #     toGo = x - player.experience
                print(f"\nYou have {toGo} Expereince to gain until your next level.\n")
            else:
                print("You are max level!\n")
            
            # First Quest Status Updates
            if player.mainquest == 0:
                print("You were given a hastily scrawled note by a hooded figure in the Under Heaven Inn. It says to meet them in Stonebridge.\n")
            elif player.mainquest == 1:
                print("Your objective from Calielle is to investigate a cave detailed in a piece of parchment she gave you.\nThe cave is located in the Forest. After your investigation is complete, head back to the Under Heaven Inn and tell her what you found.\n")
            elif player.mainquest == 2:
                print("You investigated the cave Calielle told you about. You were attacked by a Sun Priest and an acolyte.\nYou have their prayer beads, you should bring them to Calielle at the Under Heaven Inn in Archades.\n")
            elif player.mainquest == 3:
                print("You told Calielle about what you found in the cave. She told you to lay low and wait for her to contact you again.\n")
            if questNumberdict['Quests'] > 0: # Tells the player their current quest objective, if they have one
                if questNumberdict['Quest Amount'] > 1:
                    input(f"\nYour notice quest is to obtain {questNumberdict['Quest Amount']} {questNamedict['Quest Item']}s. Return to the Under Heaven with the {questNamedict['Quest Item']}s to receive {questNumberdict['Quest Pay']} Gold.\nPress [Enter] to continue.\n")
                else:
                    input(f"\nYour notice quest is to obtain {questNumberdict['Quest Amount']} {questNamedict['Quest Item']}. Return to the Under Heaven with the {questNamedict['Quest Item']} to receive {questNumberdict['Quest Pay']} Gold.\nPress [Enter] to continue.\n")
                abandonmenu = [inquirer.List( 'Abandon Menu', message="Would you like to abandon your notice quest? ", choices=["No", "Yes"],),]
                abandonchoice = inquirer.prompt(abandonmenu)

                if abandonchoice['Abandon Menu'] == 'Yes':
                    questNumberdict['Quests'] -= 1 # removes the quest from the players stats
                    del questNamedict['Quest Item'], questNumberdict['Quest Amount'], questNumberdict['Quest Pay']
                    input("You abandoned your notice quest. Press [Enter] to continue.\n")
                else:
                    pass
        
        elif choice['Menu'] == 'Equipment':
            print("Current Equipped Items:\n")
            print(f"Armor : {player.armor} | Defense : {player.defense}")
            print(f"Weapon : {player.weapon}")
            print()

            equipmenu = [inquirer.List( 'Equipment Menu', message="Select an option : ", choices=["Equip Weapon", "Equip Armor", "Back"],),]
            equipchoice = inquirer.prompt(equipmenu)

            if equipchoice['Equipment Menu'] == 'Equip Weapon':
                weapon_choice = []
                for key in inventorydict:
                    if key in magic_weapons or key in weapons:
                        weapon_choice.append(key)
                if len(weapon_choice) == 0:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select a weapon to equip ", choices=["Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)
                
                elif len(weapon_choice) == 1:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select a weapon to equip ", choices=[weapon_choice[0], "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)

                elif len(weapon_choice) == 2:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select a weapon to equip ", choices=[weapon_choice[0], weapon_choice[1], "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)

                elif len(weapon_choice) == 3:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select a weapon to equip ", choices=[weapon_choice[0], weapon_choice[1], weapon_choice[2], "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)
                
                elif len(weapon_choice) == 4:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select a weapon to equip ", choices=[weapon_choice[0], weapon_choice[1], weapon_choice[2], weapon_choice[3], "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)
                
                elif len(weapon_choice) == 5:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select a weapon to equip ", choices=[weapon_choice[0], weapon_choice[1], weapon_choice[2], weapon_choice[3],
                                                                                                                    weapon_choice[4], "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)

                elif len(weapon_choice) == 6:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select a weapon to equip ", choices=[weapon_choice[0], weapon_choice[1], weapon_choice[2], weapon_choice[3],
                                                                                                                    weapon_choice[4], weapon_choice[5], "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)

                elif len(weapon_choice) == 7:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select a weapon to equip ", choices=[weapon_choice[0], weapon_choice[1], weapon_choice[2], weapon_choice[3],
                                                                                                                    weapon_choice[4], weapon_choice[5], weapon_choice[6], "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)

                elif len(weapon_choice) == 8:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select a weapon to equip ", choices=[weapon_choice[0], weapon_choice[1], weapon_choice[2], weapon_choice[3],
                                                                                                                    weapon_choice[4], weapon_choice[5], weapon_choice[6], weapon_choice[7], "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)

                elif len(weapon_choice) == 9:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select a weapon to equip ", choices=[weapon_choice[0], weapon_choice[1], weapon_choice[2], weapon_choice[3],
                                                                                                                    weapon_choice[4], weapon_choice[5], weapon_choice[6], weapon_choice[7], 
                                                                                                                    weapon_choice[8], "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)

                elif len(weapon_choice) == 10:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select a weapon to equip ", choices=[weapon_choice[0], weapon_choice[1], weapon_choice[2], weapon_choice[3],
                                                                                                                    weapon_choice[4], weapon_choice[5], weapon_choice[6], weapon_choice[7], 
                                                                                                                    weapon_choice[8], weapon_choice[9], "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)

                elif len(weapon_choice) == 11:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select a weapon to equip ", choices=[weapon_choice[0], weapon_choice[1], weapon_choice[2], weapon_choice[3],
                                                                                                                    weapon_choice[4], weapon_choice[5], weapon_choice[6], weapon_choice[7], 
                                                                                                                    weapon_choice[8], weapon_choice[9], weapon_choice[10], "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)

                elif len(weapon_choice) == 12:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select a weapon to equip ", choices=[weapon_choice[0], weapon_choice[1], weapon_choice[2], weapon_choice[3],
                                                                                                                    weapon_choice[4], weapon_choice[5], weapon_choice[6], weapon_choice[7], 
                                                                                                                    weapon_choice[8], weapon_choice[9], weapon_choice[10], weapon_choice[11], 
                                                                                                                    "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)

                if equipchoice['Equipment Menu'] == 'Back':
                    pass

                elif equipchoice['Equipment Menu'] == weapon_choice[0]:
                    del inventorydict[weapon_choice[0]]
                    inventorydict[player.weapon] = 1
                    player.weapon = weapon_choice[0]
                    print(f"You equipped the {weapon_choice[0]}.\n")
                    del weapon_choice
                
                elif equipchoice['Equipment Menu'] == weapon_choice[1]:
                    del inventorydict[weapon_choice[1]]
                    inventorydict[player.weapon] = 1
                    player.weapon = weapon_choice[1]
                    print(f"You equipped the {weapon_choice[1]}.\n")
                    del weapon_choice
                
                elif equipchoice['Equipment Menu'] == weapon_choice[2]:
                    del inventorydict[weapon_choice[2]]
                    inventorydict[player.weapon] = 1
                    player.weapon = weapon_choice[2]
                    print(f"You equipped the {weapon_choice[2]}.\n")
                    del weapon_choice

                elif equipchoice['Equipment Menu'] == weapon_choice[3]:
                    del inventorydict[weapon_choice[3]]
                    inventorydict[player.weapon] = 1
                    player.weapon = weapon_choice[3]
                    print(f"You equipped the {weapon_choice[3]}.\n")
                    del weapon_choice

                elif equipchoice['Equipment Menu'] == weapon_choice[4]:
                    del inventorydict[weapon_choice[4]]
                    inventorydict[player.weapon] = 1
                    player.weapon = weapon_choice[4]
                    print(f"You equipped the {weapon_choice[4]}.\n")
                    del weapon_choice
                
                elif equipchoice['Equipment Menu'] == weapon_choice[5]:
                    del inventorydict[weapon_choice[5]]
                    inventorydict[player.weapon] = 1
                    player.weapon = weapon_choice[5]
                    print(f"You equipped the {weapon_choice[5]}.\n")
                    del weapon_choice
                
                elif equipchoice['Equipment Menu'] == weapon_choice[6]:
                    del inventorydict[weapon_choice[6]]
                    inventorydict[player.weapon] = 1
                    player.weapon = weapon_choice[6]
                    print(f"You equipped the {weapon_choice[6]}.\n")
                    del weapon_choice

                elif equipchoice['Equipment Menu'] == weapon_choice[7]: # Gotta be a better way to do this... but idk w/ inquirer
                    del inventorydict[weapon_choice[7]] # Removes new equipped item from inventory
                    inventorydict[player.weapon] = 1 # Adds unequipped item to inventory
                    player.weapon = weapon_choice[7] # Sets selection as new equipped weapon
                    print(f"You equipped the {weapon_choice[7]}.\n")
                    del weapon_choice # Deletes list

                elif equipchoice['Equipment Menu'] == weapon_choice[8]: # Gotta be a better way to do this... but idk w/ inquirer
                    del inventorydict[weapon_choice[8]] # Removes new equipped item from inventory
                    inventorydict[player.weapon] = 1 # Adds unequipped item to inventory
                    player.weapon = weapon_choice[8] # Sets selection as new equipped weapon
                    print(f"You equipped the {weapon_choice[8]}.\n")
                    del weapon_choice # Deletes list

                elif equipchoice['Equipment Menu'] == weapon_choice[9]: # Gotta be a better way to do this... but idk w/ inquirer
                    del inventorydict[weapon_choice[9]] # Removes new equipped item from inventory
                    inventorydict[player.weapon] = 1 # Adds unequipped item to inventory
                    player.weapon = weapon_choice[9] # Sets selection as new equipped weapon
                    print(f"You equipped the {weapon_choice[9]}.\n")
                    del weapon_choice # Deletes list

                elif equipchoice['Equipment Menu'] == weapon_choice[10]: # Gotta be a better way to do this... but idk w/ inquirer
                    del inventorydict[weapon_choice[10]] # Removes new equipped item from inventory
                    inventorydict[player.weapon] = 1 # Adds unequipped item to inventory
                    player.weapon = weapon_choice[10] # Sets selection as new equipped weapon
                    print(f"You equipped the {weapon_choice[10]}.\n")
                    del weapon_choice # Deletes list

                elif equipchoice['Equipment Menu'] == weapon_choice[11]: # Gotta be a better way to do this... but idk w/ inquirer
                    del inventorydict[weapon_choice[11]] # Removes new equipped item from inventory
                    inventorydict[player.weapon] = 1 # Adds unequipped item to inventory
                    player.weapon = weapon_choice[11] # Sets selection as new equipped weapon
                    print(f"You equipped the {weapon_choice[11]}.\n")
                    del weapon_choice # Deletes list

                elif equipchoice['Equipment Menu'] == weapon_choice[12]: # Gotta be a better way to do this... but idk w/ inquirer
                    del inventorydict[weapon_choice[12]] # Removes new equipped item from inventory
                    inventorydict[player.weapon] = 1 # Adds unequipped item to inventory
                    player.weapon = weapon_choice[12] # Sets selection as new equipped weapon
                    print(f"You equipped the {weapon_choice[12]}.\n")
                    del weapon_choice # Deletes list

                elif equipchoice['Equipment Menu'] == weapon_choice[13]: # Gotta be a better way to do this... but idk w/ inquirer
                    del inventorydict[weapon_choice[13]] # Removes new equipped item from inventory
                    inventorydict[player.weapon] = 1 # Adds unequipped item to inventory
                    player.weapon = weapon_choice[13] # Sets selection as new equipped weapon
                    print(f"You equipped the {weapon_choice[13]}.\n")
                    del weapon_choice # Deletes list
            
            elif equipchoice['Equipment Menu'] == 'Equip Armor':
                armor_choice = []
                for key in inventorydict:
                    if key in armors or key in magic_armors:
                        armor_choice.append(key)
                if len(armor_choice) == 0:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select an armor to equip ", choices=["Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)

                if len(armor_choice) == 1:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select an armor to equip ", choices=[armor_choice[0], "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)

                elif len(armor_choice) == 2:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select an armor to equip ", choices=[armor_choice[0], armor_choice[1], "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)
                    
                elif len(armor_choice) == 3:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select an armor to equip ", choices=[armor_choice[0], armor_choice[1], armor_choice[2], "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)

                elif len(armor_choice) == 4:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select an armor to equip ", choices=[armor_choice[0], armor_choice[1], armor_choice[2], armor_choice[3], "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)

                elif len(armor_choice) == 5:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select an armor to equip ", choices=[armor_choice[0], armor_choice[1], armor_choice[2], armor_choice[3], armor_choice[4],
                                                                                                                    "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)

                elif len(armor_choice) == 6:
                    equipmenu = [inquirer.List( 'Equipment Menu', message="Select an armor to equip ", choices=[armor_choice[0], armor_choice[1], armor_choice[2], armor_choice[3], armor_choice[4],
                                                                                                                    armor_choice[5], "Back"],),]
                    equipchoice = inquirer.prompt(equipmenu)

                if equipchoice['Equipment Menu'] == 'Back':
                    pass

                elif equipchoice['Equipment Menu'] == armor_choice[0]:
                    del inventorydict[armor_choice[0]] # Removes new equipped item from inventory
                    inventorydict[player.armor] = 1 # Adds unequipped item to inventory
                    player.armor = armor_choice[0] # Sets selection as new equipped weapon
                    print(f"You equipped the {armor_choice[0]}.\n")
                    del armor_choice # Deletes list
                    
                elif equipchoice['Equipment Menu'] == armor_choice[1]: # Gotta be a better way to do this... but idk w/ inquirer
                    del inventorydict[armor_choice[1]] # Removes new equipped item from inventory
                    inventorydict[player.armor] = 1 # Adds unequipped item to inventory
                    player.armor = armor_choice[1] # Sets selection as new equipped weapon
                    print(f"You equipped the {armor_choice[1]}.\n")
                    del armor_choice # Deletes list
                    
                elif equipchoice['Equipment Menu'] == armor_choice[2]: # Gotta be a better way to do this... but idk w/ inquirer
                    del inventorydict[armor_choice[2]] # Removes new equipped item from inventory
                    inventorydict[player.armor] = 1 # Adds unequipped item to inventory
                    player.armor = armor_choice[2] # Sets selection as new equipped weapon
                    print(f"You equipped the {armor_choice[2]}.\n")
                    del armor_choice # Deletes list

                elif equipchoice['Equipment Menu'] == armor_choice[3]: # Gotta be a better way to do this... but idk w/ inquirer
                    del inventorydict[armor_choice[3]] # Removes new equipped item from inventory
                    inventorydict[player.armor] = 1 # Adds unequipped item to inventory
                    player.armor = armor_choice[3] # Sets selection as new equipped weapon
                    print(f"You equipped the {armor_choice[3]}.\n")
                    del armor_choice # Deletes list

                elif equipchoice['Equipment Menu'] == armor_choice[4]: # Gotta be a better way to do this... but idk w/ inquirer
                    del inventorydict[armor_choice[4]] # Removes new equipped item from inventory
                    inventorydict[player.armor] = 1 # Adds unequipped item to inventory
                    player.armor = armor_choice[4] # Sets selection as new equipped weapon
                    print(f"You equipped the {armor_choice[4]}.\n")
                    del armor_choice # Deletes list

                elif equipchoice['Equipment Menu'] == armor_choice[5]: # Gotta be a better way to do this... but idk w/ inquirer
                    del inventorydict[armor_choice[5]] # Removes new equipped item from inventory
                    inventorydict[player.armor] = 1 # Adds unequipped item to inventory
                    player.armor = armor_choice[5] # Sets selection as new equipped weapon
                    print(f"You equipped the {armor_choice[5]}.\n")
                    del armor_choice # Deletes list

        elif choice['Menu'] == 'Inventory': 
            lootinventory = ['Boar Tusk', 'Wolf Pelt', 'Dire Wolf Pelt', 'Spider Venom', 'Elm Bark', 'Iron Bar',
                                'Black Bear Pelt', 'Elven Ring', 'Brown Bear Pelt', 'Troll Tooth', 'Bone', 'Pebble', 
                                'Steel Bar', 'Minotaur Horn', 'Badger Claw', 'Snake Venom', 'Serpent Fang', 'Drake Fang',
                                "Anguis' Fang"]
            for key in lootinventory: # This for loop deletes any loot items at or below 0
                if key in inventorydict and inventorydict[key] <= 0:
                    del inventorydict[key]
            print(f"Gold : {player.gold}")
            for key in inventorydict:
                print(key, ':', inventorydict[key])
            print()
                        
        elif choice['Menu'] == 'Save/Load': # Save/Load Menu
            saveloadmenu = [inquirer.List( 'Save/Load Menu', message="Select an option ", choices=["Save", "Load"],),]
            saveloadchoice = inquirer.prompt(saveloadmenu)

            if saveloadchoice['Save/Load Menu'] == 'Save':
                savemenu = [inquirer.List( 'Save Menu', message="Save Game?", choices=["Yes", "No"],),]
                savechoice = inquirer.prompt(savemenu)   

                if savechoice['Save Menu'] == 'Yes':
                    with open("save1stats.csv", "w") as s:
                        writer = csv.writer(s)
                        writer.writerow(player)
                    with open('save1inventory.csv', 'w', newline='\n') as s3: # Location/name save
                        csv_writer = csv.writer(s3)
                        for option in inventorydict:
                            csv_writer.writerow([option, inventorydict[option]])
                    with open('save1questname.csv', 'w', newline='\n') as s4: # Quest Item Name CSV
                        csv_writer = csv.writer(s4)
                        for option in questNamedict:
                            csv_writer.writerow([option, questNamedict[option]])
                    with open('save1questnumber.csv', 'w', newline='\n') as s5: # Quest Numbers CSV
                        csv_writer = csv.writer(s5)
                        for option in questNumberdict:
                            csv_writer.writerow([option, questNumberdict[option]])
                    with open('save1arena.csv', 'w', newline='\n') as s6: # Quest Numbers CSV
                        csv_writer = csv.writer(s6)
                        for option in arenadict:
                            csv_writer.writerow([option, arenadict[option]])
                    print("Game saved!\n")
                elif savechoice['Save Menu'] == 'No':
                    print("Game not saved.\n")

            elif saveloadchoice['Save/Load Menu'] == 'Load':
                loadmenu = [inquirer.List( 'Load Menu', message="Load Game?", choices=["Yes", "No"],),]
                loadchoice = inquirer.prompt(loadmenu)

                if loadchoice['Load Menu'] == 'Yes': # Load a saved game
                    locdict = {}
                    inventorydict = {}
                    questNamedict = {}
                    questNumberdict = {}
                    arenadict = {}
                    with open("save1stats.csv") as l:
                        reader = csv.reader(l)
                        for row in reader:
                            if len(row) == 0:
                                pass
                            else:
                                player = Player(*row)
                    with open('save1inventory.csv', 'r') as l3:
                        reader = csv.reader(l3)
                        for row in reader:
                            inventorydict[row[0]] = int(row[1]) # Assigning keys to their values in the csv file
                    with open('save1questname.csv', 'r') as l4:
                        reader = csv.reader(l4)
                        for row in reader:
                            questNamedict[row[0]] = row[1] # Assigning keys to their values in the csv file
                    with open('save1questnumber.csv', 'r') as l5:
                        reader = csv.reader(l5)
                        for row in reader:
                            questNumberdict[row[0]] = int(row[1]) # Assigning keys to their values in the csv file
                    with open('save1arena.csv', 'r') as l6:
                        reader = csv.reader(l6)
                        for row in reader:
                            arenadict[row[0]] = int(row[1]) # Assigning keys to their values in the csv file
                elif loadchoice['Load Menu'] == 'No':
                    print("Game not loaded.")
        
        elif choice['Menu'] == 'Serve':
            player.experience += (player.renown * (5 * player.level) ) # Reduces player EXP by morality
            if player.experience < 0: # Checks to make sure player does not have negative experience
                player.experience = 0 # If they do, makes the EXP 0
            input(f"\nYou labor your days and sleep your nights of the sentence you have chosen to serve. {(player.renown * (-5))} EXP lost. Press [Enter] to continue.")
            player.renown = 0 # Resets morality by serving your jail time
            player.location = 'Stone Quarter Market' # Jail lets out in the Stone Quarter Market

        elif choice['Menu'] == 'Escape':
            jailescape = random.randint(1, 100)

            if jailescape >= 76: # 25% chance to escape jail, should modify to increase/decrease difficulty by variables
                player.renown -= 3
                input("You successfully escape from the Jail! You fled to the Forest. Press [Enter] to continue.\n")
                player.location = 'Forest' # The player enters the forest if they escape jail, avoids guard accost checks
            else: # Player forced to serve sentence if they fail check
                input("You were unable to escape the Jail Cell. You will now serve your time. Press [Enter] to continue.\n")
                player.experience += (player.renown * (5 * player.level) )
                if player.experience <= 0:
                    player.experience = 0
                input(f"\nYou labor your days and sleep your nights of the sentence you have chosen to serve. {(player.renown * (-5))} EXP lost.\nPress [Enter] to continue.\n")
                player.renown = 0
                player.location = 'Stone Quarter Market'

        elif choice['Menu'] == 'Quit': # Exit command
            quitmenu = [inquirer.List( 'Quit Menu', message="Quit Game?", choices=["Yes", "No"],),]
            quitchoice = inquirer.prompt(quitmenu)
            if quitchoice['Quit Menu'] == 'Yes': # This is a secondary check to ensure user wants to quit game
                print("Adventure complete!")
                exit()
            elif quitchoice['Quit Menu'] == 'No':
                print("Adventure continues!\n")

        elif choice['Menu'] == 'Bribe':
            player.gold -= moralepos
            player.renown = -5
            input(f'{enemy.name}: "Smart choice. Carry on about your business citizen. And remember, the Guard is always watching.\n"')             

        elif choice['Menu'] == 'Jail':
            player.location = 'Jail'
            input(f'{enemy.name}: "I was hoping you would have a little more spunk. Oh well- Off to the dungeon with you then!\n"')

        elif choice['Menu'] == 'Approach Hooded Figure': # Quest 1 intro
            print("""You approach the mysterious hooded figure who led you here.
                  
Hooded Figure: "Did you come alone? Looks like you did. Okay, good." The hooded figure
removed the cloak's hood to reveal an Elf woman. Her slender frame and pointy features give her race away.""")
            while True:
                if player.mainquest == 1:
                    break
                else:
                    questmenu = [inquirer.List( 'Quest Menu', message="Choose a dialogue option ", choices=['"Why am I here?"', '"You\'re an Elf?"', '"Why Stonebridge?"', "Back"],),]
                    questchoice = inquirer.prompt(questmenu)
                    if questchoice['Quest Menu'] == '"Why am I here?"': # This is a secondary check to ensure user wants to quit game
                        print(f"""Elf Woman: "I thought you looked useful." The Elf Woman sipped on some wine she purchased from the innkeeper.
                            
{player.name} : "Useful? What is it you need from me?" 

Elf Woman: "First, names. You first."

{player.name} : "I'm {player.name}. What's your name?" 

Elf Woman: "My name is Calielle. Nice to meet you, {player.name}." 

{player.name} : "Well, Calielle, this has been a strange chase so far." 

Calielle: "So it has." She sips on her wine more. Then, she looks you up and down and states, 
"I've been investigating recent dark rumors surrounding the Archadian King, and you look...
not useless. I figured I would attempt to enlist your help." 
""")
                        while True:
                            if player.mainquest == 1:
                                break
                            else:
                                questmenu = [inquirer.List( 'Quest Menu', message="Choose a dialogue option ", choices=['"Dark rumors?"', '"Who are you investigating for?"', '"What does this have to do with me?"'],),]
                                questchoice1 = inquirer.prompt(questmenu)

                                if questchoice1['Quest Menu'] == '"What does this have to do with me?"':
                                    print("""Calielle: "Like I said, you just looked not useless. Hear me out, please."\n""")

                                elif questchoice1['Quest Menu'] == '"Who are you investigating for?"':
                                    print("""Calielle: "Natural assumption says Hylia. Unless you have zero information about the Elven people...
In which case, I apologize."\n""")

                                elif questchoice1['Quest Menu'] == '"Dark rumors?"':
                                    player.mainquest = 1
                                    input("""Calielle: "Yes, surrounding the Archadian King, Tritus." She looks aorund nervously. "My nation has it on good authority that
he may be plotting something against Greas as a whole. That he's gone mad with power." She leans in close to you.
"All I need you to do is follow up on a lead I have about a gathering of his secret followers." Two Archadian soldiers
have now entered the Inn, seeking to replenish their spirits with... spirits.

Calielle: "I have everything detailed in this parchment. Go to the Forest, search for the cave, report back to me at
the place we met. I have to go now, good luck!" Calielle gets up, hooding herself once again, and departs the Stonebridge Inn.
                                        
You now hold a parchment detailing what she said to you. A cave in the forest is your destination.
                                          
Press [Enter] to continue.""")
                                    break

                    elif questchoice['Quest Menu'] == '"You\'re an Elf?"':
                        print("""Elf Woman: "Yes? What of it?" The Elf Woman seems slightly annoyed by the question.\n""")
                    elif questchoice['Quest Menu'] == '"Why Stonebridge?"':
                        print("""Elf Woman: "It is a safe and peaceful location. I grew up near here. That's all you get to know for now."\n""")
                    else:
                        print("""Elf Woman: "Okay? Bye?" You depart the corner of the inn.\n""")
                        break

        elif choice['Menu'] == 'Enter the Cave':
            player.location = "Investigating the Cave"
            input("""You enter the cave, now hearing an echo of what sounds like chanting. Light is plentiful in here. You notice a large number of barrels
and crates. More than a cave should probably have. They're filled with supplies like food, water, clothing, and a strange powder.
Something is definitely going on here. You proceed further, toward the sound of the chanting. Curiosity is leading you.

You arrive in a dug-out chamber and see a robed man standing at the other side, peering into the chamber following
this one. As you inch closer to listen to the chanting, you knock over a lamp that was placed on the ground.

The robed man notices you and raises an alarm by screaming, "INTRUDER!"

Press [Enter] to continue.
""")
            enemy = cultist
            enemy_health = enemy.health
            item_used = 'N' # Item used tracker

            print(f"You encounter a {enemy.name}!")
            while enemy_health > 0: # Verifies enemy not dead
                enemyhit = 'N' # Enemy hit tracker

                if player.health <= 0: # Player Death Check
                    print("You have died!\n[GAME OVER]")
                    break
                    
                print(f"\n{enemy.name} HP : {enemy_health}\n") # Enemy Status print statement
                print(f"""{player.name} HP : {player.health} / {player.max_health} | {player.name} MP : {player.magic} / {player.max_magic}
{player.name} AP : {player.ap} / {player.max_ap}\n""") # Player Status Print
                fightmenu = [inquirer.List( 'Fight Menu', message = "Select an option", choices=["Attack", "Skills", "Magic", "Items"],),]
                fightchoice = inquirer.prompt(fightmenu)

                if fightchoice['Fight Menu'] == 'Attack': # Normal Weapon Attack
                        enemy_health -= player.hit(enemy)
                        enemyhit = 'Y'

                elif fightchoice['Fight Menu'] == 'Skills': # Melee Skills
                    print(f"Player AP : {player.ap} / {player.max_ap}\n")
                    if player.ap_focus < 2: # If player has sepc'd AP less than 2 times (level 3 is when they can unlock Guard)
                        apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", "Back"],),]
                        apchoice = inquirer.prompt(apmenu)
                    elif player.ap_focus >= 2 and player.ap_focus < 7: # If player has sepc'd AP less than 5 times, adds Guard
                        apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", f"Guard : {player.apcost + 1} AP", "Back"],),]
                        apchoice = inquirer.prompt(apmenu)
                    elif player.ap_focus >= 7: # If player has sepc'd AP 5 times, adds double hit
                        apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", f"Guard : {player.apcost + 1} AP", f"Double Slash : {player.apcost + 2}", "Back"],),]
                        apchoice = inquirer.prompt(apmenu)

                    if apchoice['AP Menu'] == f'Critical Slash : {player.apcost} AP':
                        if player.apcost > player.ap:
                            print("You do not have enough AP to do this!\n")
                        else:
                            player.ap -= player.apcost # Subtracts critcost from AP
                            enemy_health -= player.critical_slash(enemy)
                            enemyhit = 'Y'

                    elif apchoice['AP Menu'] == f"Steal : {player.apcost - 1} AP":
                        if (player.apcost - 1) > player.ap:
                            print("You do not have enough AP to do this!\n")
                        else:
                            player.ap -= (player.apcost - 1) # Subtracts stealcost from AP
                            roll = random.randint(1, 20)
                            if roll >= 13:
                                if enemy.loot not in inventorydict: # Checks to see if loot item is already in inventory
                                    inventorydict[enemy.loot] = 1 # Sets value and adds to inventory if not in
                                else:
                                    inventorydict[enemy.loot] += 1 # Adds one loot item to inventory if in
                                input(f"You stole 1 {enemy.loot} from the {enemy.name}! Press [Enter] to continue.\n")
                            else: 
                                input(f"You were unable to steal anything from the {enemy.name}. Press [Enter] to continue.\n")
                            enemyhit = 'Y'

                    elif apchoice['AP Menu'] == f"Guard : {player.apcost + 1} AP": # To function this, you would need to make the player class accept armor as an argument
                        if (player.apcost + 1) > player.ap:
                            print("You do not have enough AP to do this!\n")
                        else:
                            player.ap -= (player.apcost + 1) # Subtracts guardcost from AP
                            player.guard()
                            enemyhit = 'Y'

                    elif apchoice['AP Menu'] == f"Double Slash : {player.apcost + 2} AP":
                        if player.apcost > player.ap:
                            print("You do not have enough AP to do this!\n")
                        else:
                            player.ap -= (player.apcost + 1) # Subtracts doublehit from AP
                            enemy_health -= player.double_hit(enemy)
                            enemyhit = 'Y'

                    elif apchoice['AP Menu'] == 'Back':
                        pass

                elif fightchoice['Fight Menu'] == 'Magic': # Magic Attack
                        print(f"{player.name} HP : {player.health} / {player.max_health} | {player.name} MP : {player.magic} / {player.max_magic}\n")
                        if player.magic_focus <= 2:
                            magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", "Back"],),]
                            magchoice = inquirer.prompt(magicmenu)
                        elif player.magic_focus > 2 and player.magic_focus <= 5: # lvl 4
                            magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", f"Windblade : {player.magcost + 2} MP", "Back"],),]
                            magchoice = inquirer.prompt(magicmenu)
                        elif player.magic_focus >= 7: # lvl 8
                            magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", f"Windblade : {player.magcost + 2} MP", f"Thunderclap : {player.magcost + 1} MP", "Back"],),]
                            magchoice = inquirer.prompt(magicmenu)

                        if magchoice['Magic Menu'] == f"Cure : {player.magcost - 1} MP":
                            if player.magic_heal() == 'Y':
                                enemyhit = 'Y'

                        elif magchoice['Magic Menu'] == f"Firebolt : {player.magcost} MP":
                            if player.magic < player.magcost:
                                input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                            else:
                                enemy_health -= player.fire(enemy)
                                enemyhit = 'Y'

                        elif magchoice['Magic Menu'] == f"Windblade : {player.magcost + 2} MP":
                            if player.magic < (player.magcost + 2):
                                input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                            else:
                                enemy_health -= player.windblade(enemy)
                                enemyhit = 'Y'

                        elif magchoice['Magic Menu'] == f"Thunderclap : {player.magcost + 1} MP":
                            if player.magic < (player.magcost + 1):
                                input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                            else:
                                enemy_health -= player.thunderclap(enemy)
                                enemyhit = 'Y'

                        elif magchoice['Magic Menu'] == 'Back':
                            pass

                elif fightchoice['Fight Menu'] == 'Items':
                    itemmenu = [inquirer.List( 'Item Menu', message="Select an option", choices=[f"Potion : {inventorydict['Potion']}", f"Ether : {inventorydict['Ether']}", "Back"],),]
                    itemchoice = inquirer.prompt(itemmenu)

                    if itemchoice['Item Menu'] == f"Potion : {inventorydict['Potion']}":
                        if inventorydict['Potion'] >= 1: # Checks to ensure player actually has a potion to use
                            inventorydict['Potion'] -= 1 # Subtracts a potion from player inventory
                            healamount = random.randint(3, 10) # Healing amount
                            player.health += healamount # Adds healing amt to health
                            if player.health >= player.max_health: # Checks if player exceeded their max health, then reverts to max if so
                                print(f"You healed to max health.\n")
                                player.health = player.max_health
                            else: # Tells player their healing amount if not max
                                print(f"You healed for {healamount} health.\n")
                            
                            if item_used == 'Y': # Enemy Hit if an item has been used this combat
                                enemyhit = 'Y'

                            else: # Changes item_used to 'Y', items are free actions if not used in combat yet
                                item_used = 'Y'
                        else:
                            print("You do not have any potions to use.\n")

                    elif itemchoice['Item Menu'] == f"Ether : {inventorydict['Ether']}":
                        if inventorydict['Ether'] >= 1: # Checks player inventory for an ether
                            inventorydict['Ether'] -= 1 # Subtracts an ether
                            etheramount = random.randint(2, 8) # MP restore amt
                            player.magic += etheramount # Adds MP to Magic pool
                            if player.magic >= player.max_magic: # Checks for max, restores to max if exceeded
                                input(f"You restored to max magic.\n")
                                player.magic = player.max_magic
                            else: # Tells restoration amt if not max
                                input(f"You restored {etheramount} magic.\n")

                            if item_used == 'Y': # Enemy Hit if an item has been used this combat
                                enemyhit = 'Y'

                            else: # Changes item_used to 'Y', items are free actions if not used in combat yet
                                item_used = 'Y'
                        else: # Else for if the player attempts to use an item they don't have
                            print("You do not have any ether.\n")

                    elif itemchoice['Item Menu'] == "Back": # Goes back to fight options
                        continue

                if enemy_health <= 0: # Win scenario checker, enemy death
                    player.experience += enemy.experience
                    player.gold += (enemy.gold)
                    print(f"The {enemy.name} was defeated! {enemy.experience} EXP gained.\n1 {enemy.loot} gained.\n{enemy.gold} Gold gained!\n")
                    break

                # Enemy Hit
                if enemyhit == 'Y': # If player selects 'Back' they won't be hit
                    if enemy.condition == 'Stunned':
                        input(f"As the lightning strikes the {enemy.name}, their body convulses and they fall to the ground, stunned.\nPress [Enter] to continue.\n")
                    else:
                        enemy.hit(player)
                    
        elif choice['Menu'] == 'Proceed':
            player.health = player.max_health
            player.ap = player.max_ap
            player.magic = player.max_magic
            player.mainquest = 2
            player.location = "Forest"
            input("""You walk down the slender passageway toward the man grinning at you. There's a wicked presense about him.
    
"So good of you to come to our convocation, dear child of the Light." He lifts his arms wide above his head.

The room is empty, save for the man and yourself. What does he mean by our? Why did teh chanting sound like it was
coming from several voices. Something doesn'd add up. You continue inching toward the robed man.

"The Light provides, but so does the Dark." He pauses a moment, then lowers his hands to his side once more.
"You know about the Light, but what do you know of the Darkness, sun child?" His grin turned sour. "What?"
It doesn't seem like he's talking to you. The man is whispering to himself now. You catch the final words he speaks in his
mutterings, "... so it shall be, my king." He looks to you once again, with a hatred in his eyes.
"You are disgusting. The king declares it so. Which means I have to clean you! No meddling! Tee-hee!"
                  
The strange priest summons dark-infused light energy around himselfas his maniacal laughter continues.

Press [Enter] to fight.
""")
            
            enemy = cal_cave_boss
            enemy_health = enemy.health
            item_used = 'N' # Item used tracker

            while enemy_health > 0: # Verifies enemy not dead
                enemyhit = 'N' # Enemy hit tracker

                if player.health <= 0: # Player Death Check
                    print("You have died!\n[GAME OVER]")
                    break
                    
                print(f"\n{enemy.name} HP : {enemy_health}\n") # Enemy Status print statement
                print(f"""{player.name} HP : {player.health} / {player.max_health} | {player.name} MP : {player.magic} / {player.max_magic}
{player.name} AP : {player.ap} / {player.max_ap}\n""") # Player Status Print
                fightmenu = [inquirer.List( 'Fight Menu', message = "Select an option", choices=["Attack", "Skills", "Magic", "Items"],),]
                fightchoice = inquirer.prompt(fightmenu)

                if fightchoice['Fight Menu'] == 'Attack': # Normal Weapon Attack
                        enemy_health -= player.hit(enemy)
                        enemyhit = 'Y'

                elif fightchoice['Fight Menu'] == 'Skills': # Melee Skills
                    print(f"Player AP : {player.ap} / {player.max_ap}\n")
                    if player.ap_focus < 2: # If player has sepc'd AP less than 2 times (level 3 is when they can unlock Guard)
                        apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", "Back"],),]
                        apchoice = inquirer.prompt(apmenu)
                    elif player.ap_focus >= 2 and player.ap_focus < 7: # If player has sepc'd AP less than 5 times, adds Guard
                        apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", f"Guard : {player.apcost + 1} AP", "Back"],),]
                        apchoice = inquirer.prompt(apmenu)
                    elif player.ap_focus >= 7: # If player has sepc'd AP 5 times, adds double hit
                        apmenu = [inquirer.List( 'AP Menu', message = "Select an option", choices=[f'Critical Slash : {player.apcost} AP', f"Steal : {player.apcost - 1} AP", f"Guard : {player.apcost + 1} AP", f"Double Slash : {player.apcost + 2}", "Back"],),]
                        apchoice = inquirer.prompt(apmenu)

                    if apchoice['AP Menu'] == f'Critical Slash : {player.apcost} AP':
                        if player.apcost > player.ap:
                            print("You do not have enough AP to do this!\n")
                        else:
                            player.ap -= player.apcost # Subtracts critcost from AP
                            enemy_health -= player.critical_slash(enemy)
                            enemyhit = 'Y'

                    elif apchoice['AP Menu'] == f"Steal : {player.apcost - 1} AP":
                        if (player.apcost - 1) > player.ap:
                            print("You do not have enough AP to do this!\n")
                        else:
                            player.ap -= (player.apcost - 1) # Subtracts stealcost from AP
                            roll = random.randint(1, 20)
                            if roll >= 13:
                                if enemy.loot not in inventorydict: # Checks to see if loot item is already in inventory
                                    inventorydict[enemy.loot] = 1 # Sets value and adds to inventory if not in
                                else:
                                    inventorydict[enemy.loot] += 1 # Adds one loot item to inventory if in
                                input(f"You stole 1 {enemy.loot} from the {enemy.name}! Press [Enter] to continue.\n")
                            else: 
                                input(f"You were unable to steal anything from the {enemy.name}. Press [Enter] to continue.\n")
                            enemyhit = 'Y'

                    elif apchoice['AP Menu'] == f"Guard : {player.apcost + 1} AP": # To function this, you would need to make the player class accept armor as an argument
                        if (player.apcost + 1) > player.ap:
                            print("You do not have enough AP to do this!\n")
                        else:
                            player.ap -= (player.apcost + 1) # Subtracts guardcost from AP
                            player.guard()
                            enemyhit = 'Y'

                    elif apchoice['AP Menu'] == f"Double Slash : {player.apcost + 2} AP":
                        if player.apcost > player.ap:
                            print("You do not have enough AP to do this!\n")
                        else:
                            player.ap -= (player.apcost + 1) # Subtracts doublehit from AP
                            enemy_health -= player.double_hit(enemy)
                            enemyhit = 'Y'

                    elif apchoice['AP Menu'] == 'Back':
                        pass

                elif fightchoice['Fight Menu'] == 'Magic': # Magic Attack
                        print(f"{player.name} HP : {player.health} / {player.max_health} | {player.name} MP : {player.magic} / {player.max_magic}\n")
                        if player.magic_focus <= 2:
                            magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", "Back"],),]
                            magchoice = inquirer.prompt(magicmenu)
                        elif player.magic_focus > 2 and player.magic_focus <= 5: # lvl 4
                            magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", f"Windblade : {player.magcost + 2} MP", "Back"],),]
                            magchoice = inquirer.prompt(magicmenu)
                        elif player.magic_focus >= 7: # lvl 8
                            magicmenu = [inquirer.List( 'Magic Menu', message="Select an option", choices=[f"Cure : {player.magcost - 1} MP", f"Firebolt : {player.magcost} MP", f"Windblade : {player.magcost + 2} MP", f"Thunderclap : {player.magcost + 1} MP", "Back"],),]
                            magchoice = inquirer.prompt(magicmenu)

                        if magchoice['Magic Menu'] == f"Cure : {player.magcost - 1} MP":
                            if player.magic_heal() == 'Y':
                                enemyhit = 'Y'

                        elif magchoice['Magic Menu'] == f"Firebolt : {player.magcost} MP":
                            if player.magic < player.magcost:
                                input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                            else:
                                enemy_health -= player.fire(enemy)
                                enemyhit = 'Y'

                        elif magchoice['Magic Menu'] == f"Windblade : {player.magcost + 2} MP":
                            if player.magic < (player.magcost + 2):
                                input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                            else:
                                enemy_health -= player.windblade(enemy)
                                enemyhit = 'Y'

                        elif magchoice['Magic Menu'] == f"Thunderclap : {player.magcost + 1} MP":
                            if player.magic < (player.magcost + 1):
                                input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
                            else:
                                enemy_health -= player.thunderclap(enemy)
                                enemyhit = 'Y'

                        elif magchoice['Magic Menu'] == 'Back':
                            pass

                elif fightchoice['Fight Menu'] == 'Items':
                    itemmenu = [inquirer.List( 'Item Menu', message="Select an option", choices=[f"Potion : {inventorydict['Potion']}", f"Ether : {inventorydict['Ether']}", "Back"],),]
                    itemchoice = inquirer.prompt(itemmenu)

                    if itemchoice['Item Menu'] == f"Potion : {inventorydict['Potion']}":
                        if inventorydict['Potion'] >= 1: # Checks to ensure player actually has a potion to use
                            inventorydict['Potion'] -= 1 # Subtracts a potion from player inventory
                            healamount = random.randint(3, 10) # Healing amount
                            player.health += healamount # Adds healing amt to health
                            if player.health >= player.max_health: # Checks if player exceeded their max health, then reverts to max if so
                                print(f"You healed to max health.\n")
                                player.health = player.max_health
                            else: # Tells player their healing amount if not max
                                print(f"You healed for {healamount} health.\n")
                            
                            if item_used == 'Y': # Enemy Hit if an item has been used this combat
                                enemyhit = 'Y'

                            else: # Changes item_used to 'Y', items are free actions if not used in combat yet
                                item_used = 'Y'
                        else:
                            print("You do not have any potions to use.\n")

                    elif itemchoice['Item Menu'] == f"Ether : {inventorydict['Ether']}":
                        if inventorydict['Ether'] >= 1: # Checks player inventory for an ether
                            inventorydict['Ether'] -= 1 # Subtracts an ether
                            etheramount = random.randint(2, 8) # MP restore amt
                            player.magic += etheramount # Adds MP to Magic pool
                            if player.magic >= player.max_magic: # Checks for max, restores to max if exceeded
                                input(f"You restored to max magic.\n")
                                player.magic = player.max_magic
                            else: # Tells restoration amt if not max
                                input(f"You restored {etheramount} magic.\n")

                            if item_used == 'Y': # Enemy Hit if an item has been used this combat
                                enemyhit = 'Y'

                            else: # Changes item_used to 'Y', items are free actions if not used in combat yet
                                item_used = 'Y'
                        else: # Else for if the player attempts to use an item they don't have
                            print("You do not have any ether.\n")

                    elif itemchoice['Item Menu'] == "Back": # Goes back to fight options
                        continue

                if enemy_health <= 0: # Win scenario checker, enemy death
                    player.experience += enemy.experience
                    player.gold += (enemy.gold)
                    print(f"The {enemy.name} was defeated! {enemy.experience} EXP gained.\n1 {enemy.loot} gained.\n{enemy.gold} Gold gained!\n")
                    input(f"""The {enemy.name} falls to the ground, you watch as the life fades from his eyes and his maniacal ramblings turn to
gasps for air. The Priest has a set of Prayer Beads on him as well, you stow them in your pouch and look around for the exit.
The cave is now devoid of all life, save for yourself. Nothing but the crackling of wood in braziers and your own footsteps
can be heard as you exit. You are now in the Forest.
                          
Press [Enter] to continue.
""")
                    break

                # Enemy Hit
                if enemyhit == 'Y': # If player selects 'Back' they won't be hit
                    if enemy.condition == 'Stunned':
                        input(f"As the lightning strikes the {enemy.name}, their body convulses and they fall to the ground, stunned.\nPress [Enter] to continue.\n")
                    else:
                        enemy.hit(player)

        elif choice['Menu'] == 'Talk to Calielle':
            if player.quest == 2:
                player.experience += 500
                player.gold += 50
                print("You approach Calielle, she seems eager to hear about your investigations.")
                while True:
                    menu = [inquirer.List( 'Menu', message="Select an option", choices=['"Hey Calielle."', '"No wine this time?"', '"About the investigation..."'],),]
                    choice = inquirer.prompt(menu)

                    if choice['Menu'] == '"Hey Calielle."':
                        print(f"""Calielle: "Hey there, {player.name}. Do you have news for me?" """)
                    elif choice['Menu'] == '"No wine this time?"':
                        print(f"""Calielle: "Not this time. I'm nervous about your investigation into the cave. Do you have news for me?" """)
                    elif choice['Menu'] == '"About the investigation..."':
                        player.mainquest = 3
                        del inventorydict['Prayer Beads']
                        input(f"""You tell Calielle the details about your investigation into the cave. Her eyes widen when you mention the Sun Priest and acolyte.
She took the Prayer Beads from you, saying she would need them to provide proof of concept
to her leaders.
                              
Calielle: "You did so good, {player.name}! This will really help us."
The slender Elf woman wraps her arms around you in a quick embrace, when she lets go,
she gives you a smile. "I'm glad to see I was right in saying you didn't look
not useless." She stows the Prayer Beads in her pouch and stands up. "I have to report
to my leaders, but I'll be in touch as soon as I can with what we can do next. For now,
try to lay low and don't draw any attention from the Church of Light. Be safe, see
you soon!" With her farewell, Calielle departed the inn with her cloak up. She left 
a bag of gold on the table for you.

50 gold gained.
500 Experience gained.

Press [Enter] to continue.
""")
                        break