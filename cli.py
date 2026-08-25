# Tic Tac Toe Game - CLI Version

def print_board(board):
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("\n")

def check_winner(board, player):
    win_positions = [
        [0,1,2], [3,4,5], [6,7,8],  # Rows
        [0,3,6], [1,4,7], [2,5,8],  # Columns
        [0,4,8], [2,4,6]            # Diagonals
    ]

    for pos in win_positions:
        if board[pos[0]] == board[pos[1]] == board[pos[2]] == player:
            return True
    return False

def main():
    board = [" " for _ in range(9)]
    player = "X"
    
    print("Welcome to Tic-Tac-Toe!")
    
    for turn in range(9):
        print_board(board)
        
        while True:
            try:
                move = int(input(f"Player {player}, enter position (1-9): ")) - 1
                if 0 <= move <= 8 and board[move] == " ":
                    break
                else:
                    print("Invalid move. Position is already taken or out of range.")
            except ValueError:
                print("Please enter a valid number between 1 and 9.")
                
        board[move] = player

        if check_winner(board, player):
            print_board(board)
            print(f"Player {player} wins!")
            return

        player = "O" if player == "X" else "X"
        
    print_board(board)
    print("It's a Draw!")

if __name__ == "__main__":
    main()
