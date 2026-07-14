import random
options = ["ROCK", "PAPER", "SCISSOR"]
player = None
c_score = 0
p_score = 0
p_total = 0
c_total = 0
is_running = True
print("--------ROCK-PAPER-SCISSOR--------")

while is_running:
    computer = random.choice(options)
    player = input("Choose one(ROCK-PAPER-SCISSOR(press E to EXIT)): ").upper()
    print(f"Player chose {player}")
    print(f"Computer chose {computer}")

    if (computer == "ROCK" and player == "PAPER") or (computer == "PAPER" and player == "SCISSOR") or (
            computer == "SCISSOR" and player == "ROCK"):
        print("You win!")
        p_score += 1

    elif (computer == "PAPER" and player == "ROCK") or (computer == "SCISSOR" and player == "PAPER") or (
            computer == "ROCK" and player == "SCISSOR"):
        print("Computer wins!")
        c_score += 1

    elif player == "E":
        break
    else:
        print("It's a tie!")

print("------------RESULT------------")
c_total = c_score
p_total = p_score

print(f"COMPUTER TOTAL: {c_total}")
print(f"PLAYER TOTAL:   {p_total}")

print("----------WINNER----------")
if c_total > p_total:
    print("COMPUTER")
else :
    print("PLAYER")
