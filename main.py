import random


#print board
def print_board(board):
    print("\n")
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print("\n")

# check winner

def check_winner(board, player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for condition in win_conditions:
        if all(board[i] == player for i in condition):
            return True
        return False

#check draw
def is_draw(board):
    return " " not in board

#Minimax algorithm
def minimax(board, is_maximizing):
    if check_winner(board, "X"):
        return -1
    if check_winner(board, "O"):
        return 1
    if is_draw(board):
        return 0

    if is_maximizing:
        best_score = -100
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, False)
                board[i] = " "
                best_score = max(best_score, score)
        return best_score
    else:
        best_score = 100
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, True)
                board[i] = " "
                best_score = min(best_score, score)
                return best_score

#AI move
def ai_move(board):
    best_score = -100
    best_move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score =  minimax(board, False)
            board[i] = ""

            if score > best_score:
                best_score = score
                best_move = i

    return best_move

# play game
def play_game():
    board = [" "] * 9

    print("Welcome to Tic Tac Toe !")
    print("Positions:")
    print("0 | 1 | 2")
    print("3 | 4 | 5")
    print("6 | 7 | 8")

    while True:
        print_board(board)

#player turn
        try:
            move = int(input("Enter position (0-8):"))

        except:
            print("Enter a number!")
            continue

        if move < 0 or move > 8 or board[move] != " ":
                print("Invalid move!Try again!")
                continue

        board[move] = "X"

        if check_winner(board, "X"):
                print_board(board)
                print("You won!")
                break

        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            break

#AI Turn

        print("AI is thinking....")
        move = ai_move(board)
        board[move] = "O"

        if check_winner(board, "O"):
            print_board(board)
            print("AI wins !")
            break

        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            break

while True:
    play_game()
    again = input("Do you want to play again? (y/n):").lower()
    if again != "y":
        print("Thank you for playing!")
        break




