print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
choice1 = input("We are at cross road, Where do you want to go? Type Left Or Right :")
if choice1 == "Left":
    choice2=input("you have come to lake. There is island middile of the lake. Type wait for boat or type swim to swim across.")
    if choice2 == "Wait":
       choice3= print("you are arrived island unharmed, there is a house with three doors which has 3 colors one red two yellow three blue. which color do you choose? ")
       if choice3 == "Red":
           print("Burned by fire.Game Over.")
       elif choice3 == "Yellow":
           print("You Win!")
       elif choice3 == "Blue":
           print("Eaten by beasts.Game Over.")
       else :
           print("you choose the door that doesn't exist.Game over!")
    else:
        print("Attacked by trout.Game Over..")
else :
    print("Fall into a hole. Game Over.Wait")

