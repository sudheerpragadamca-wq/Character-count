# kinder_counter_tkinter.py
import re
import tkinter as tk
from tkinter import ttk

def update_counts(event=None):
    text = text_widget.get("1.0", "end-1c")  # get all text
    letters = len(re.findall(r'[A-Za-z]', text))
    words = len(text.split())
    lines = text.count('\n') + (1 if text and  not text .endswith('\n') else 0) if text else 0
    letters_var.set(f"Letters: {letters}")
    words_var.set(f"Words:   {words}")
    lines_var.set(f"Lines:   {lines}")

root = tk.Tk()
root.title("Kinder Character Counter")
root.geometry("600x400")

frame = ttk.Frame(root, padding=12)
frame.pack(fill="both", expand=True)

label = ttk.Label(frame, text="Type your text below:", font=("Helvetica", 14))
label.pack(anchor="w")

text_widget = tk.Text(frame, wrap="word", font=("Helvetica", 12), height=15)
text_widget.pack(fill="both", expand=True, pady=8)

# Big friendly button and live update
button = ttk.Button(frame, text="Count (or press Ctrl+Enter)", command=update_counts)
button.pack(pady=6)

# Variables to show counts
letters_var = tk.StringVar(value="Letters: 0")
words_var = tk.StringVar(value="Words:   0")
lines_var = tk.StringVar(value="Lines:   0")

counts_frame = ttk.Frame(frame)
counts_frame.pack(anchor="w", pady=6)

ttk.Label(counts_frame, textvariable=letters_var, font=("Helvetica", 12)).grid(row=0, column=0, padx=6)
ttk.Label(counts_frame, textvariable=words_var,   font=("Helvetica", 12)).grid(row=0, column=1, padx=6)
ttk.Label(counts_frame, textvariable=lines_var,   font=("Helvetica", 12)).grid(row=0, column=2, padx=6)

# Bind Ctrl+Enter to update
def ctrl_enter(event):
    update_counts()
    return "break"
text_widget.bind("<Control-Return>", ctrl_enter)

# Optional: update live as they type (uncomment if desired)
# text_widget.bind("<<Modified>>", lambda e: (update_counts(), text_widget.edit_modified(False)))

root.mainloop()