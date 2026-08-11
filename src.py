import random as rand
import tkinter as tk

def newGame():
    pass

def nextTurn():
    pass



#Game setup
players = ["X", "O"]
player = rand.choice(players)
buttons = [[0,0,0],
           [0,0,0],
           [0,0,0]]


#Window setup
window = tk.Tk()
window.title("Tic Tac Toe")
label = tk.Label(text=player +"'s turn", font=("Arial", 20))
label.pack(side="top")

resetButton = tk.Button(text="restart", font=("Arial", 20), command=newGame)

frame = tk.Frame(window)
frame.pack()

for row in range(3):
    for cols in range(3):
        buttons[row][cols] = tk.Button(frame, text="", font=("Arial", 20), width=5, height=2, command=lambda row=row, column=cols: nextTurn(row,cols))
        buttons[row][cols].grid(row=row, column=cols)

window.mainloop()
