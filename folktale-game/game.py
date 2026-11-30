roomrn = "startingroom"
mathroomq = False 
wordroomq = False 
coins = 0 
gamerunning = True


print("WELCOME TO MY TEXT GAME!")
print("-You need to collect 2 coin to Escape")


while gamerunning:

    if roomrn == "startingroom":
     print("Your are standing in small room")
     print(" In your right there is HEAVY WINNING door")
     print(" To your left there is big room")



     choice = input("Where do you wanna go? (right/left); ").lower()

     if choice == "right":
            if coins >= 2:
                roomrn = "winningroom"
            else:
                print("The door is locked! You need 2 coins.")
     elif choice == "left":
            roomrn = "bigroom"
     else:
         print("Write left/right")

    elif roomrn == "winningroom":
        print("CONGRATSSSS YOU HAVE ESCAPEDDDD")
        gamerunning = False

    elif roomrn == "bigroom":
        print("You are standing in a big room")
        print("right in front of you there are two room")
        print("Right door lead to wordroom")
        print("left door leads to mathroom")
        print("or u can go back to startingroom")
        choices = input("where would you go? (left/right/back);" ).lower()

        if choices == "left":
            roomrn = "mathroom"
        elif choices == "right":
            roomrn = "wordroom"
        elif choices == "back":
            roomrn = "startingroom"
        else:
            print("chose between left/right")
    elif roomrn == "mathroom":
        print("MATHROOM")
        if mathroomq:
            print("You already took the coin trying to take another from same room? dont be greedy haha")
        else:
            print("here goes your question")
            print("what is √-1")
            answer = input("Your answer: ").lower()
            if answer == "i" or answer == "imaginary number":
                print("you got it right")
                coins += 1
                print (f" coins: {coins}")
                mathroomq = True
            else:
                print("too bad study sum math")
        print ("You walked right back into big room") 
        roomrn = "bigroom"
    elif roomrn == "wordroom":
        if wordroomq:
          print("your already completed ts bruda")
        else:
            print("here goes your question:")
            print("Letters are craved into the wall : N-O-H-T-Y-P")
            print("unscramble these and make a new word")
            answers = input("your answer is :").lower()
            if answers == "python":
                print(" you got it right")
                coins += 1 
                print(f"coins: {coins}")
                wordroomq = True
            else:
                print("better luck next time")
            print("you are back to big room")
            roomrn = "bigroom"







