"""
Binary Calculator with Logic Operations (Python GUI)

Features:
- Binary arithmetic (ADD, SUB, MUL, DIV)
- Logic operations (AND, OR, XOR, NOT)
- Step-by-step explanation for addition
- Input validation

Author: Mohamed Arshad
"""

import tkinter as tk
from tkinter import messagebox

# Input Validation

def is_binary(s):
    return all(c in '01' for c in s)

# Binary Arithmetic Logic

def binary_add(a, b):
    max_len = max(len(a), len(b))
    a = a.zfill(max_len)
    b = b.zfill(max_len)
    carry = 0
    result = ""
    steps = ""
    # Loop from right to left (LSB to MSB)
    for i in range(max_len - 1, -1, -1):
        # Compute sum of bits + carry
        total = carry + int(a[i]) + int(b[i])
        bit = total % 2
        carry = total // 2
        result = str(bit) + result
        steps += f"Adding {a[i]} + {b[i]} + carry → {bit}, carry={carry}\n"

    if carry:
        result = "1" + result
        steps += "Final carry added\n"

    return result, steps

# Main Calculation Handler

def calculate():
    a = entry1.get()
    b = entry2.get()
    op = operation.get()
    steps_box.delete(1.0, tk.END)

    if not is_binary(a):
        messagebox.showerror("Error", "Input 1 is not binary")
        return

    if op != "NOT" and not is_binary(b):
        messagebox.showerror("Error", "Input 2 is not binary")
        return
    # Perform selected operation
    if op == "ADD":
        result, steps = binary_add(a, b)

    elif op == "SUB":
        difference = int(a, 2) - int(b, 2)
        if difference < 0:
            result = "-" + bin(abs(difference))[2:]
        else:
            result = bin(difference)[2:]
        steps = f"{a} - {b} = {result}"

    elif op == "MUL":
        result = bin(int(a, 2) * int(b, 2))[2:]
        steps = f"{a} × {b} = {result}"

    elif op == "DIV":
        # Handle division by zero
        if int(b, 2) == 0:
            messagebox.showerror("Error", "Division by zero")
            return
        result = bin(int(a, 2) // int(b, 2))[2:]
        steps = f"{a} ÷ {b} = {result} (integer division)"

    elif op == "AND":
        result = bin(int(a,2) & int(b,2))[2:]
        steps = f"{a} AND {b} = {result}"

    elif op == "OR":
        result = bin(int(a,2) | int(b,2))[2:]
        steps = f"{a} OR {b} = {result}"

    elif op == "XOR":
        result = bin(int(a,2) ^ int(b,2))[2:]
        steps = f"{a} XOR {b} = {result}"

    elif op == "NOT":
        result = ''.join('1' if bit == '0' else '0' for bit in a)
        steps = f"NOT {a} = {result}"

    result_label.config(text="Result: " + result)
    steps_box.insert(tk.END, steps)

def clear_fields():
    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)
    operation.set("ADD")
    result_label.config(text="Result: ")
    steps_box.delete(1.0, tk.END)

# GUI Setup

root = tk.Tk()
root.title("Binary Calculator with Logic Operations")
root.geometry("620x420")
root.resizable(False, False)

# Title Label

title_label = tk.Label(
    root,
    text="Binary Calculator with Logic Operations",
    font=("Arial", 16, "bold")
)
title_label.grid(row=0, column=0, columnspan=2, padx=10, pady=15)

# Input Fields

tk.Label(root, text="First Binary Number").grid(row=1, column=0, padx=10, pady=10, sticky="w")
entry1 = tk.Entry(root)
entry1.grid(row=1, column=1, padx=10, pady=10, sticky="w")

tk.Label(root, text="Second Binary Number").grid(row=2, column=0, padx=10, pady=10, sticky="w")
entry2 = tk.Entry(root)
entry2.grid(row=2, column=1, padx=10, pady=10, sticky="w")

note_label = tk.Label(root, text="For NOT, only the first binary number is used.", font=("Arial", 9))
note_label.grid(row=6, column=0, columnspan=2, padx=10, pady=5)

operation = tk.StringVar(value="ADD")
ops = ["ADD", "SUB", "MUL", "DIV", "AND", "OR", "XOR", "NOT"]

# Operation Selection

tk.Label(root, text="Select Operation").grid(row=3, column=0, padx=10, pady=10, sticky="w")
tk.OptionMenu(root, operation, *ops).grid(row=3, column=1, padx=10, pady=10, sticky="ew")

# Action Buttons

tk.Button(root, text="Calculate", command=calculate).grid(row=4, column=0, columnspan=2, padx=10, pady=10, sticky="w")

# Result Display

result_label = tk.Label(root, text="Result: ", font=("Arial", 12, "bold"), fg="blue")
result_label.grid(row=5, column=0, columnspan=2, padx=10, pady=10, sticky="w")

tk.Button(root, text="Clear", command=clear_fields).grid(row=5, column=1, padx=10, pady=10)

# Steps Output Box

steps_box = tk.Text(root, height=10, width=60)
steps_box.grid(row=6, column=0, columnspan=2, padx=10, pady=10, sticky="w")

root.mainloop()