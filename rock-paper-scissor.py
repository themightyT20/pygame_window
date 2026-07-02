"""
Rock, Paper, Scissors - Tkinter GUI Game

Window Parameters:
1. Window size - width=400, height=400
2. Title - "Length Converter App"
3. Computer's choice picked randomly (rock/paper/scissors) using random library
4. User's choice is made by clicking one of three buttons
5. Winner is displayed after checking the rules
"""

import tkinter as tk
import random

CHOICES = ["Rock", "Paper", "Scissors"]

# Maps each choice to the choice it beats
BEATS = {
    "Rock": "Scissors",
    "Paper": "Rock",
    "Scissors": "Paper",
}


def determine_winner(user_choice, computer_choice):
    """Return 'user', 'computer', or 'tie' based on RPS rules."""
    if user_choice == computer_choice:
        return "tie"
    if BEATS[user_choice] == computer_choice:
        return "user"
    return "computer"


def play(user_choice):
    computer_choice = random.choice(CHOICES)
    result = determine_winner(user_choice, computer_choice)

    computer_label.config(text=f"Computer chose: {computer_choice}")
    user_label.config(text=f"You chose: {user_choice}")

    if result == "tie":
        result_label.config(text="It's a Tie!", fg="#555555")
    elif result == "user":
        result_label.config(text="You Win! 🎉", fg="#1a7f37")
    else:
        result_label.config(text="Computer Wins! 💻", fg="#c0392b")


# ---------- Window setup ----------
window = tk.Tk()
window.title("Length Converter App")   # Title as specified in parameters
window.geometry("400x400")             # width=400, height=400
window.resizable(False, False)
window.configure(bg="#f2f2f2")

# ---------- Widgets ----------
heading = tk.Label(
    window,
    text="Rock, Paper, Scissors",
    font=("Helvetica", 18, "bold"),
    bg="#f2f2f2",
)
heading.pack(pady=20)

instruction = tk.Label(
    window,
    text="Choose your move:",
    font=("Helvetica", 12),
    bg="#f2f2f2",
)
instruction.pack(pady=5)

# Button frame for the three choice buttons
button_frame = tk.Frame(window, bg="#f2f2f2")
button_frame.pack(pady=10)

rock_btn = tk.Button(
    button_frame, text="Rock 🪨", width=10, height=2,
    command=lambda: play("Rock"),
)
rock_btn.grid(row=0, column=0, padx=5)

paper_btn = tk.Button(
    button_frame, text="Paper 📄", width=10, height=2,
    command=lambda: play("Paper"),
)
paper_btn.grid(row=0, column=1, padx=5)

scissors_btn = tk.Button(
    button_frame, text="Scissors ✂️", width=10, height=2,
    command=lambda: play("Scissors"),
)
scissors_btn.grid(row=0, column=2, padx=5)

# Labels to show choices and result
user_label = tk.Label(window, text="You chose: -", font=("Helvetica", 12), bg="#f2f2f2")
user_label.pack(pady=(20, 5))

computer_label = tk.Label(window, text="Computer chose: -", font=("Helvetica", 12), bg="#f2f2f2")
computer_label.pack(pady=5)

result_label = tk.Label(window, text="", font=("Helvetica", 16, "bold"), bg="#f2f2f2")
result_label.pack(pady=20)

window.mainloop() 
