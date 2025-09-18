from room import Room
from item import Item

# ----------------------------
# create rooms
# ----------------------------

great_hall = Room("Great Hall")
great_hall.set_description("A huge room with enchanted ceiling and floating candles.\n")

forbidden_forest = Room("Forbidden Forest")
forbidden_forest.set_description("Dark, eerie, and full of strange noises.\n")

fat_lady_portrait = Room("Fat Lady Portrait")
fat_lady_portrait.set_description("The portrait of the Fat Lady greets you as you approach.\n")

gryffindor_common_room = Room("Gryffindor Common Room")
gryffindor_common_room.set_description("A cozy, warm room filled with squashy armchairs and a roaring fireplace. This is where Gryffindors gather.")

girls_dormitory = Room("Girls Dormitory")
girls_dormitory.set_description("You are in the girl's dormitory.") #find a different message

boys_dormitory = Room("Boys Dormitory")
boys_dormitory.set_description("\nYou step into the familiar circular room lined with four-poster beds draped in deep red curtains. The faint smell of treacle tart lingers in the air. Ron's trunk is half-open with socks spilling out, and Neville's toad Trevor is nowhere to be seen as usual. Nothing of importance here - perhaps you should try else where. ")

room_of_requirements = Room("Room of Requirements")
room_of_requirements.set_description("\nThe doors creaks open, revealing a vast room that seems to shift and reshape itself. Shelves, books and curious objects shimmer into existence.\nThe Room Of Requirements has appeared.") 

lockhart_office = Room("Lockhart's Office")
lockhart_office.set_description("You step into Professor Lockhart's Office; walls plastered with countless portraits of himself striking heroic poses. Lockhart beams at the sight of you, immediatly launching into a story about how he once defeated a fearsome banshee single-handedly, though the details sound a little too polished.")

moaning_myrtle_bathroom = Room("Moaning Myrtle's Bathroom")
moaning_myrtle_bathroom.set_description("You step into Moaning Myrtle's bathroom. The air feels damp and heavy.")

chamber_of_secrets = Room("Chamber Of Secrets")
chamber_of_secrets.set_description("You step into the cold hard marble floor of the Chamber Of Secrets.") #find a different message

# ----------------------------
# available action words in the rooms
# ----------------------------

great_hall.set_allowed_actions(["read"])

forbidden_forest.set_allowed_actions(["north", "south", "lumos", "expelliarmus", "incendio"])

fat_lady_portrait.set_allowed_actions(["south", "say password"])

gryffindor_common_room.set_allowed_actions(["north", "south", "east", "west"])

girls_dormitory.set_allowed_actions(["read"])

boys_dormitory.set_allowed_actions(["west"])

room_of_requirements.set_allowed_actions(["north", "south"]) 

lockhart_office.set_allowed_actions(["south", "talk", "east"])

moaning_myrtle_bathroom.set_allowed_actions(["east", "west"])

chamber_of_secrets.set_allowed_actions(["up", "east"])

# ----------------------------
# link rooms
# ----------------------------

great_hall.link_room(forbidden_forest,"south","You step out of the towering doors of the Great Hall and into the cool night air. Ahead looms the edge of the Forbidden Forest.")
forbidden_forest.link_room(great_hall,"north","You push through the last of the trees and step out of the Forbidden Forest. Before you know it, the doors of the Great Hall rise ahead of you once again.")

great_hall.link_room(fat_lady_portrait,"north","You arrive at the portrait of the Fat Lady guarding the Gryffindor Common room.\nShe eyes you suspiciously and says: \n'Password, please?'")
fat_lady_portrait.link_room(great_hall,"south","You leave the Fat Lady Portrait alone and step back into the Great Hall.")

gryffindor_common_room.link_room(great_hall,"south","You exit the Gryffindor Common Room and step back into the Great Hall.")

gryffindor_common_room.link_room(girls_dormitory,"west","You enter girls dormitory.") #find a different message
girls_dormitory.link_room(gryffindor_common_room,"east","You exit the girls dormitory into the gryffindor common room.") #find a different message

gryffindor_common_room.link_room(boys_dormitory,"east","You enter the boys dormitory.") #find a different message
boys_dormitory.link_room(gryffindor_common_room,"west","You exit the boys dormitory into the gryffindor common room.") #find a different message

gryffindor_common_room.link_room(room_of_requirements,"north","You enter the room of requirement.") #find a different message
room_of_requirements.link_room(gryffindor_common_room,"south","You exit the room of requirement and step back into the gryffindor common room.") #find a different message

room_of_requirements.link_room(lockhart_office,"north","You enter Professor Lockhart's Office.") #find a different message
lockhart_office.link_room(room_of_requirements,"south","You exit Professor Lockhart's Office and step back into the room of requirements.")

moaning_myrtle_bathroom.link_room(lockhart_office,"west","You leave moaning Myrtle's bathroom and step back into Professor Lockhart's Office.") #find a different message
lockhart_office.link_room(moaning_myrtle_bathroom,"east","You enter Moaning Myrtle's Bathroom.")

chamber_of_secrets.link_room(moaning_myrtle_bathroom,"up","You go back up to the sinks in Moaning Myrtle's Bathroom.")
moaning_myrtle_bathroom.link_room(chamber_of_secrets,"down","You descend carefully, into the darkness. The air grows cold and heavy as you step into the Chamber Of Secrets itself.")

# ----------------------------
# create items
# ----------------------------

spell_book = Item("Spell Book")
spell_book.set_description("A mysterious spell book filled with powerful spells!")
spell_book.set_read_text("Spell Book: \n\nLumos: Lights up the tip of your wand. Helpful in dark places.\nExpelliarmus: Disarms an opponent by knocking whatever they are holding.\nIncendio: Conjures fire to burn down the surroundings or drive back dangerous creatures.")
great_hall.item = spell_book

tom_riddle_diary = Item("Tom Riddle's Diary")
tom_riddle_diary.set_description("The diary of Tom Riddle which holds the secrets of the castle.") #find a different message
tom_riddle_diary.set_read_text("The chamber yeilds only to the language of serpents... the tongue of Salazar's true heir. Without my words, the fang and the name of the snake's tongue, you will never open its doors.")
girls_dormitory.item = tom_riddle_diary

basalisk_fang = Item("Basalisk Fang")
basalisk_fang.set_description("A poisonous fang of a basilisk snake.") #fixed typo

# ----------------------------
# game loop setup
# ----------------------------

current_room = great_hall
inventory = []
intro_stage = 0
forest_stage = 0
entered_new_room = True
forest_ready = False
pending_entry_message = ""
common_room_stage = 0
girls_dormitory_stage = 0
girls_dormitory_entry_message = 0
room_of_requirements_stage = 0
room_of_requirements_unlocked = False
moaning_myrtle_bathroom_stage = 0
moaning_myrtle_entry_shown = False
chamber_stage = 0

# ----------------------------
# main game loop
# ----------------------------

while True:

    # ------------------------
    # print room info
    # ------------------------

    if entered_new_room:
        if pending_entry_message:
            print(pending_entry_message)
            pending_entry_message = ""

        print("\n" + current_room.get_name())
        print("--------------------")
        print(current_room.get_description())

        # ------------------------
        # gryffindor common room message
        # ------------------------

        if common_room_stage == 0 and current_room == gryffindor_common_room:
            print()
            print("You have entered the Gryffindor Common Room. A warm fire crackles in the hearth, soft armchairs are scattered around, and the wall are lined with tapestries in scarlet and gold. The air feels safe and welcoming.")
            common_room_stage = 1

        # ------------------------
        # girls dormitory one time message
        # ------------------------

        if current_room == girls_dormitory and girls_dormitory_entry_message == 0:
            print()
            print("You carefully step into the girls dormitory. At the foot of one of the bed, half-hidden under the sheets, lies a small, black worn diary.\nThe name 'T.M.Ridde' is engraved faintly on the cover.")
            print()
            print("You have found Tom Riddle's Diary!")
            girls_dormitory_entry_message = 1

        entered_new_room = False

    # ------------------------
    # intro stage message
    # ------------------------

    if intro_stage == 0 and current_room == great_hall:
        print("\nHarry Potter steps forward and explains.\n")
        print("'Ginny's life depends on you. Somewhere deep in the castle Tom Riddle is growing stronger, and only you can stop him. Before you set out, take this spell book. You must read it first to learn the spells inside.'\n")
        print("Find Tom Riddle's Diary and destroy it with the right weapon and save Ginny Weasley. Good luck. I'm counting on you.")
        intro_stage = 1

    print("\nAvailable Actions Words:", ", ".join(current_room.get_actions()))
    command = input("> ").lower()
    print()

    # ------------------------
    # great hall intro lock
    # ------------------------

    if intro_stage == 1:
        if command == "read":
            item = current_room.get_item()
            if item:
                print(item.read())
                intro_stage = 2
                current_room.set_allowed_actions(["store"])
            else:
                print("There's nothing to read.")
        else:
            print("You can't do that.")
        continue

    if intro_stage == 2:
        if command == "store":
            item = current_room.get_item()
            if item:
                print(f"You slip the {item.get_name()} into your leather bag. The weight of its secrets presses against your side.")
                inventory.append(item)
                current_room.set_item(None)
                intro_stage = 3
                current_room.set_allowed_actions(["north", "south"])
            else:
                print("There is nothing to store.")
        else:
            print("You can't do that.")
        continue

    # ------------------------
    # forbidden forest sequence
    # ------------------------

    if current_room == forbidden_forest:
        if command == "north":
            next_room = current_room.move("north")
            if next_room:
                pending_entry_message = current_room.entry_messages.get("north", "")
                current_room = next_room
                entered_new_room = True
                forest_stage = 0
            else:
                print("You can't go that way!")
            continue

        if forest_stage == 0:
            if command == "south":
                print("The trees close in around you. It's too dark to see the path ahead. You can't walk through.")
                forest_stage = 1
                current_room.set_allowed_actions(["lumos", "expelliarmus", "incendio", "north"])
            else:
                print("Invalid command.")
            continue

        if forest_stage == 1:
            if command == "lumos":
                print("Your wand tip glows bright white, lighting the forest floor. You move deeper into the forest.")
                forest_ready = True
                current_room.set_allowed_actions(["north", "south", "lumos", "expelliarmus", "incendio"])
            elif command == "south" and forest_ready:
                print("From the shadows, Draco Malfoy emerges with his wand raised.\n'You'll never make it through me,' he sneers.")
                forest_stage = 2
                forest_ready = False
                current_room.set_allowed_actions(["lumos", "expelliarmus", "incendio", "north"])
            elif command == "expelliarmus":
                print("You flick your wand, but there's no opponent to disarm. The darkness swallows the path. You can't move forward.")
            elif command == "incendio":
                print("Flames burst from your wand, but they die out quickly. The shadows press in. It's too dark to go on.")
            else:
                print("Invalid command.")
            continue

        if forest_stage == 2:
            if command == "expelliarmus":
                print("Draco's wand flies from his hand. He curses under his breath and runs back into the forest. You keep moving forward.")
                forest_stage = 2.5
                current_room.set_allowed_actions(["north", "south"])
            elif command == "lumos":
                print("Lights burst from your wand, but Draco only laughs.\n'Pathetic,' he sneers before casting a curse. Game Over.")
                break
            elif command == "incendio":
                print("Fire erupts from your wand. Draco counters easily, shouting 'You'll pay for that!' Everything goes black. Game Over.")
                break
            else:
                print("Invalid command.")
            continue

        if forest_stage == 2.5:
            if command == "south":
                print("Eight enormous legs step out from the darkness.\n'I do not have the girl… but my children are hungry,' Aragog hisses.")
                forest_stage = 3
                current_room.set_allowed_actions(["north", "lumos", "expelliarmus", "incendio"])
            else:
                print("Invalid command.")
            continue

        if forest_stage == 3:
            if command == "incendio":
                print("Flames roar from your wand, driving back the swarm. Aragog retreats into the shadows.\n'Your reward for defeating me… the Gryffindor Common Room Password is Wattlebird.'\nWith that, the great spider retreats into the shadows.")
                forest_stage = 4
                current_room.set_allowed_actions(["north"])
            elif command == "lumos":
                print("Your wand glows faintly, but Aragog's children only screech louder. They overwhelm you in seconds. Game Over.")
                break
            elif command == "expelliarmus":
                print("The red jet of light hits Aragog, but he has no wand to lose. His children swarm over you. Game Over.")
                break
            else:
                print("Invalid command.")
            continue

        if forest_stage == 4:
            if command == "north":
                print("You push through the last of the trees and step out of the Forbidden Forest.\nBefore you know it, the doors of the Great Hall rise ahead of you once again.")
                current_room = great_hall
                forest_stage = 0
                entered_new_room = True
                current_room.set_allowed_actions(["north", "south"])
            else:
                print("Invalid command.")
            continue

    # ------------------------
    # fat lady portrait password
    # ------------------------

    if current_room == fat_lady_portrait:
        command = command.strip().lower()

        entered_password = None
        # if command.startswith("say "):
        #     entered_password = command.split(maxsplit=1)[1].strip().lower()
        if command == "wattlebird":
            entered_password = "wattlebird"

        if entered_password:
            print("\nThe Fat Lady beams.\n'Correct! You may enter.'")
            current_room = gryffindor_common_room
            entered_new_room = True
            continue

        elif command == "south":
            next_room = current_room.move("south")
            if next_room:
                current_room = next_room
                entered_new_room = True
                print(current_room.entry_messages.get("south", ""))
            else:
                print("You can't go that way!")
            continue

        else:
            print("Invalid command.")
            continue

    # ------------------------
    # girls dormitory sequence
    # ------------------------

    if current_room == girls_dormitory:
        if girls_dormitory_stage == 0:
            if command == "read":
                item = current_room.get_item()
                if item:
                    print(item.read())
                    girls_dormitory_stage = 1
                    current_room.set_allowed_actions(["store", "east"])
                else:
                    print("There's nothing to read here.")
            else:
                print("You can't do that.")
            continue

        elif girls_dormitory_stage == 1:
            if command == "store":
                item = current_room.get_item()
                if item:
                    print(f"You slip the {item.get_name()} into your leather bag. The weight of its secrets presses against your side.")
                    inventory.append(item)
                    current_room.set_item(None)
                else:
                    print("There is nothing to store here.")
            elif command == "east":
                next_room = current_room.move("east")
                if next_room:
                    pending_entry_message = current_room.entry_messages.get("east", "")
                    current_room = next_room
                    entered_new_room = True
                    if pending_entry_message:
                        print(pending_entry_message)
                        pending_entry_message = ""
                else:
                    print("You can't go that way.")
            else:
                print("Invalid command.")
            continue

    # ------------------------
    # room of requirements sequence
    # ------------------------


    if current_room == room_of_requirements:
        if room_of_requirements_stage == 0:
            if command == "north":
                print("The room stretches deeper, revealing three choices:\n\n- A cabinet standing tall.\n- A random scattered pile.\n- A silent chest.\n\nOne of these may hold something vital for your journey.")
                room_of_requirements_stage = 1
                current_room.set_allowed_actions(["search cabinet", "search pile", "search chest", "south"])
            elif command == "south":
                next_room = current_room.move("south")
                if next_room:
                    pending_entry_message = current_room.entry_messages.get("south", "")
                    current_room = next_room
                    entered_new_room = True
                else:
                    print("You can't go that way.")
            else:
                print("Invalid command.")
            continue

        elif room_of_requirements_stage == 1:
            if command == "search cabinet":
                print("You open a dusty cabinet filled with broken cauldrons and chipped goblets.\nDead-End.")
            elif command == "search pile":
                print("You sift through a huge pile of books, parchments and a cracked broomstick.\nDead-End.")
            elif command == "search chest":
                print("You pry open an old wooden chest. Inside, wrapped in a tattered cloth is a long deadly basilisk fang.\nBingo.")
                room_of_requirements_stage = 2
                current_room.set_allowed_actions(["store", "north", "south"])
            elif command == "south":
                next_room = current_room.move("south")
                if next_room:
                    current_room = next_room
                    entered_new_room = True
                    room_of_requirements_stage = 0
                    current_room.set_allowed_actions(["north", "south"])
                else:
                    print("You can't go that way!")
            else:
                print("Invalid command.")
            continue


        elif room_of_requirements_stage == 2:
            if command == "store":
                if basalisk_fang not in inventory:
                    print("You carefully place the venomous fang into your leather side bag. Its deadly aura seems to pulse even through the worn leather.")
                    inventory.append(basalisk_fang)
                else:
                    print("You already stored the basilisk fang.")
                current_room.set_allowed_actions(["north", "south"])
            elif command == "north":
                print("The room shifts once again, its walls melting into new shapes.\nBefore you, a hidden exit has revealed itself.")
                room_of_requirements_stage = 3
                current_room.set_allowed_actions(["north", "south"])
            elif command == "south":
                print("You step back toward the entrance of the room.")
                current_room.set_allowed_actions(["north", "south"])
            else:
                print("Invalid command.")
            continue

        elif room_of_requirements_stage == 3:
            if command == "north":
                print("You enter Professor Lockhart's Office.")
                next_room = current_room.move("north")
                if next_room:
                    current_room = next_room
                    entered_new_room = True
                    room_of_requirements_stage = 0
            elif command == "south":
                print("You return to the area with the chest.")
                room_of_requirements_stage = 2
                current_room.set_allowed_actions(["north", "south"])
            else:
                print("Invalid command.")
            continue

    # ------------------------
    # professor lockhart's office
    # ------------------------

    if current_room == lockhart_office:
        if command == "talk":
            print("'Professor, do you know anything about the Chamber of Secrets?'")
            print()
            print("Lockhart waves his hand dismissively and says,'Oh, everyone know that the Chamber of Secrets is a myth!'\n'But I did hear once... something about needing to hiss like a snake to get in.'\n'Ridiculous, of course - imagine me slithering about in Parseltongue! Ha Ha! Absurd!'")
        elif command == "south":
            next_room = current_room.move("south")
            if next_room:
                pending_entry_message = current_room.entry_messages.get("south", "")
                current_room = next_room
                entered_new_room = True
            else:
                print("You can't go that way!")

        elif command == "east":
            next_room = current_room.move("east")
            if next_room:
                pending_entry_message = current_room.entry_messages.get("east", "")
                current_room = next_room
                entered_new_room = True
            else:
                print("You can't go that way!")
        else:
            print("Invalid command.")
        continue
    
    # ------------------------
    # moaning myrtle bathroom sequence
    # ------------------------

    if current_room == moaning_myrtle_bathroom:
        if entered_new_room and not moaning_myrtle_entry_shown:
            print("\nLockhart bursts in: \"Ah-ha! You think I don't know what you're up to? You're trying to save poor little Ginny, aren't you? Well, you'll need my expertise! Best-selling author, Order of Merlin, Third Class… You'd never survive without me. I shall accompany you — for your own safety, of course.\"")
            moaning_myrtle_entry_shown = True

        if moaning_myrtle_bathroom_stage == 0:
            current_room.set_allowed_actions(["east", "west"])
            if command == "east":
                print("You creep deeper into the bathroom; the damp air thickens around you. Suddenly, your eyes catch a strange sight: a porcelain sink with a snake engraved on the faucet. Its eyes seem to glint as if alive. The water doesn't run — some magic must be at work here.")
                moaning_myrtle_bathroom_stage = 1
                current_room.set_allowed_actions(["west", "say password"])
            elif command == "west":
                next_room = current_room.move("west")
                if next_room:
                    pending_entry_message = current_room.entry_messages.get("west", "")
                    current_room = next_room
                    entered_new_room = True
                else:
                    print("You can't go that way!")
            else:
                print("Invalid command.")
            continue

        elif moaning_myrtle_bathroom_stage == 1:
            if command == "west":
                print("You step back to the start of the bathroom.")
                moaning_myrtle_bathroom_stage = 0
                current_room.set_allowed_actions(["east", "west"])
            elif command in ("parseltongue", "say parseltongue", "speak parseltongue"):
                print("The snake engraved on the faucet hisses softly, and all the sinks open wide and lift upwards, revealing a peculiar tunnel.")
                moaning_myrtle_bathroom_stage = 2
                current_room.set_allowed_actions(["down", "west"])
            else:
                print("The sink remains stubbornly closed.")
                print()
                print("Lockhart interrupts: 'Clearly, you're no great hero like me! If I were speaking Parseltongue — why, it would have opened straight away.'")
            continue

        elif moaning_myrtle_bathroom_stage == 2:
            if command == "west":
                print("You step back to the start of the bathroom.")
                moaning_myrtle_bathroom_stage = 0
                current_room.set_allowed_actions(["east", "west"])
            elif command == "down":
                next_room = current_room.move("down")
                if next_room:
                    pending_entry_message = current_room.entry_messages.get("down", "")
                    current_room = next_room
                    entered_new_room = True
                else:
                    print("You can't go that way!")
            else:
                print("Invalid command.")
            continue
    # ------------------------
    # Chamber of Secrets sequence
    # ------------------------

    if current_room == chamber_of_secrets:
        if chamber_stage == 0:
            current_room.set_allowed_actions(["up", "east"])
            if command == "up":
                next_room = current_room.move("up")
                if next_room:
                    pending_entry_message = current_room.entry_messages.get("up", "")
                    current_room = next_room
                    entered_new_room = True
                else:
                    print("You can't go that way.")
            elif command == "east":
                print("The chamber stretches before you, vast and echoing, lined with towering snake statues.\nAt the far end, a small figure lies motionless on the cold marble floor.\nStanding nearby is a tall, shadowed figure watching in silence.")
                chamber_stage = 1
                current_room.set_allowed_actions(["east", "west"])
            else:
                print("Invalid command.")
            continue

        elif chamber_stage == 1:
            if command == "west":
                print("You return to the front of the chamber.")
                chamber_stage = 0
                current_room.set_allowed_actions(["up", "east"])
            elif command == "east":
                print("You step closer.\nThe girl lying on the cold marble floor is Ginny Weasley. Her face is pale, her chest barely rising.\nNo matter how you call her, she does not stir.\nThe tall figure nearby watches silently, his features shadowed and unfamiliar.")
                chamber_stage = 2
                current_room.set_allowed_actions(["west", "talk"])
            else:
                print("Invalid command.")
            continue

        elif chamber_stage == 2:
            if command == "west":
                print("You step back toward the front of the chamber.")
                chamber_stage = 1
                current_room.set_allowed_actions(["east", "west"])
            elif command == "talk":
                print("'Who are you, and why is Ginny not waking up?'")
                print()
                print("The figure smiles faintly.\n'My name is Tom Marvolo Riddle… though I believe you would know me as another.\nI am Lord Voldemort.'")
                print("His voice echoes through the chamber as he glances at the unconscious girl.\n'She will not wake. For months, she has poured her soul into this diary, into me. Her life ebbs away, and with every breath she loses, I grow stronger.'")
                print("\nA surge of anger and determination courses through your body.\nGinny lies helpless, and the shadowy figure looms before you.\nYou must act.")
                chamber_stage = 3
                current_room.set_allowed_actions(["lumos", "expelliarmus", "incendio", "stab"])
            else:
                print("Invalid command.")
            continue

        elif chamber_stage == 3:
            if command == "lumos":
                print("You cast Lumos, and a sudden flash of light blinds you briefly. The tall figure laughs softly, and in a heartbeat, everything fades to darkness.\nYour attempt has failed. Game Over.")
                game_over = True
                break
            elif command == "expelliarmus":
                print("Your wand shoots out a jet of energy, but it strikes harmlessly. The figure steps forward effortlessly, and your strength drains away.\nYou have failed. Game Over.")
                game_over = True
                break
            elif command == "incendio":
                print("Flames erupt from your wand, scorching the marble around you. The figure barely flinches, and the fire dies without harm.\nYour effort ends in vain. Game Over.")
                game_over = True
                break
            elif command == "stab":
                diary = any(i.get_name() == "Tom Riddle's Diary" for i in inventory)
                fang = any(i.get_name() == "Basalisk Fang" for i in inventory)
                if diary and fang:
                    print("You drive the basilisk fang into the diary with all your strength.\nA piercing scream fills the chamber, echoing off the stone walls.\nThe tall figure collapses — lifeless. Ginny gasps awake, safe at last.\nYou have triumphed!")
                    current_room = great_hall
                    entered_new_room= True
                    chamber_stage = 5
                    print("\nYou have been teleported to the Great Hall.")
                    print("Harry steps forward, a proud smile on his face.\n'You did it! You saved Ginny and destroyed Tom Riddle and his diary. That took incredible courage.\n100 points to Gryffindor.'")
                    print("\nGinny, still shaky but smiling, looks at you gratefully.\n'Thank you… I thought I'd die in there.'")
                    print("\nLockhart puffs out his chest and strikes a heroic pose.\n'Yes, well… I suppose we made quite the team. Couldn't have done it without me, of course.'")
                    print("\nThe danger has passed. Ginny is safe, the diary is destroyed and the school saved. You've completed your adventure.")
                elif fang and not diary:
                    print("You thrust the fang into the air, blindly… but there is no diary to pierce.\nNothing happens. Maybe the object you need to strike is missing.\nYour attempt has failed. Game Over.")
                    game_over = True
                    break
                elif diary and not fang:
                    print("You drive the dagger into the diary… but it slips harmlessly through the fingers.\nThe diary seems untouched. Perhaps a sharper, deadlier tool is needed.\nYou have failed. Game Over.")
                    game_over = True
                    break
                else:
                    print("You lunge forward, but you hold a simple dagger… and there is no diary to strike.\nThe attempt collapses into futility.\nYour attempt has failed. Game Over.")
                    game_over = True
                    break
            else:
                print("Invalid command.")
            continue

    # ------------------------
    # general movement
    # ------------------------

    if command in ["north", "south", "east", "west"]:
        next_room = current_room.move(command)
        if next_room:
            pending_entry_message = current_room.entry_messages.get(command, "")
            current_room = next_room
            entered_new_room = True
            forest_stage = 0 if current_room != forbidden_forest else forest_stage
        else:
            print("You can't go that way!")
        continue

    # ------------------------
    # read command
    # ------------------------

    elif command.startswith("read"):
        item = current_room.get_item()
        if item:
            print(item.read())
        else:
            print("There's nothing to read here.")
        continue

    # ------------------------
    # store command
    # ------------------------

    elif command == "store":
        item = current_room.get_item()
        if item:
            print(f"You slip the {item.get_name()} into your leather bag.")
            inventory.append(item)
            current_room.set_item(None)
        else:
            print("There is nothing to store here.")
        continue

    # ------------------------
    # invalid command
    # ------------------------
    
    else:
        print("Invalid command.")