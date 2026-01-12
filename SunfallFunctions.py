# Function file
import random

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

class Player():
    ''' Base Player Class '''

    def __init__(self, name, location, level, health, max_health, magic, max_magic, magic_focus, ap, max_ap, ap_focus, atk, magatk,
                 defense, extradefense, armor, extradamage, extramagic, weapon, magcost, apcost, mainquest, magequest, fightquest, citizen, gold, experience, renown,
                 arenarank, levelstatus, difficulty):
        self.name = name
        self.location = location
        self.level = level
        self.health = health
        self.max_health = max_health
        self.magic = magic
        self.max_magic = max_magic
        self.magic_focus = magic_focus
        self.ap = ap
        self.max_ap = max_ap
        self.ap_focus = ap_focus
        self.atk = atk
        self.magatk = magatk
        self.defense = defense
        self.extradefense = extradefense # Defense granted by skills 
        self.armor = armor
        self.extradamage = extradamage # Damage granted by weapons/skills
        self.extramagic = extramagic # Damage granetd by weapons/skills
        self.weapon = weapon
        self.magcost = magcost
        self.apcost = apcost
        self.mainquest = mainquest # Holds Main Quest Values
        self.magequest = magequest # Holds Mage Quest Values, not in use yet
        self.fighquest = fightquest # Holds Fighters Quest Values, not in use yet
        self.citizen = citizen
        self.gold = gold
        self.experience = experience
        self.renown = renown
        self.arenarank = arenarank
        self.levelstatus = levelstatus
        self.difficulty = difficulty

    def __iter__(self):
        return iter([self.name, self.location, self.level, self.health, self.max_health, self.magic, self.max_magic, self.magic_focus, self.ap, self.max_ap, 
                     self.ap_focus, self.atk, self.magatk, self.defense, self.extradefense, self.armor, self.extradamage, self.extramagic, self.weapon, 
                     self.magcost, self.apcost, self.mainquest, self.magequest, self.fighquest, self.citizen, self.gold, self.experience, self.renown,
                     self.arenarank, self.levelstatus, self.difficulty])
    
    def hit(self, target): # 95% Chance to hit
        ''' Function for normal player attack '''
        hit = random.randint(1, 20)
        if hit == 20:
            attack = (random.randint((self.atk - 4), self.atk)) + self.extradamage + (self.atk + self.extradamage) # Crit damage, lvl 1 raw 6 - 10, lvl 11 raw 46 - 50
            print(f"You critically slash the {target.name}, dealing {attack} damage!\n")
        elif hit == 1:
            attack = 0
            print(f"You slash at the {target.name}, but miss!\n")
        else:
            attack = (random.randint((self.atk - 4), self.atk)) + self.extradamage # Randomized damage
            print(f"You slash at the {target.name}, dealing {attack} damage!\n") # lvl 1 raw, 1 - 5, lvl 11 raw 21 - 25
        return attack
        
    # AP Skills
    def critical_slash(self, target): # 75% Chance to hit
        ''' Critical Slash AP Skill '''
        hit = random.randint(1, 20)
        if hit <= 5: # (25% miss)
            attack = 0
            input(f"You slash at the {target.name} with great strength, but miss! Press [Enter] to continue.\n")
        else:
            attack = (random.randint((self.atk - 4), self.atk)) + self.extradamage + (self.atk + self.extradamage) # Crit damage, lvl 1 raw 6 - 10, lvl 11 raw 46 - 50
            input(f"You ready your focus your strength and critically slash the {target.name}, dealing {attack} damage! Press [Enter] to continue.\n")
        return attack

    def guard(self):
        ''' Guard AP Skill '''
        if self.armor in armors:
            if self.defense >= armors[self.armor]['Defense'] + 2: # Checks to make sure player hasnt defended yet
                input("You attempt to use Guard, but it failed! Press [Enter] to continue.\n")
            else:
                self.defense = (armors[self.armor]['Defense'] + 2)
                input(f"You raise your guard! Defense + 2 = {self.defense}. Press [Enter] to continue.\n")
        else:
            if self.defense >= magic_armors[self.armor]['Defense'] + 2:
                input("You attempt to use Guard, but it failed! Press [Enter] to continue.\n")
            else:
                self.defense = (magic_armors[self.armor]['Defense'] + 2)
                input(f"You raise your guard! Defense + 2 = {self.defense}. Press [Enter] to continue.\n")

    def double_hit(self, target): # 65% Chance to hit
        ''' Double Slash Function'''
        hit = random.randint(1, 20)
        if hit == 20: # 5 % Chance
            attack = ((random.randint((self.atk - 4), self.atk)) + self.extradamage + (self.atk + self.extradamage)) * 2 # Crit damage, lvl 1 raw 12 - 20, lvl 11 raw 92 - 100
            input(f"You slash the {target.name} twice with fury, dealing {attack} damage! Press [Enter] to continue.\n")
        elif hit <= 7: # (35% miss)
            attack = 0
            input(f"You slash furiously at the {target.name}, but miss! Press [Enter] to continue.\n")
        else: # 60% Chance
            attack = ((random.randint((self.atk - 4), self.atk)) + self.extradamage) * 2 # Randomized damage, lvl 1 raw 2 - 10, lvl 11 raw 42 - 50
            input(f"You slash at the {target.name} twice, dealing {attack} damage! Press [Enter] to continue.\n")
        return attack
        
    # MP Skills, all damaging magic has a crit chance of 10%
    def fire(self, target):
        ''' Player Firebolt Hit '''
        self.magic -= self.magcost # 5 Base Cost
        hit = random.randint(1, 20)
        roll = random.randint(1, 20) # Burn Roll
        if hit >= 19: # Spell crit
            magatk = random.randint(self.magatk - 4, self.magatk) + self.extramagic + (self.magatk + self.extramagic) # lvl 1 raw 12 - 16 damage, lvl 11 raw 52 - 56
            if roll >= 9: # 60% Burn Chance
                target.condition = 'Burning'
            input(f"You channel your magic into a potent bolt of fire and direct it at the {target.name}, dealing {magatk} damage! Press [Enter] to continue.\n")
        else:
            choice = random.randint(1, 3)
            magatk = random.randint(self.magatk - 4, self.magatk) + self.extramagic # lvl 1 has 4 to 8 damage, lvl 11 raw 24 - 28
            if roll >= 14: # 35% Burn Chance
                target.condition = 'Burning'
            match choice:
                case 1:
                    input(f"You launch a bolt of fire at the {target.name}, dealing {magatk} damage! Press [Enter] to continue.\n")
                case 2:
                    input(f"You form a firebolt in your hands and slam it into the {target.name}, dealing {magatk} damage! Press [Enter] to continue.\n")
                case 3:
                    input(f"You throw a firebolt at the {target.name}, dealing {magatk} damage! Press [Enter] to continue.\n")
        return magatk

    def magic_heal(self):
        ''' Player Magic Heal '''
        if self.magic < (self.magcost - 1): # 4 Base Cost
            turn = 'N'
            input(f"You do not have enough Magic to do this! Press [Enter] to continue.\n")
        else:
            turn = 'Y'
            self.magic -= (self.magcost - 1)
            magheal = random.randint(self.magatk - 5, self.magatk) + self.extramagic
            self.health += magheal

            if self.health >= self.max_health:
                self.health = self.max_health
                input(f"You healed to your max health of {self.max_health} HP! Press [Enter] to continue.\n")
            else:
                input(f"You healed yourself for {magheal}, to {self.health} HP! Press [Enter] to continue.\n")
        return turn
    
    def windblade(self, target):
        ''' Windblade Magic Function '''
        self.magic -= (self.magcost + 2) # 7 Base Cost 
        hit = random.randint(1, 20)
        roll = random.randint(1, 20) # Execute Roll
        if hit >= 19: # Spell crit
            magatk = random.randint(self.magatk + 2, self.magatk + 10) + self.extramagic + ((self.magatk + 10) + self.extramagic) # level 1 raw 28 - 36 damage, Level 11 raw 68 - 76

            input(f"You summon a gust of sharp wind before you. You propel the windblade with great force into the {target.name}, dealing {magatk} damage!\nPress [Enter] to continue.\n")
            if roll >= 19: # 10% Death Chance
                target.health = 0
                input(f"Your Windblade was so forceful that it shredded the {target.name} apart!")
        else:
            choice = random.randint(1, 3)
            magatk = random.randint(self.magatk + 2, self.magatk + 10) + self.extramagic # level 1 raw 10 - 18, lvl 11 raw 30 - 38
            match choice:
                case 1:
                    input(f"You summon a gust of sharp wind before you. You propel the windblade into the {target.name}, dealing {magatk} damage!\nPress [Enter] to continue.\n")
                case 2:
                    input(f"You form a sharp blade of wind before you. You thrust it into the {target.name}, dealing {magatk} damage!\nPress [Enter] to continue.\n")
                case 3:
                    input(f"You call wind in the form of a blade and push it forth into the {target.name}, dealing {magatk} damage!\nPress [Enter] to continue.\n")
            if roll == 20: # 5% Death Chance
                target.health = 0
                input(f"Your Windblade was so forceful that it shredded the {target.name} apart!")
        return magatk

    def thunderclap(self, target):
        ''' Thunderclap Magic function'''
        self.magic -= (self.magcost + 1) # 6 Base Cost
        hit = random.randint(1, 20)
        roll = random.randint(1, 20) # Stun Roll
        if hit >= 19: # Spell crit, 10% Chance
            magatk = random.randint(self.magatk - 2, self.magatk + 3) + self.extramagic + ((self.magatk + 3) + self.extramagic) # level 1 raw 17 - 22 damage, lvl raw 11 57 - 62
            input(f"Lightning fulminates in your hand as you muster your magic. You throw the lightning bolt with all of your might at the {target.name}, dealing {magatk} damage!\nPress [Enter] to continue.\n")
            if roll >= 12: # 45% Stun Chance
                target.condition = 'Stunned'
        else:
            choice = random.randint(1, 3)
            magatk = random.randint(self.magatk - 2, self.magatk + 3) + self.extramagic # level 1 has 6 - 11 damage
            match choice:
                case 1:
                    input(f"Lightning strikes at your close surroundings as it forms within your hand. You throw the lightning bolt at the {target.name}, dealing {magatk} damage!\nPress [Enter] to continue.\n")
                case 2:
                    input(f"You channel your magic into the form of lightning. You throw the lightning bolt at the {target.name}, dealing {magatk} damage!\nPress [Enter] to continue.\n")
                case 3:
                    input(f"Lightning arcs and crackles within your hand. You throw the lightning bolt at the {target.name}, dealing {magatk} damage!\nPress [Enter] to continue.\n")
            if roll >= 5: #25% Stun Chance
                target.condition = 'Stunned'
        return magatk

    def forest_fight(self):
        ''' Sets up a fight in the forest '''
        forestenemylist = []
        if self.level >= 1 and self.level <= 3: # If level one to three, player will encounter these three
            forestenemylist.append(wolf)
            forestenemylist.append(forest_spider)
            forestenemylist.append(boar)
        if self.level >= 2 and self.level <= 5: # If level 2 to 5, player can encounter these enemies
            forestenemylist.append(dire_wolf)
            forestenemylist.append(wood_runner)
            forestenemylist.append(bandit_miscreant)
        if self.level >= 3 and self.level <= 6: # If level 3 to 6, player can encounter these enemies
            forestenemylist.append(black_bear)
        if self.level >= 4 and self.level <= 7: # If level 4 to 7, player can encounter these enemies
            forestenemylist.append(bandit_raider)
            forestenemylist.append(elfmage_apprentice)
            forestenemylist.append(lesser_Fspirit)
        if self.level >= 5 and self.level <= 8: # If level 5 to 8, player can encounter these enemies
            forestenemylist.append(brown_bear)
            forestenemylist.append(Ftroll)
        if self.level >= 6 and self.level <= 9: # If level 6 to 9, player can encounter these enemies
            forestenemylist.append(skeleton_warrior)
            forestenemylist.append(Fogre)
            forestenemylist.append(elfmage_scholar)
        if self.level >= 7 and self.level <= 10: # If level 7 to 10, player can encounter these enemies
            forestenemylist.append(Fspirit)
            forestenemylist.append(skeleton_archer)
            forestenemylist.append(bandit_pillager)
        if self.level >= 8 and self.level <= 11: # If level 8 to 11, player can encounter these enemies
            forestenemylist.append(minotaur)
        if self.level >= 9 and self.level <= 12: # If level 9 to 12, player can encounter these enemies
            forestenemylist.append(bandit_headtaker)
        if self.level >= 10 and self.level <= 13: # If level 10 to 13, player can encounter these enemies
            forestenemylist.append(bandit_arsonist)
        if self.level >=11 and self.level <= 14: # If level 11 to 14, player can encounter these enemies
            forestenemylist.append(poison_drake)

        target = random.choice(forestenemylist)
        return target
    
    def plainsfight(self):
        ''' Sets up a fight in the plains '''
        plainsenemylist = []
        if self.level >= 1 and self.level <= 3: # If level one to three, player will encounter these three. LVL 1
            plainsenemylist.append(boar)
        if self.level >= 2 and self.level <= 5: # If level 2 to 5, player can encounter these enemies. LVL 2
            plainsenemylist.append(winged_wind_serpent)
            plainsenemylist.append(bandit_miscreant)
        if self.level >= 3 and self.level <= 6: # If level 3 to 6, player can encounter these enemies. LVL 3
            plainsenemylist.append(winged_fire_serpent)
        if self.level >= 4 and self.level <= 7: # If level 4 to 7, player can encounter these enemies. LVL 4
            plainsenemylist.append(bandit_raider)
            plainsenemylist.append(elfmage_apprentice)
            plainsenemylist.append(badger)
        if self.level >= 5 and self.level <= 8: # If level 5 to 8, player can encounter these enemies
            plainsenemylist.append(lesser_WindSpirit)
        if self.level >= 6 and self.level <= 9: # If level 6 to 9, player can encounter these enemies
            plainsenemylist.append(skeleton_warrior)
            plainsenemylist.append(Ptroll)
            plainsenemylist.append(elfmage_scholar)
        if self.level >= 7 and self.level <= 10: # If level 7 to 10, player can encounter these enemies
            plainsenemylist.append(psnake)
            plainsenemylist.append(skeleton_archer)
            plainsenemylist.append(bandit_pillager)
        if self.level >= 8 and self.level <= 11: # If level 8 to 11, player can encounter these enemies
            plainsenemylist.append(minotaur)
            plainsenemylist.append(WindSpirit)
        if self.level >= 9 and self.level <= 12: # If level 9 to 12, player can encounter these enemies
            plainsenemylist.append(bandit_headtaker)
            plainsenemylist.append(fire_drake)
        if self.level >= 10 and self.level <= 13: # If level 10 to 13, player can encounter these enemies
            plainsenemylist.append(bandit_arsonist)
        # if self.level >=11 and self.level <= 14: # If level 11 to 14, player can encounter these enemies
        #     plainsenemylist.append()
        # if self.level >=12 and self.level <= 15: # If level 12 to 15, player can encounter these enemies
        #     plainsenemylist.append()
        if self.level >=13 and self.level <= 16: # If level 13 to 16, player can encounter these enemies
            plainsenemylist.append(wind_drake)

        target = random.choice(plainsenemylist)
        return target

# Loot lists for multi-loot enemies
ogreloot = ['Pebble', 'Ogre Tooth']
skeletonloot = ['Bone', 'Garnet Ring']

class Enemy():
    ''' Base Enemy Class '''

    def __init__(self, name, level, health, attack, experience, condition) -> None:
        self.name = name
        self.level = level
        self.health = health
        self.attack = attack
        self.experience = experience
        self.condition = condition

    def hit(self, target):
        ''' Base Enemy Hit Function '''
        enemyattack = (random.randint(self.attack - 5, self.attack) - target.defense) # Randomize enemy damage
        if enemyattack <= 1:
            enemyattack = 1
        target.health -= enemyattack

        # Green magic enemies
        if self.name == 'Forest Spirit' or self.name == 'Lesser Forest Spirit' or self.name == 'Greater Forest Spirit':
            input(f"The {self.name} hurls a bolt of green magic at you! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        elif self.name == 'Lesser Wind Elemental' or self.name == 'Wind Elemental' or self.name == 'Greater Wind Elemental':
            input(f"The {self.name} propels cuttings winds into you! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")

    def run_hit(self, target):
        enemyattack = (random.randint(1, self.attack - 2) - target.defense) #randomize enemy damage
        if enemyattack <= 1:
            enemyattack = 1
        target.health -= enemyattack

        if self.name == 'Forest Spirit' or self.name == 'Lesser Forest Spirit' or self.name == 'Greater Forest Spirit':
            input(f"The {self.name} makes another attempt on your life with its magic as you try to escape! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        elif self.name == 'Lesser Wind Elemental' or self.name == 'Wind Elemental' or self.name == 'Greater Wind Elemental':
            input(f"The {self.name} attempts to cut you with its wind as you run! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")

# Collection of enemies w/o loot
lesser_Fspirit = Enemy('Lesser Forest Spirit', 4, 39, 10, 147, 'Normal')
Fspirit = Enemy('Forest Spirit', 7, 64, 12, 228, 'Normal')
greater_Fspirit = Enemy('Greater Forest Spirit', 10, 92, 15, 321, 'Normal')
lesser_WindSpirit = Enemy('Lesser Wind Elemental', 5, 42, 12, 162, 'Normal')
WindSpirit = Enemy('Wind Elemental', 8, 70, 14, 252, 'Normal')
greater_WindSpirit = Enemy('Greater Wind Elemental', 12, 92, 17, 327, 'Normal')

# Enemy Level Standards: Health should be around 2x - 4x Player's attack stat, Attack should be /8 - /5 Player's health stat
# EXP is 2 - 3x enemy high total (level 1: (20 + 8) x 2 = 56)
# Level 1 - Health: 10 - 20, Attack: 5 - 8, EXP: 56 - 84
# Level 2 - Health: 14 - 28, Attack: 6 - 9, EXP: 74 - 111
# Level 3 - Health: 18 - 36, Attack: 7 - 10, EXP: 92 - 138
# Level 4 - Health: 22 - 44, Attack: 8 - 11, EXP: 110 - 165
# Level 5 - Health: 26 - 52, Attack: 9 - 12, EXP: 128 - 192
# Level 6 - Health: 30 - 60, Attack: 10 - 13, EXP: 146 - 219
# Level 7 - Health: 34 - 68, Attack: 11 - 14, EXP: 164 - 246
# Level 8 - Health: 38 - 76, Attack: 12 - 15, EXP: 182 - 273
# Level 9 - Health: 42 - 84, Attack: 13 - 16, EXP: 200 - 300
# Level 10 - Health: 46 - 92, Attack: 14 - 18, EXP: 220 - 330
# Level 11 - Health: 50 - 100, Attack: 15 - 19, EXP: 238 - 357
# Level 12 - Health: 54 - 108, Attack: 16 - 20, EXP: 256 - 384
# Level 13 - Health: 58 - 116, Attack: 18 - 22, EXP: 276 - 414
# Level 14 - Health: 62 - 124, Attack: 19 - 23, EXP: 294 - 441
# Level 15 - Health: 66 - 132, Attack: 20 - 24, EXP: 312 - 468
# Boss enemies health 7x players attack, attack /4 Player health rounded down

class Human_Enemy(Enemy):
    ''' Enemies defined as a humanoid '''

    def __init__(self, name, level, health, attack, experience, condition, loot, gold) -> None:
        super().__init__(name, level, health, attack, experience, condition)
        self.loot = loot
        self.gold = gold
    
    def hit(self, target):
        ''' Human Enemy Hit Function '''
        enemyattack = (random.randint(self.attack - 5, self.attack) - target.defense) # Randomize enemy damage
        if enemyattack <= 1:
            enemyattack = 1
        target.health -= enemyattack

        # Gold stealing enemies
        if self.name == 'Bandit Miscreant' or self.name == 'Bandit Raider' or self.name == 'Bandit Pillager':
            input(f"The {self.name} plants a strike of their axe into your side! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
            # target.gold -= self.gold_steal(target)
        # Dagger, poison enemies
        elif self.name == 'Wood Runner':
            input(f"The {self.name} pierces your skin with their dagger! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
            if poisonroll() == 'Poisoned' and enemyattack > 0:
                poisondamage = random.randint(1, 5)
                target.health -= poisondamage
                input(f"\nYou are Poisoned! {poisondamage} damage taken! Press [Enter] to continue.\n")
        # Battleaxe enemies
        elif self.name == 'Bandit Headtaker':
            input(f"The {self.name} strikes at you with his battleaxe! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        # Archer enemies
        elif self.name == 'Skeleton Archer':
            input(f"The {self.name} knocks an arrow and fires it into you! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        # Sword Enemies
        elif self.name == 'Skeleton Warrior':
            input(f"The {self.name} slashes you with their sword! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        # Apprentice mages
        elif self.name == 'Elven Mage Apprentice':
            input(f"The {self.name} a summons a small bolt of lightning to strike you! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        # Scholar Mages
        elif self.name == 'Elven Mage Scholar':
            input(f"The {self.name} a summons a bolt of lightning from the sky to strike you! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        # Burning enemies
        elif self.name == 'Bandit Arsonist':
            input(f"The {self.name} swings his flaming sword at you! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
            if fireroll() == 'Burning' and enemyattack > 0:
                burndamage = random.randint(4, 8)
                target.health -= burndamage
                input(f"\nYou are were burned! {burndamage} damage taken! Press [Enter] to continue. ")
        elif self.name == 'Mugger' or self.name == 'Petty Thief' or self.name == 'Thief':
            input(f"The {self.name} stabs and slices at you with their dagger. {enemyattack} damage dealt to you!\nPress [Enter] to continue.\n")
        elif self.name == 'Cultist':
            input(f"The crazed {self.name} stabs and slices at you with their dagger! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        elif self.name =='Cultist Priest':
            input(f"The maniacal {self.name} summons a ray of dark-infused light and pierces you with it! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")

    def run_hit(self, target):
        enemyattack = (random.randint(1, self.attack - 2) - target.defense) #randomize enemy damage
        if enemyattack <= 1:
            enemyattack = 1
        target.health -= enemyattack

        if self.name == 'Skeleton Archer':
            input(f"The {self.name} lodges another arrow into you as you run! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        elif self.name == 'Bandit Arsonist' or self.name == 'Bandit Headtaker':
            input(f"The {self.name} swipes at you feet as you turn to run! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        elif self.name == 'Wood Runner' or self.name == 'Skeleton Warrior':
            input(f"The {self.name} strikes out at you as you attempt an escape! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        elif self.name == 'Bandit Miscreant' or self.name == 'Bandit Raider':
            input(f"The {self.name} charges you as you make your escape attempt! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        elif self.name == 'Elven Mage Apprentice' or self.name == 'Elven Mage Scholar':
            input(f"The {self.name} makes another attempt on your life with its magic as you try to escape! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        elif self.name == 'Mugger' or self.name == 'Petty Thief' or self.name == 'Thief':
            g_stolen = random.randint(1, 5)
            target.gold -= g_stolen
            if target.gold < 0:
                target.gold = 0
            input(f"The {self.name} makes grabs at you with dagger and hand as you make a break for it! {enemyattack} damage dealt to you.\n{g_stolen} gold stolen!\n\nPress [Enter] to continue.\n")

# Humanoid enemy collection
# Thieves
mugger = Human_Enemy('Mugger', 1, 14, 7, 63, 'Normal', 'Spider Venom', 3)
thief3 = Human_Enemy('Petty Thief', 3, 33, 9, 126, 'Normal', 'Iron Bar', 8)
thief6 = Human_Enemy('Thief', 6, 55, 11, 198, 'Normal', 'Elven Ring', 16)
thief9 = Human_Enemy('Thief Cutpurse', 9, 75, 14, 267, 'Normal', 'Spider Venom', 21)

# Cultists
cultist = Human_Enemy('Cultist', 2, 24, 8, 96, 'Normal', 'Prayer Beads', 2)
cal_cave_boss = Human_Enemy('Cultist Priest', 3, 63, 12, 338, 'Normal', 'Prayer Beads', 27) # Boss

# Bandits
wood_runner = Human_Enemy('Wood Runner', 2, 25, 7, 102, 'Normal', 'Elm Bark', 4)
bandit_miscreant = Human_Enemy('Bandit Miscreant', 2, 27, 9, 108, 'Normal', 'Iron Bar', 4)
bandit_raider = Human_Enemy('Bandit Raider', 4, 43, 11, 162, 'Normal', 'Iron Bar', 10)
bandit_pillager = Human_Enemy('Bandit Pillager', 7, 61, 13, 222, 'Normal', 'Steel Bar', 13)
bandit_headtaker = Human_Enemy('Bandit Headtaker', 9, 84, 16, 300, 'Normal', 'Steel Bar', 22)
bandit_arsonist = Human_Enemy('Bandit Arsonist', 10, 84, 16, 310, 'Normal', 'Steel Bar', 17)
elfmage_apprentice = Human_Enemy('Elven Mage Apprentice', 4, 32, 14, 138, 'Normal', 'Elven Ring', 4)
elfmage_scholar = Human_Enemy('Elven Mage Scholar', 6, 47, 16, 189, 'Normal', 'Elven Ring', 5)
skeleton_warrior = Human_Enemy('Skeleton Warrior', 6, 61, 12, 219, 'Normal', random.choice(skeletonloot), 17)
skeleton_archer = Human_Enemy('Skeleton Archer', 7, 62, 13, 225, 'Normal', random.choice(skeletonloot), 21)

# Enemy Level Standards: Health should be around 2x - 4x Player's attack stat, Attack should be /8 - /5 Player's health stat
# EXP is 2 - 3x enemy high total (level 1: (20 + 8) x 2 = 56)
# Level 1 - Health: 10 - 20, Attack: 5 - 8, EXP: 56 - 84
# Level 2 - Health: 14 - 28, Attack: 6 - 9, EXP: 74 - 111
# Level 3 - Health: 18 - 36, Attack: 7 - 10, EXP: 92 - 138
# Level 4 - Health: 22 - 44, Attack: 8 - 11, EXP: 110 - 165
# Level 5 - Health: 26 - 52, Attack: 9 - 12, EXP: 128 - 192
# Level 6 - Health: 30 - 60, Attack: 10 - 13, EXP: 146 - 219
# Level 7 - Health: 34 - 68, Attack: 11 - 14, EXP: 164 - 246
# Level 8 - Health: 38 - 76, Attack: 12 - 15, EXP: 182 - 273
# Level 9 - Health: 42 - 84, Attack: 13 - 16, EXP: 200 - 300
# Level 10 - Health: 46 - 92, Attack: 14 - 18, EXP: 220 - 330
# Level 11 - Health: 50 - 100, Attack: 15 - 19, EXP: 238 - 357
# Level 12 - Health: 54 - 108, Attack: 16 - 20, EXP: 256 - 384
# Level 13 - Health: 58 - 116, Attack: 18 - 22, EXP: 276 - 414
# Level 14 - Health: 62 - 124, Attack: 19 - 23, EXP: 294 - 441
# Level 15 - Health: 66 - 132, Attack: 20 - 24, EXP: 312 - 468
# Boss enemies health 7x players attack, attack /4 Player health rounded down

class Beast_Enemy(Enemy):
    ''' Enemies defined as a beast '''

    def __init__(self, name, level, health, attack, experience, condition, loot) -> None:
        super().__init__(name, level, health, attack, experience, condition)
        self.loot = loot

    def hit(self, target):
        ''' Beast Enemy hit function '''
        enemyattack = (random.randint(self.attack - 5, self.attack) - target.defense) # Randomize enemy damage
        if enemyattack <= 1:
            enemyattack = 1
        target.health -= enemyattack

        # Clawed, non poisoning enemies
        if self.name == 'Wolf' or self.name == 'Dire Wolf' or self.name == 'Badger':
            input(f"The {self.name} lashes out with a swipe of its claws! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        # Fanged, poison enemies
        elif self.name == 'Forest Spider' or self.name == 'Giant Plains Snake':
            input(f"The {self.name} lunges at you with its fangs! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
            if poisonroll() == 'Poisoned':
                if self.name == 'Forest Spider':
                    poisondamage = random.randint(1, 3)
                else:
                    poisondamage = random.randint(3, 6)
                target.health -= poisondamage
                input(f"\nYou are Poisoned! {poisondamage} damage taken! Press [Enter] to continue.\n")
        # Tusked enemies
        elif self.name == 'Boar' or self.name == 'Minotaur':
            input(f"The {self.name} gores you with its tusks! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        # Very strong enemies
        elif self.name == 'Black Bear' or self.name == 'Brown Bear' or self.name == 'Forest Troll' or self.name == 'Forest Ogre':
            input(f"The {self.name} strikes at you with brutal strength! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        # Drakes
        elif self.name == 'Fire Drake':
            input(f"The {self.name} swipes at you with its searing claws! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
            if fireroll() == 'Burning':
                burndamage = random.randint(3, 6)
                target.health -= burndamage
                input(f"\nYou are were burned! {burndamage} damage taken! Press [Enter] to continue. ")
        elif self.name == 'Poison Drake':
            input(f"The {self.name} swipes at you with its toxic claws! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
            if poisonroll() == 'Poisoned':
                poisondamage = random.randint(4, 7)
                target.health -= poisondamage
                input(f"\nYou are Poisoned! {poisondamage} damage taken! Press [Enter] to continue.\n")
        elif self.name == 'Wind Drake':
            input(f"The {self.name} summons sharp gusts of wind to assault you! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        # Winged Serpents
        elif self.name == 'Winged Fire Serpent' or self.name == 'Winged Wind Serpent':
            input(f"The {self.name} spits magic at you! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        # Anguis
        elif self.name == 'Anguis, Terror of the Plains':
            input(f"{self.name} crashes hard onto your body with its own massive being! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
    
    def run_hit(self, target):
        enemyattack = (random.randint(1, self.attack - 2) - target.defense) #randomize enemy damage
        if enemyattack <= 1:
            enemyattack = 1
        target.health -= enemyattack

        # Enemy Hit during run
        if self.name == 'Wolf' or self.name == 'Dire Wolf' or self.name == 'Giant Plains Snake':
            print(f"The {self.name} quickly bites you as you attempt to get away! {enemyattack} damage dealt to you.\n")
        elif self.name == 'Forest Spider' or self.name == 'Forest Troll' or self.name == 'Forest Ogre' or self.name == 'River Troll' or self.name == 'Badger':
            input(f"The {self.name} strikes out at you as you attempt an escape! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        elif self.name == 'Boar' or self.name == 'Black Bear' or self.name == 'Brown Bear' or self.name == 'Minotaur':
            input(f"The {self.name} charges you as you make your escape attempt! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        elif self.name == 'Poison Drake' or self.name == 'Fire Drake' or self.name == 'Wind Drake':
            input(f"The {self.name} swipes its tail at you as you attempt your escape! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        elif self.name == 'Winged Fire Serpent' or self.name == 'Winged Wind Serpent':
            input(f"The {self.name} spits magic at you as you flee! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")
        elif self.name == 'Anguis, Terror of the Plains':
            input(f"{self.name} realizes its opportunity and makes an attack on you as you run! {enemyattack} damage dealt to you.\nPress [Enter] to continue.\n")

# Collection of Beast enemies
# Forest Enemies
wolf = Beast_Enemy('Wolf', 1, 15, 7, 66, 'Normal', 'Wolf Pelt')
forest_spider = Beast_Enemy('Forest Spider', 1, 14, 7, 63, 'Normal', 'Spider Venom')
dire_wolf = Beast_Enemy('Dire Wolf', 2, 24, 9, 99, 'Normal', 'Dire Wolf Pelt')
black_bear = Beast_Enemy('Black Bear', 3, 36, 10, 138, 'Normal', 'Black Bear Pelt')
brown_bear = Beast_Enemy('Brown Bear', 5, 52, 12, 192, 'Normal', 'Brown Bear Pelt')
Ftroll = Beast_Enemy('Forest Troll', 5, 48, 13, 183, 'Normal', 'Troll Tooth')
Fogre = Beast_Enemy('Forest Ogre', 6, 66, 11, 231, 'Normal', random.choice(ogreloot))
poison_drake = Beast_Enemy('Poison Drake', 11, 88, 15, 330, 'Normal', 'Drake Fang')

vicuna = Beast_Enemy('Vicuna the Forest Dragon', 14, 217, 26, 20625, 'Normal', "Vicuna's Horn") # Boss

# Plains Enemies
badger = Beast_Enemy('Badger', 4, 39, 10, 147, 'Normal', 'Badger Claw')
psnake = Beast_Enemy('Giant Plains Snake', 7, 52, 11, 200, 'Normal', 'Snake Venom')
winged_fire_serpent = Beast_Enemy('Winged Fire Serpent', 3, 21, 8, 87, 'Normal', 'Serpent Fang')
winged_wind_serpent = Beast_Enemy('Winged Wind Serpent', 2, 16, 8, 72, 'Normal', 'Serpent Fang')
Ptroll = Beast_Enemy('River Troll', 6, 54, 13, 201, 'Normal', 'Troll Tooth')
fire_drake = Beast_Enemy('Fire Drake', 9, 76, 14, 270, 'Normal', 'Drake Fang')
wind_drake = Beast_Enemy('Wind Drake', 13, 108, 20, 384, 'Normal', 'Drake Fang')

anguis = Beast_Enemy('Anguis, Terror of the Plains', 11, 175, 22, 12500, 'Normal', "Anguis' Fang") # Boss

# Universals
boar = Beast_Enemy('Boar', 1, 21, 6, 81, 'Normal', 'Boar Tusk')
minotaur = Beast_Enemy('Minotaur', 8, 73, 16, 267, 'Normal', 'Minotaur Horn')

# Enemy Level Standards: Health should be around 2x - 4x Player's attack stat, Attack should be /8 - /5 Player's health stat
# EXP is 2 - 3x enemy high total (level 1: (20 + 8) x 2 = 56)
# Level 1 - Health: 10 - 20, Attack: 5 - 8, EXP: 56 - 84
# Level 2 - Health: 14 - 28, Attack: 6 - 9, EXP: 74 - 111
# Level 3 - Health: 18 - 36, Attack: 7 - 10, EXP: 92 - 138
# Level 4 - Health: 22 - 44, Attack: 8 - 11, EXP: 110 - 165
# Level 5 - Health: 26 - 52, Attack: 9 - 12, EXP: 128 - 192
# Level 6 - Health: 30 - 60, Attack: 10 - 13, EXP: 146 - 219
# Level 7 - Health: 34 - 68, Attack: 11 - 14, EXP: 164 - 246
# Level 8 - Health: 38 - 76, Attack: 12 - 15, EXP: 182 - 273
# Level 9 - Health: 42 - 84, Attack: 13 - 16, EXP: 200 - 300
# Level 10 - Health: 46 - 92, Attack: 14 - 18, EXP: 220 - 330
# Level 11 - Health: 50 - 100, Attack: 15 - 19, EXP: 238 - 357
# Level 12 - Health: 54 - 108, Attack: 16 - 20, EXP: 256 - 384
# Level 13 - Health: 58 - 116, Attack: 18 - 22, EXP: 276 - 414
# Level 14 - Health: 62 - 124, Attack: 19 - 23, EXP: 294 - 441
# Level 15 - Health: 66 - 132, Attack: 20 - 24, EXP: 312 - 468
# Boss enemies health 7x players attack, attack /4 Player health rounded down

class Arena_Enemy(Enemy):
    ''' Enemies defined as an arena enemy '''

    def __init__(self, name, level, health, attack, experience, condition, gold, renown) -> None:
        super().__init__(name, level, health, attack, experience, condition)
        self.gold = gold
        self.renown = renown

    def hit(self, target):
        ''' Arena enemy hit '''
        if self.name != 'Boone the Barbarian':
            enemyattack = (random.randint(self.attack - 5, self.attack) - target.defense) # Randomize enemy damage
            if enemyattack <= 1:
                enemyattack = 1
            input(f"{self.name} swings their weapon at you! {enemyattack} damage dealt to you. Press [Enter] to continue.\n")
        elif self.name == 'Town Guard':
            enemyattack = (random.randint(self.attack - 5, self.attack) - target.defense) # Randomize enemy damage
            input(f"The {self.name} skewers you with his spear! {enemyattack} damage dealt to you. Press [Enter] to continue.\n")
        else:
            enemyattack = (random.randint(9, self.attack) - target.defense) # Randomize enemy damage
            if enemyattack <= 1:
                enemyattack = 1
            input(f"{self.name} brutally swings his axe at you! {enemyattack} damage dealt to you. Press [Enter] to continue.\n")
        target.health -= enemyattack

# Arena Enemy Collection, Actual Arena enemies should be pretty tough (+5 Health, -1, meet, or +1 attack)
town_guard = Arena_Enemy('Town Guard', 3, 36, 10, 138, 'Normal', 4, -5) # Due to how it works, it's here
tavern_patron = Arena_Enemy('Tavern Patron', 1, 10, 4, 12, 'Normal', 2, -2) # Due to how it works, it's here
rookie = Arena_Enemy('Red Team Rookie', 2, 33, 7, 120, 'Normal', 10, 1)
pit_fighter = Arena_Enemy('Red Team Pit Fighter', 3, 41, 9, 150, 'Normal', 15, 2)
pit_hound = Arena_Enemy('Red Team Pit Hound', 4, 49, 11, 180, 'Normal', 30, 2)
myrmidon = Arena_Enemy('Red Team Myrmidon', 5, 57, 12, 207, 'Normal', 50, 2)
seneschal = Arena_Enemy('Red Team Seneschal', 6, 63, 13, 228, 'Normal', 80, 3)
champion = Arena_Enemy('Red Team Champion', 7, 72, 15, 261, 'Normal', 110, 3)
boone = Arena_Enemy('Boone the Barbarian', 8, 133, 19, 6000, 'Normal', 425, 10) # Boss, so he gives 1/8 of next lvl req above (48000 (lvl 9)/8 = 6000)

def poisonroll() -> int: # Function to roll for poison
    '''This function rolls for poison from poisoning enemies'''
    roll = random.randint(1, 20) # Roll a d20
    if roll >= 16:
        condition = 'Poisoned'
        return condition
    else:
        condition = 'Normal'
        return condition

def fireroll() -> int:
    ''' This functions rolls for fire from burning enemies '''
    roll = random.randint(1, 20)
    if roll >= 18: # Smaller chance than poison due to more damage
        condition = 'Burning'
        return condition
    else:
        condition = 'Normal'
        return condition

# def goldsteal():
#     '''This function rolls for steal from gold stealing enemies'''
#     roll = random.randint(1, 20)
#     if roll >= 19:
#         steal = 5
#     else:
#         steal = 0
#     return steal
