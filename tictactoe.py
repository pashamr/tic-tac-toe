import random as rand
import tkinter as tk

def newGame():
    global player

    for row in range(3):
        for cols in range(3):
            buttons[row][cols].config(text="", state="normal")

    player = rand.choice(players)
    label.config(text=player + "'s Turn", fg="white")

def nextTurn(row, cols):
    global player 
    if buttons[row][cols]["text"] == "":
        buttons[row][cols].config(text=player)

        winner = checkWinner()
        if winner:
            label.config(text=winner + " Wins!", foreground="green")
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
            return valueA
        
    return None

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
label.pack(side="top")

resetButton = tk.Button(text="RESTART", font=("Consolas", 20), bg="#3b3b3b",fg= "white", command=newGame)
resetButton.pack(side="bottom")

frame = tk.Frame(window,bg="#3b3b3b")
frame.pack()

for row in range(3):
    for cols in range(3):
        buttons[row][cols] = tk.Button(frame, text="", font=("Consolas", 60, "bold"),width= 5, height= 1, command=lambda row=row, cols=cols: nextTurn(row,cols))
        buttons[row][cols].grid(row=row, column=cols)

window.mainloop()
