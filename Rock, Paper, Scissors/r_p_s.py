import random
## Define possible choices
choices = ['rock', 'paper', 'scissors']
computer = random.choice(choices)

player = False
cpu_score = 0
player_score = 0

while True:
    player = input ("Rock, Paper, Scissors?").lower()
    ## Conditions for Rock Paper Scissors game
    if player == computer:
        print("Tie! Both chose", player)
    elif player == 'rock':
        if computer == 'paper':
            print("You lose!", computer, "covers", player)
            cpu_score += 1
        else:
            print("You win!", player, "smashes", computer)
            player_score += 1
    elif player == 'paper':
        if computer == 'scissors':
            print("You lose!", computer, "cuts", player)
            cpu_score += 1
        else:
            print("You win!", player, "covers", computer)
            player_score += 1
    elif player == 'scissors':
        if computer == 'rock':
            print("You lose!", computer, "smashes", player)
            cpu_score += 1
        else:
            print("You win!", player, "cuts", computer)
            player_score += 1
    elif player=='end':
        print("Final Scores:")
        print("Player:", player_score)
        print("Computer:", cpu_score)
        break
