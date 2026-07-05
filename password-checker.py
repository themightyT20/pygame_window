import tkinter as tk

# ---------- Core Logic ----------
def check_strength(event=None):
    password = password_entry.get()
    length = len(password)

    if length == 0:
        result_label.config(text="", bg=root["bg"])
        length_label.config(text="Length: 0")
        return

    if length <= 5:
        strength = "Weak"
        color = "#FF0000"       # Red
    elif 6 <= length <= 8:
        strength = "Medium"
        color = "#FFD700"       # Yellow (gold for better contrast)
    elif length > 12:
        strength = "Very Strong"
        color = "#006400"       # Dark Green
    else:  # length is 9 to 12 -> Strong
        strength = "Strong"
        color = "#90EE90"       # Light Green

    result_label.config(text=f"Strength: {strength}", fg=color)
    length_label.config(text=f"Length: {length}")


# ---------- Main Window ----------
root = tk.Tk()
root.title("Length Converter App")
root.geometry("400x400")
root.configure(bg="#2C3E50")
root.resizable(False, False)

# ---------- Widgets ----------
title_label = tk.Label(
    root,
    text="Password Strength Checker",
    font=("Helvetica", 16, "bold"),
    bg="#2C3E50",
    fg="white"
)
title_label.pack(pady=20)

instruction_label = tk.Label(
    root,
    text="Enter your password below:",
    font=("Helvetica", 11),
    bg="#2C3E50",
    fg="#ECF0F1"
)
instruction_label.pack(pady=(0, 5))

password_entry = tk.Entry(
    root,
    font=("Helvetica", 13),
    width=25,
    show="*",
    justify="center"
)
password_entry.pack(pady=10, ipady=5)
password_entry.bind("<KeyRelease>", check_strength)

length_label = tk.Label(
    root,
    text="Length: 0",
    font=("Helvetica", 10),
    bg="#2C3E50",
    fg="#BDC3C7"
)
length_label.pack(pady=(5, 0))

result_label = tk.Label(
    root,
    text="",
    font=("Helvetica", 14, "bold"),
    bg="#2C3E50"
)
result_label.pack(pady=20)

legend_frame = tk.Frame(root, bg="#2C3E50")
legend_frame.pack(pady=10)

legend_title = tk.Label(
    legend_frame,
    text="Strength Guide",
    font=("Helvetica", 10, "underline"),
    bg="#2C3E50",
    fg="white"
)
legend_title.grid(row=0, column=0, columnspan=2, pady=(0, 5))

guide = [
    ("Weak (<=5 chars)", "#FF0000"),
    ("Medium (6-8 chars)", "#FFD700"),
    ("Strong (9-12 chars)", "#90EE90"),
    ("Very Strong (>12 chars)", "#006400"),
]

for i, (text, color) in enumerate(guide, start=1):
    tk.Label(
        legend_frame, text="●", font=("Helvetica", 12), bg="#2C3E50", fg=color
    ).grid(row=i, column=0, sticky="e", padx=5)
    tk.Label(
        legend_frame, text=text, font=("Helvetica", 10), bg="#2C3E50", fg="#ECF0F1"
    ).grid(row=i, column=1, sticky="w")

root.mainloop()
