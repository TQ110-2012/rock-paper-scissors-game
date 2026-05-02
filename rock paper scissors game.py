import tkinter as tk
import random

def play(user_choice):
    options = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(options)
    
    # Determine the winner
    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win!"
    else:
        result = "Computer Wins!"
    
    # Update display
    label_choices.config(text=f"You: {user_choice} | Computer: {computer_choice}")
    label_result.config(text=result)

# Main Window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x250")

tk.Label(root, text="Choose your move:", font=("Arial", 12)).pack(pady=10)

# Buttons for User Input
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Rock", width=10, command=lambda: play("Rock")).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Paper", width=10, command=lambda: play("Paper")).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Scissors", width=10, command=lambda: play("Scissors")).grid(row=0, column=2, padx=5)

# Display Results
label_choices = tk.Label(root, text="", font=("Arial", 10))
label_choices.pack(pady=10)

label_result = tk.Label(root, text="Ready to Play?", font=("Arial", 14, "bold"), fg="blue")
label_result.pack()

root.mainloop()
