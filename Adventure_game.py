# Text-Based Adventure Game
# This game involves multiple choices with different branches and consequences.
# The game has three levels of choices and handles multiple possible responses.

def start_game():
    print("You find yourself standing in front of an ancient, mysterious castle.")
    print("The air is thick with mist, and you can hear strange sounds from within.")
    print("What will you do?")
    
    choice1 = input("CHOOSE: ENTER the castle / LEAVE the castle: ").upper()
    
    if choice1 == "ENTER":
        print("You bravely enter the castle. The door creaks loudly as it closes behind you.")
        print("You stand in a large foyer, with three doors ahead.")
        print("Which door will you choose?")
        
        choice2 = input("CHOOSE: LEFT door / CENTER door / RIGHT door: ").upper()
        
        if choice2 == "LEFT":
            print("You open the left door and find a dark, damp hallway.")
            print("At the end of the hallway, there is a flickering light. Do you approach it?")
            
            choice3 = input("CHOOSE: APPROACH the light / IGNORE the light: ").upper()
            
            if choice3 == "APPROACH":
                print("As you approach, a ghostly figure emerges from the light. It offers you a choice: a treasure or your life.")
                print("What do you choose?")
                
                choice4 = input("CHOOSE: TAKE the treasure / CHOOSE your life: ").upper()
                
                if choice4 == "TAKE":
                    print("You reach out for the treasure, but it vanishes in a puff of smoke. The ghost laughs and fades away, leaving you alone in the dark.")
                    print("You feel the weight of your choice. The game ends here.")
                elif choice4 == "CHOOSE your life":
                    print("You wisely choose your life, and the ghost smiles. You safely make your way back to the foyer.")
                    print("You have survived, but not gained any treasure. The game ends here.")
                else:
                    print("Invalid choice. Please choose again.")
            
            elif choice3 == "IGNORE":
                print("You ignore the light and walk back to the foyer. It seems the hallway leads nowhere.")
                print("The game ends here.")
            else:
                print("Invalid choice. Please choose again.")
        
        elif choice2 == "CENTER":
            print("You open the center door and step into a room filled with ancient books and scrolls.")
            print("On the far side of the room, there is a pedestal with a glowing object on it.")
            print("Do you investigate the object?")
            
            choice3 = input("CHOOSE: INVESTIGATE the object / LEAVE the room: ").upper()
            
            if choice3 == "INVESTIGATE":
                print("As you approach the pedestal, the glowing object starts to pulse.")
                print("Suddenly, a magical force surrounds you, and you feel a rush of power.")
                print("The object has granted you a new power!")
                print("You can now leave the castle with newfound strength. The game ends here.")
            
            elif choice3 == "LEAVE":
                print("You decide not to risk investigating the object and leave the room.")
                print("The door shuts behind you, and you find yourself back at the foyer.")
                print("The game ends here.")
            else:
                print("Invalid choice. Please choose again.")
        
        elif choice2 == "RIGHT":
            print("You open the right door to find a trap set with sharp spikes.")
            print("The floor beneath you starts to sink! Do you try to escape?")
            
            choice3 = input("CHOOSE: ESCAPE the trap / REMAIN still: ").upper()
            
            if choice3 == "ESCAPE":
                print("You leap to the side, narrowly avoiding the spikes.")
                print("You find a secret passage that leads to the outside world. You are free!")
                print("The game ends here.")
            
            elif choice3 == "REMAIN still":
                print("You freeze, but the trap continues to lower. Sadly, it's too late. You are caught.")
                print("The game ends here.")
            else:
                print("Invalid choice. Please choose again.")
        
        else:
            print("Invalid choice. Please choose again.")
    
    elif choice1 == "LEAVE":
        print("You decide to leave the castle. As you turn to walk away, you feel a sense of relief, but also a nagging curiosity about what lies inside.")
        print("The game ends here.")
    
    else:
        print("Invalid choice. Please choose again.")

# Start the game
start_game()
