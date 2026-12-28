
import tkinter as tk
from tkinter import messagebox
from math import isqrt

# =====================================
# MAIN WINDOW
# =====================================

root = tk.Tk()
root.title("Number Analysis Program")
root.geometry("550x650")
root.configure(bg="#101827")
root.resizable(False, False)

BG = "#101827"
CARD = "#1E293B"
WHITE = "#FFFFFF"
BLUE = "#6366F1"
GREEN = "#22C55E"
RED = "#EF4444"
GREY = "#94A3B8"

# =====================================
# HEADING ANIMATION
# =====================================

title = tk.Label(
    root,
    text="NUMBER ANALYSIS PROGRAM",
    font=("Arial", 18, "bold"),
    bg=BG,
    fg="#818CF8"
)
title.pack(pady=18)

heading_colors = ["#818CF8", "#38BDF8", "#A78BFA"]
color_index = 0

def animate_heading():

    global color_index

    title.config(fg=heading_colors[color_index])
    color_index = (color_index + 1) % len(heading_colors)

    root.after(600, animate_heading)

animate_heading()

# Subtitle
tk.Label(
    root,
    text="Explore and analyze any integer",
    font=("Arial", 10),
    bg=BG,
    fg=GREY
).pack(pady=2)

# =====================================
# MAIN CARD
# =====================================

main_card = tk.Frame(
    root,
    bg=CARD,
    padx=25,
    pady=15
)
main_card.pack(
    padx=25,
    pady=12,
    fill="both",
    expand=True
)

# =====================================
# INPUT SECTION
# =====================================

tk.Label(
    main_card,
    text="ENTER AN INTEGER",
    font=("Arial", 11, "bold"),
    bg=CARD,
    fg=WHITE
).pack(anchor="w", pady=(5, 8))

number_entry = tk.Entry(
    main_card,
    font=("Arial", 15),
    bg="#334155",
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat",
    justify="center"
)
number_entry.pack(fill="x", ipady=9)

# =====================================
# RESULT HEADING
# =====================================

tk.Label(
    main_card,
    text="ANALYSIS RESULTS",
    font=("Arial", 12, "bold"),
    bg=CARD,
    fg=WHITE
).pack(anchor="w", pady=(15, 8))

# =====================================
# RESULT DISPLAY
# =====================================

result_frame = tk.Frame(
    main_card,
    bg=CARD
)
result_frame.pack(fill="x")

results = [
    "EVEN / ODD",
    "PRIME NUMBER",
    "REVERSE NUMBER",
    "SUM OF DIGITS",
    "PALINDROME"
]

result_labels = []

for heading in results:

    result_card = tk.Frame(
        result_frame,
        bg="#334155",
        padx=12,
        pady=5
    )
    result_card.pack(fill="x", pady=3)

    tk.Label(
        result_card,
        text=heading,
        font=("Arial", 8, "bold"),
        bg="#334155",
        fg=GREY
    ).pack(anchor="w")

    value_label = tk.Label(
        result_card,
        text="Waiting for analysis...",
        font=("Arial", 10, "bold"),
        bg="#334155",
        fg=WHITE
    )
    value_label.pack(anchor="w", pady=2)

    result_labels.append(value_label)

# =====================================
# RESULT ANIMATION
# =====================================

animation_ids = []

def cancel_animations():

    global animation_ids

    for job in animation_ids:
        try:
            root.after_cancel(job)
        except tk.TclError:
            pass

    animation_ids.clear()


def show_results(data):

    cancel_animations()

    for label in result_labels:
        label.config(text="")

    def display_next(index):

        if index >= len(data):
            return

        result_labels[index].config(
            text=data[index],
            fg=GREEN
        )

        if index + 1 < len(data):

            job = root.after(
                300,
                lambda: display_next(index + 1)
            )

            animation_ids.append(job)

    display_next(0)

# =====================================
# NUMBER ANALYSIS
# =====================================

def analyze():

    cancel_animations()

    raw_input = number_entry.get().strip()

    if not raw_input:

        messagebox.showerror(
            "Invalid Input",
            "Please enter an integer."
        )
        number_entry.focus_set()
        return

    try:
        num = int(raw_input)

    except ValueError:

        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid integer."
        )
        number_entry.focus_set()
        return

    # Even or Odd
    if num % 2 == 0:
        even_odd = "Even"
    else:
        even_odd = "Odd"

    # Prime Number
    if num <= 1:
        prime = "Not Prime"

    else:
        prime = "Prime"

        for i in range(2, isqrt(num) + 1):

            if num % i == 0:
                prime = "Not Prime"
                break

    # Reverse Number
    reverse = str(abs(num))[::-1]

    if num < 0:
        reverse = "-" + reverse

    # Sum of Digits
    digit_sum = sum(
        int(digit)
        for digit in str(abs(num))
    )

    # Palindrome
    if str(abs(num)) == str(abs(num))[::-1]:
        palindrome = "Palindrome"
    else:
        palindrome = "Not Palindrome"

    # Results
    output = [
        even_odd,
        prime,
        reverse,
        str(digit_sum),
        palindrome
    ]

    show_results(output)

# =====================================
# NEXT NUMBER FUNCTION
# =====================================

def next_number():

    cancel_animations()

    number_entry.delete(0, tk.END)

    for label in result_labels:

        label.config(
            text="Waiting for analysis...",
            fg=WHITE
        )

    number_entry.focus_set()

# =====================================
# CLEAR FUNCTION
# =====================================

def clear():

    next_number()

# =====================================
# BUTTONS
# =====================================

button_frame = tk.Frame(
    main_card,
    bg=CARD
)
button_frame.pack(pady=15)

# Analyze button
analyze_button = tk.Button(
    button_frame,
    text="ANALYZE",
    font=("Arial", 10, "bold"),
    bg=BLUE,
    fg=WHITE,
    width=14,
    pady=10,
    relief="flat",
    cursor="hand2",
    command=analyze
)
analyze_button.pack(side="left", padx=5)

# Next number button
next_button = tk.Button(
    button_frame,
    text="NEXT NUMBER ➜",
    font=("Arial", 10, "bold"),
    bg="#159B72",
    fg=WHITE,
    width=14,
    pady=10,
    relief="flat",
    cursor="hand2",
    command=next_number
)
next_button.pack(side="left", padx=5)

# =====================================
# ENTER KEY SUPPORT
# =====================================

number_entry.bind(
    "<Return>",
    lambda event: analyze()
)

# Footer
tk.Label(
    main_card,
    text="Python GUI Project | Number Analysis",
    font=("Arial", 8),
    bg=CARD,
    fg=GREY
).pack(pady=3)

number_entry.focus_set()

# =====================================
# RUN APPLICATION
# =====================================

root.mainloop()
