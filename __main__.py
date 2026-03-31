# TITLE
import random as rng
rng_list = [1,2,3,4,5,6,7,8,9,10]
print("The Labyrinth")

#Character Select Loop
select = input("select a character: Knight, Wizard, Fairy (k,w,f,s for stats)")

while select not in ['k','w','f','s','jmc']:
    print("Invalid input")
    select = input("select a character: Knight, Wizard, Fairy (k,w,f,s for stats)")


if (select == 's'):
    print("Knight: Attack - 25, Health - 15")
    print("Wizard: Attack - 20, Health - 20")
    print("Fairy: Attack - 15, Health - 25")
    select = input("select a character: Knight, Wizard, Fairy (k,w,f)")

    while select not in ['k','w','f']:
        print("Invalid input")
        select = input("select a character: Knight, Wizard, Fairy (k,w,f)")
        
if (select == 'k'):
  char = 'Knight'
  atk = int(25)
  hel = int(15)
if (select == 'w'):
  char = 'Wizard'
  atk = int(20)
  hel = int(20)
if (select == 'f'):
  char = 'Fairy'
  atk = int(15)
  hel = int(25)
if (select == 'jmc'):
  char = 'Josh, Creator of the universe, God-King, and Totally awesome dude'
  atk = int(100)
  hel = int(100)


while (select != char):
    print("You've selected", char)
    confirm = input("confirm? (y/n)")
    if(confirm == 'y'):
        select = char
    else:
        select = input("select a character: Knight, Wizard, Fairy (k,w,f,s for stats)")

        while select not in ['k','w','f','s']:
            print("Invalid input")
            select = input("select a character: Knight, Wizard, Fairy (k,w,f,s for stats)")

        if (select == 's'):
            print("Knight: Attack - 25, Health - 15")
            print("Wizard: Attack - 20, Health - 20")
            print("Fairy: Attack - 15, Health - 25")
            select = input("select a character: Knight, Wizard, Fairy (k,w,f)")

            while select not in ['k','w','f','s']:
                print("Invalid input")
                select = input("select a character: Knight, Wizard, Fairy (k,w,f,s for stats)")

        if (select == 'k'):
            char = 'Knight'
            atk = int(25)
            hel = int(15)
        if (select == 'w'):
            char = 'Wizard'
            atk = int(20)
            hel = int(20)
        if (select == 'f'):
            char = 'Fairy'
            atk = int(15)
            hel = int(25)


# Chests will contain items you can take, food will replenish a small amoutn of health, medicine will replenish a lot of health and add more health.
# CHARACTER SPECIFIC ITEMS -  The sword increases atk, but if char = knight, atk increases more. Magic can increase both stats, but if char = wizard, stats are increased further. Fairy drop can increase your health, but if char = fairy, your health increase double more and your attack will double
# ENEMIES - Dragon = high attack and high health and cannot be evaded, will be found in the late game. Troll - 5 atk and 5 hel, found early. goblin - troll with better stats. goblin - goblin with better stats

special_items = ['sword', 'spell_book', 'fairy_drop']

mag_box = ['medicine', 'sword', 'spell_book', 'fairy_drop', 'gremlin', 'energy_crystal', 'milk', 'snake']




def troll_fight(attack, health):
    global atk
    global hel
    troll_hel = int(10)
    troll_atk = int(5)
    while troll_hel > 0:
        print("You attack the troll, dealing", atk, "damage!")
        troll_hel = troll_hel - atk
        if troll_hel <= 0:
            print("You defeated the troll, increasing your attack stat!")
            atk = atk + 5
            print("Attack stat is now", atk)
        else:
            print("Troll has", troll_hel, "health left")
            print("Troll attacks, dealing", troll_atk, "damage!")
            hel = hel - troll_atk
            print("You have", hel,"health left")
            if hel <= 0:
                print("You were defeated, Game Over")
                exit()

def goblin_fight(attack, health):
    global atk
    global hel
    goblin_hel = int(35)
    goblin_atk = int(20)
    while goblin_hel > 0:
        print("You attack the goblin, dealing", atk, "damage!")
        goblin_hel = goblin_hel - atk
        if goblin_hel <= 0:
            print("You defeated the goblin, increasing your health attack stat!")
            atk = atk + 10
            print("Attack stat is now", atk)
            hel = hel + 10
            print("Health is now", hel)
        else:
            print("goblin has", goblin_hel, "health left")
            print("goblin attacks, dealing", goblin_atk, "damage!")
            hel = hel - goblin_atk
            print("You have", hel,"health left")
            if hel <= 0:
                print("You were defeated, Game Over")
                exit()

def dragon_fight(attack, health):
    global atk
    global hel
    dragon_hel = int(50)
    dragon_atk = int(45)
    while dragon_hel > 0:
        print("You attack the dragon, dealing", atk, "damage!")
        dragon_hel = dragon_hel - atk
        if dragon_hel <= 0:
            print("You defeated the dragon and a door on the other side of the room appears. You open it, and the light of a sunny day fills your eyes. You made it, you escaped the labyrinth with your life.")
            exit()
        else:
            print("Dragon has", dragon_hel, "health left")
            print("Dragon attacks, dealing", dragon_atk, "damage!")
            hel = hel - dragon_atk
            print("You have", hel,"health left")
            if hel <= 0:
                print("You were defeated, Game Over")
                exit()

def final_boss():
    action = input("You continue on, and come across a large door. From the outside you can hear heavy breathing. Seeing as you have no where else to go, you decide if you enter the room. (y/n)")
    if action == 'y':
        global atk
        print("You enter the room, and see a dragon. It looks like it has been waiting for this moment. You feel the adrenaline flowing through your veins. Attack stat increase!")
        atk = atk + 5
        print("Attack stat is now", atk)
        dragon_fight(atk, hel)
    else:
        no_input()

def no_input():
    print("You make the bold choice of not moving, letting the elements get to you. You find yourself unable to go on. Game Over")
    exit()



def path1():
    global atk
    global hel
    path1 = input("You enter the maze and swiftly encounter a split path. Do you take the light path or dark path (l/d)")
    if path1 == 'l':
        rand_item = rng.choice(special_items)
        if rand_item == 'sword':
            print("You encounter a chest containing a sword, attack stat increase!")
            if char == 'Knight':
                atk = atk + 15
                print("Attack stat is now", atk)
            else:
                atk = atk + 5
                print("Attack stat is now", atk)
        if rand_item == 'spell_book':
            print("You encounter a chest containing a book of spells, attack stat and health increase!")
            if char == 'Wizard':
                atk = atk + 20
                hel = hel + 15
                print("Attack stat is now", atk)
                print("Health is now", hel)
            else:
                atk = atk + 10
                hel = hel + 10
                print("Attack stat is now", atk)
                print("Health is now", hel)
        if rand_item == 'fairy_drop':
            if char == 'Fairy':
                print("You encounter a chest containing a fairy drop, attack stat and health increase!")
                atk = atk * 2
                hel = hel + 20
                print("Attack stat is now", atk)
                print("Health is now", hel)
            else:
                print("You encounter a chest containing a fairy drop, health increase!")
                hel = hel + 15
                print("Health stat is now", hel)
        path1a()
    if path1 == 'd':
        action = input("You walk through the dark path and encounter a troll, Attack - 5, Health - 5, attack or evade? (a/e)")
        if action == 'a':
            troll_fight(atk, hel)
        else:
            rand_num = int(rng.choice(rng_list))
            if rand_num > 2:
                print("You evaded the enemy successfully")
            else:
                print("You couldn't evade the troll, letting it strike")
                hel = hel - 5
                print("You have", hel, "health left")
                troll_fight(atk, hel)
        path2a()

    else:
        no_input()

def path2a():
    global atk
    global hel
    path2a = input("You continue forward and encounter a split path. Do you take the right path or left path (r/l)")
    if path2a == 'l':
        action = input("You walk into an empty room with a magic box. Open it? (y/n)")
        if action == 'y':
            rand_item = rng.choice(mag_box)

            if rand_item == 'medicine':
                print("You obtained", rand_item)
                hel = hel + 10
                print("Health is now", hel)

            if rand_item == 'sword':
                print("You obtained", rand_item)
                if char == 'Knight':
                    atk = atk + 15
                    print("Attack stat is now", atk)
                else:
                    atk = atk + 5
                    print("Attack stat is now", atk)

            if rand_item == 'spell_book':
                print("You obtained a book of spells")
                if char == 'Wizard':
                    atk = atk + 20
                    hel = hel + 15
                    print("Attack stat is now", atk)
                    print("Health is now", hel)
                else:
                    atk = atk + 10
                    hel = hel + 10
                    print("Attack stat is now", atk)
                    print("Health is now", hel)

            if rand_item == 'fairy_drop':
                print("You obtained a fairy drop")
                print("Attack stat and Health increase")
                if char == 'Fairy':
                    atk = atk * 2
                    hel = hel + 20
                    print("Attack stat is now", atk)
                    print("Health is now", hel)
                else:
                    hel = hel + 15
                    print("Health stat is now", hel)

            if rand_item == 'gremlin':
                print('As you open the box, a vicious gremlin leaps at you, scratching you badly')
                hel = hel - 5
                print("Health is now", hel)

            if rand_item == 'energy_crystal':
                print("You obtained an energy crystal! Health and Attack stat increase!")
                atk = atk * 2.5
                hel = hel * 2.5
                print("Attack stat is now", atk)
                print("Health is now", hel)

            if rand_item == 'milk':
                print("You obtained", rand_item)
                print("Health and Attack stat increase!")
                atk = atk + 5
                hel = hel + 5
                print("Attack stat is now", atk)
                print("Health is now", hel)

            if rand_item == 'snake':
                print('As you open the box, a rogue snake lashes out at you, biting you badly. The venom is too much, everything is going black. Game Over')
                exit()
        else:
            print("You leave the box alone, better safe than sorry!")
        final_boss()
    
    if path2a == 'r':
      if char == 'Josh, Creator of the universe, God-King, and Totally awesome dude':
        print("Being the God-King of the universe and a totally awesome dude, your powers allow you to exit the labryinth and continue ruling the world above.")
        exit()
      else:
        print("You walk into an empty room with literally nothing in it. But as you turn around to leave, the walls start closing in, faster than you can run. You are crushed and are killed immediately. Game Over")
        exit()

    else:
      no_input()
        




        



def path1a():
    global atk
    global hel
    path1a = input("You continue forward and encounter a split path. Do you take the right path or left path (r/l)")
    if path1a == 'l':

        action = input("You walk through the left path and encounter a goblin, Attack - 20, Health - 35, attack or evade? (a/e)")
        if action == 'a':
            goblin_fight(atk, hel)
            print("After a long battle, you see there is only one path ahead of you. You take it, and find some medicine along the way.")
            hel = hel + 10
            print("Health is now", hel)
            final_boss()
        if action == 'e':
            rand_num = int(rng.choice(rng_list))
            if rand_num > 5:
                print("You evaded the enemy successfully")
                print("You advance, but see there is only one path ahead of you. You take it, and find some medicine along the way.")
                hel = hel + 10
                print("Health is now", hel)
                final_boss()
            
            else:
                print("You couldn't evade the goblin, letting it strike")
                hel = hel - 5
                print("You have", hel, "health left")
                goblin_fight(atk, hel)
                print("After a long battle, you see there is only one path ahead of you. You take it, and find some medicine along the way.")
                hel = hel + 10
                print("Health is now", hel)
                final_boss()
    if path1a == 'r':
        path1b()
    else: no_input()



def path1b():
    global atk
    global hel
    action = input("You traverse through the right path, but stop just before you fall into a seemingly bottomless pit. Do you attempt to jump across, or return? (j/r)")
    if action == 'j':
      if char == 'Josh, Creator of the universe, God-King, and Totally awesome dude':
          print("Your powers of awezomeness allow you to transcend the laws of man and you blast out of the labryinth and into the sky, able to rule the world above.")
          exit()
      else:
        rand_num = int(rng.choice(rng_list))
        if rand_num <= 8:
            print("You couldn't clear the jump, leaving you to fall for the rest of eternity. Game Over")
            exit()
        
        else:
            print("You couldn't clear the jump, but the pit wasn't as deep as you initially thought, and you find a chest in it")
            choice = input("Inside the chest you find 3 special items: a sword, a book of spells, and a fairy drop. Which one will you take? (s,b,f)")
            if choice == 's':
              print("attack stat increase!")
              if char == 'Knight':
                atk = atk + 15
                print("Attack stat is now", atk)
                final_boss()
              else:
                atk = atk + 5
                print("Attack stat is now", atk)
                final_boss()
            if choice == 'b':
              print("attack stat and health increase")
              if char == 'Wizard':
                  atk = atk + 15
                  hel = hel + 15
                  print("Attack stat is now", atk)
                  print("Health is now", hel)
                  final_boss()
              else:
                atk = atk + 10
                hel = hel + 10
                print("Attack stat is now", atk)
                print("Health is now", hel)
                final_boss()
            if choice == 'f':
              if char == 'Fairy':
                  print("Attack stat and Health increase")
                  atk = atk * 2
                  hel = hel + 20
                  print("Attack stat is now", atk)
                  print("Health is now", hel)
                  final_boss()
              else:
                  print("Health increase!")
                  hel = hel + 15
                  print("Health stat is now", hel)
                  final_boss()
            else:
                print("You decide to leave the chest alone. Maybe someone else will find it.")
                final_boss()
    if action == 'r':
        path1a()
            
    else:
        no_input()


def game_start():
    print("Welcome to the Labyrinth! Your character is", char)
    tutor_ask = input("Do you want a tutorial? (y/n)")
    if tutor_ask == 'y':
        comb_ask = input("This game is mostly text based. You will be able to navigate through the Labyrinth via buttons that will allow you to select your path. Along the way you may encounter helpful items, obstacles, enemies, and more! Do you want a run-down of the combat system? (y/n)")
        if comb_ask == 'y':
            print("You have 2 stats: Attack and Health. These stats determine your performance in combat. If you encounter an enemy, you can choose to either attack or evade it. If you choose to attack it, your attack stat will determine the amount of damage you do. If your attack stat is higher than the enemy's health, you will defeat it, and gain something valuable from it. If it is not, you may be defeated yourself, ending the game. If you choose to evade the enemy, you will either succeed or fail. If you succeed, you will move past the enemy, but not gain anything. If you fail, you will take a hit. Good luck out there!")
    path1()


if (select == char):
    game_start()