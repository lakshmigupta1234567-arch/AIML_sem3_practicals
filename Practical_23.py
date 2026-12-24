# Practical 23: Tic-Tac-Toe

board = [" " for i in range(9)]

def display():
    print()
    for i in range(0, 9, 3):
        print("|".join(board[i:i+3]))
        if i < 6:
            print("-----")

def check_winner(player):
    win = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for combination in win:
        if all(board[i] == player for i in combination):
            return True

    return False

while True:
    display()

    move = int(input("Enter position (1-9): ")) - 1

    if move < 0 or move > 8 or board[move] != " ":
        print("Invalid move!")
        continue

    board[move] = "X"

    if check_winner("X"):
        display()
        print("You Win!")
        break

    if " " not in board:
        display()
        print("Match Draw!")
        break

    # AI move
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            break

    if check_winner("O"):
        display()
        print("AI Wins!")
        break

    if " " not in board:
        display()
        print("Match Draw!")
        break