import tkinter as tk
from tkinter import messagebox, simpledialog
import random
import sqlite3

#Database
conn = sqlite3.connect("tictactoe_scores.db")
cursor = conn.cursor()

#Game Mode
game_mode= simpledialog.askstring(
    "Game Mode",
    "Enter mode: \n1 = Player vs Player \n2 = Player vs Computer"
)

if game_mode == "2":
    mode= "computer"
else:
    mode = "Player"

# main window
root = tk.Tk()
root.title(f"Advanced Tic Tac Toe - {mode.capitalize()} Mode" )
root.geometry("450x550")
root.config(bg="#f0f0f0")


#Ask player names
player_x = simpledialog.askstring("Player Name", "Enter player X Name:") or "Player X"

if mode=="Player":
    player_o = simpledialog.askstring("Player Name", "Enter player O Name:") or "Player O"
else:
    player_o = "Computer"

#Game variables
current_player = "X"
board = [""]*9
buttons=[]

#scoreboard
score_x = 0
score_o = 0
draw_score = 0

#score label
score_label = tk.Label(
    root,
    text="",
    font=("Arial",14,"bold"),
    bg="#f0f0f0"
)
score_label.pack(pady=10)

def update_scoreboard():
    score_label.config(
        text=f"{player_x} (X): {score_x} "
             f"{player_o} (O): {score_o} "
             f'Draws: {draw_score}'
    )

def check_winner():
    winning_positions = [
        [0,1,2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for position in winning_positions:
        a,b,c = position

        if board[a]==board[b]==board[c] !="":
            return position, board[a]
        
    if "" not in board:
        return None, "Tie"
    
    return None, None

def highlight_winner(position):
    for index in position:
        buttons[index].config(bg="lightgreen")


def button_click(index):
    global current_player,score_x, score_o, draw_score
    # prevent clicking
    if board[index] != "":
        return
    #prevent clicking during computer turn
    if mode == "computer" and current_player != "X" :
        return
    
    #update board
    board[index] = current_player

    buttons[index].config(
        text=current_player,
        fg="blue" if current_player == "X" else "red"
        )

    position, result = check_winner()

    if result == "Tie":
        draw_score += 1
        update_scoreboard()
        messagebox.showinfo("Game Over","It's a Tie!")
        reset_game()

    elif result:
        highlight_winner(position)

        if result == "X":
            score_x +=1
            winner_name = player_x
        else:
            score_o+=1
            winner_name = player_o

        update_scoreboard()
        messagebox.showinfo("Winner", f"{winner_name} Wins!")

        reset_game()

    else:
        current_player = "O" if current_player == "X" else "X"

        if mode == "computer" and current_player == "O":
            root.after(500, computer_move)


def reset_game():
    global current_player, board

    current_player = "X"
    board = [""] * 9

    for button in buttons:
        button.config(
            text="",
            bg="Black"
        )

def full_reset():
    global score_o, score_x, draw_score

    if messagebox.askyesno("confirm", "Rest complete game?"):
        score_x = 0
        score_o = 0
        draw_score = 0
        update_scoreboard()
        reset_game()

def computer_move():
    global current_player, score_o, draw_score

    empty_positions = [i for i in range(9) if board[i]==""]

    if empty_positions:
        move = random.choice(empty_positions)

        board[move] = "O"
        buttons[move].config(
            text="O",
            fg="red"
        )

        position, result = check_winner()

        if result == "Tie":
            draw_score += 1
            update_scoreboard()
            messagebox.showinfo("Game Over", "It's a Tie!")
            reset_game()

        elif result == "O":
            highlight_winner(position)
            score_o += 1
            update_scoreboard()
            messagebox.showinfo(
                "Winner",
                f"{player_o} Wins!"
            )
            reset_game()

        else:
            current_player = "X"




#game board frame
frame = tk.Frame(root, bg="#f0f0f0")
frame.pack()

#create buttons
for i in range(9):
    button = tk.Button(
        frame,
        text='',
        font=("arial", 24, "bold"),
        width=5,
        height=2,
        bg='Black',
        command= lambda i=i: button_click(i)
    )


    button.grid(row=i //3, column=i%3, padx=5, pady=5)
    buttons.append(button)

# Reset button
reset_btn = tk.Button(
    root,
    text="reset full game",
    font=("arial",14),
    bg="#dddddd",
    command=full_reset
)
reset_btn.pack(pady=20)

update_scoreboard()
root.mainloop()