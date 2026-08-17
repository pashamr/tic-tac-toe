import random as rand
import tkinter as tk

def newGame():
    global player, humanSymbol, aiSymbol

    for row in range(3):
        for cols in range(3):
            buttons[row][cols].config(text="", state="normal", bg="#3b3b3b", fg="white")

    humanSymbol = rand.choice(players)
    aiSymbol = "X" if humanSymbol =="O" else "O"

    player = rand.choice(players)
    label.config(text=player + "'s Turn", fg="white")

    if player == aiSymbol :
        window.after(800, AIMove)

def endTurnCheck():
    global player
    winner, combination = checkWinner()

    if winner:
        label.config(text=winner + " Wins!", foreground="#00cd00")
        highlightWinningCells(combination)
        disableBoard()
        return
    
    tie = checkTie()
        
    if tie:
        label.config(text="Draw", foreground="red")
        disableBoard()
        return
    
    if player == "X" :
        player = "O"
    else :
        player = "X"
    
    label.config(text=player + "'s Turn")


def findWinningMove(symbol):
    global player
    emptyCells = []

    for row in range(3):
        for cols in range(3):
            if buttons[row][cols]["text"] == "" :
                emptyCells.append((row, cols))

    for (row,cols) in emptyCells:
        buttons[row][cols].config(text=symbol)
        winner, _ = checkWinner()
        buttons[row][cols].config(text="")

        if winner == symbol:
            return (row, cols)

    return None

def nextTurn(row, cols):
    global player, aiSymbol
    if buttons[row][cols]["text"] == "":
        buttons[row][cols].config(text=player)
        endTurnCheck()

        if player == aiSymbol:
            window.after(800,AIMove)

def AIMove():
    global player
    move = findWinningMove(aiSymbol)

    if move is None:
        move = findWinningMove(humanSymbol)

    if move is None:
        emptyCells = []
        
        for row in range(3):
            for cols in range(3):
                if buttons[row][cols]["text"] == "" :
                    emptyCells.append((row, cols))

        move = rand.choice(emptyCells)

    row, cols = move
    buttons[row][cols].config(text=player)
    endTurnCheck()



def highlightWinningCells(combination):
    for (row, cols) in combination:
        buttons[row][cols].config(bg="#00cd00", fg="#00cd00")

def disableBoard():
    for row in range(3):
        for cols in range(3):
            buttons[row][cols].config(state="disabled")

def checkTie():
    for row in range(3):
        for cols in range(3):
            if buttons[row][cols]["text"] == "":
                return False
    return True

def checkWinner():
    winCombinations = [
        # rows
        [(0,0), (0,1), (0,2)],
        [(1,0), (1,1), (1,2)],
        [(2,0), (2,1), (2,2)],
        # columns
        [(0,0), (1,0), (2,0)],
        [(0,1), (1,1), (2,1)],
        [(0,2), (1,2), (2,2)],
        # diagonals
        [(0,0), (1,1), (2,2)],
        [(0,2), (1,1), (2,0)],
    ]

    for combination in winCombinations:

        a,b,c = combination
        valueA = buttons[a[0]][a[1]]["text"]
        valueB = buttons[b[0]][b[1]]["text"]
        valueC = buttons[c[0]][c[1]]["text"]

        if valueA != "" and valueA == valueB == valueC:
            return valueA, combination
        
    return None, None

def main():
    global player, players, buttons, window, label, resetButton, frame

    #Game setup
    players = ["X", "O"]
    player = rand.choice(players)
    buttons = [[0,0,0],
            [0,0,0],
            [0,0,0]]

    #Window setup
    window = tk.Tk()
    window.config(bg="#3b3b3b")
    window.title("Tic Tac Toe")
    label = tk.Label(text=player +"'s turn", font=("Consolas", 20), bg="#3b3b3b", fg="white")
    label.grid(row=0,column=0,columnspan=3,sticky="we")

    resetButton = tk.Button(text="RESTART", font=("Consolas", 20), bg="#3b3b3b",fg= "white", command=newGame)
    resetButton.grid(row=4, column=0, columnspan=3, sticky="we")

    frame = tk.Frame(window,bg="#3b3b3b")
    frame.grid(row=1, column=0, columnspan=3)

    for row in range(3):
        for cols in range(3):
            buttons[row][cols] = tk.Button(frame, text="", font=("Consolas", 50, "bold"),width= 5, height= 1, bg="#3b3b3b",fg="white", command=lambda row=row, cols=cols: nextTurn(row,cols))
            buttons[row][cols].grid(row=row+1, column=cols)

    newGame()
    window.mainloop()

if __name__ == "__main__":
    main()


