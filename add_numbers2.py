import tkinter as tk

def addy():
    try:
        num1 = int(entry_num1.get())
        num2 = int(entry_num2.get())
        result = num1 + num2
        result_label.config(text=f"Our result is {result}")
    except ValueError:
        result_label.config(text="Please enter valid numbers!")

root = tk.Tk()
root.title("Add numbers")
root.geometry("600x300")

# First number
tk.Label(root, text="Enter first number").pack(pady=10)
entry_num1 = tk.Entry(root)
entry_num1.pack(pady=5)

# Second number
tk.Label(root, text="Enter second number").pack(pady=10)
entry_num2 = tk.Entry(root)
entry_num2.pack(pady=5)

# Button
tk.Button(root, text="Addition", command=addy).pack(pady=15)

# Result
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

root.mainloop()
