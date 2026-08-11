def main():
    # 1. Wanna play against AI or player?
    startGame()
    board = create_board()
    render(board)
    print(board)
    # 2. Create the board

def create_board():
    return [" "] * 9

def startGame():
    print("\nPick opponent: ")
    print("a. Player")
    print("b. Bot")
    choice = input("Select a or b: ")
    return choice

main()


