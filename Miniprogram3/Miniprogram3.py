'''Workproject:
1.input form user(rock, paper, scissor)
2.computer choise(Computer will choose will be randomly not conditionally)
3.Result print

Case:
A.Rock
Rock-Rock=Tie
Rock-Paper=Paper Win
Rock-Scissor=Rock Win

B.Paper
Paper-Paper=Tie
Paper-Rock=Paper Win
Paper-Scissor=Scissor Win

C.Scissor
Scissor-Scissor=Tie
Scissor-Rock=Rock Win
Scissor-Paper=Scissor Win'''

import random
item_list=["Rock","Paper","Scissor"]

User_choise=input("Enter Your Move = Rock, Paper, Scissor:")
Comp_choise= random.choice(item_list)

print(f"User choise:{User_choise}, Computer choise:{Comp_choise}")

if User_choise == Comp_choise:
    print("Both Choise Same:Match Tie")

elif User_choise == "Rock":
    if Comp_choise == "Paper":
        print("Paper Cover Rock: Computer Winner")
    else:
        print("Rock Smashes Scissor: You Winner")

elif User_choise == "Paper":
    if Comp_choise == "Scissor":
        print("Scissor Cuts Paper: Computer Winner")
    else:
        print("Paper Covers Rock:You Winner")

elif User_choise == "Scissor":
    if Comp_choise == "Paper":
        print("Scissor Cuts Papee: You Winner")
    else:
        print("Rock Smashes Scissor: Computer Winner")

    





















