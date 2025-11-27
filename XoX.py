import tkinter as tk
from tkinter import messagebox

# Initialize main window
root = tk.Tk()
root.title("Tic-Tac-Toe")
root.geometry("400x500")
root.resizable(False, False)

# Variables
current_player = "X"
player1_name = ""
player2_name = ""
scores = {"X": 0, "O": 0}

# Board buttons
buttons = []

# Function to start the game after getting names
def start_game():
    global player1_name, player2_name
    player1_name = entry_player1.get()
    player2_name = entry_player2.get()
    if not player1_name or not player2_name:
        messagebox.showerror("Error", "Please enter both player names!")
        return
    entry_frame.pack_forget()
    game_frame.pack()

# Function to update the score label
def update_score():
    score_label.config(text=f"{player1_name} (X): {scores['X']}  |  {player2_name} (O): {scores['O']}")

# Function to handle button click
def button_click(i):
    global current_player
    if buttons[i]["text"] == "":
        buttons[i]["text"] = current_player
        if check_win(current_player):
            messagebox.showinfo("Winner", f"{player1_name if current_player=='X' else player2_name} ({current_player}) wins!")
            scores[current_player] += 1
            update_score()
            reset_board()
        elif check_tie():
            messagebox.showinfo("Tie", "It's a tie!")
            reset_board()
        else:
            current_player = "O" if current_player == "X" else "X"

# Check win
def check_win(player):
    win_cond = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for cond in win_cond:
        if all(buttons[i]["text"] == player for i in cond):
            return True
    return False

# Check tie
def check_tie():
    return all(buttons[i]["text"] != "" for i in range(9))

# Reset board
def reset_board():
    global current_player
    for btn in buttons:
        btn["text"] = ""
    current_player = "X"

# --------- GUI Layout ---------
# Player name input frame
entry_frame = tk.Frame(root)
entry_frame.pack(pady=50)

tk.Label(entry_frame, text="Player 1 (X):").grid(row=0, column=0, padx=5, pady=5)
entry_player1 = tk.Entry(entry_frame)
entry_player1.grid(row=0, column=1, padx=5, pady=5)

tk.Label(entry_frame, text="Player 2 (O):").grid(row=1, column=0, padx=5, pady=5)
entry_player2 = tk.Entry(entry_frame)
entry_player2.grid(row=1, column=1, padx=5, pady=5)

tk.Button(entry_frame, text="Start Game", command=start_game, bg="green", fg="white").grid(row=2, column=0, columnspan=2, pady=10)

# Game frame
game_frame = tk.Frame(root)

score_label = tk.Label(game_frame, text="Score", font=("Arial", 14))
score_label.pack(pady=10)

board_frame = tk.Frame(game_frame)
board_frame.pack()

# Create 3x3 buttons
for i in range(9):
    btn = tk.Button(board_frame, text="", font=("Arial", 24), width=5, height=2, command=lambda i=i: button_click(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

# Reset Button
reset_btn = tk.Button(game_frame, text="Reset Board", bg="red", fg="white", command=reset_board)
reset_btn.pack(pady=20)

# Start the Tkinter loop
root.mainloop()
