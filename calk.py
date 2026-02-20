import tkinter as tk

# ======================
# Function
# ======================

def click(value):
    if value == "=":
        try:
            result = eval(entry.get())
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    elif value == "C":
        entry.delete(0, tk.END)

    else:
        entry.insert(tk.END, value)


# ======================
# Window Setup
# ======================

root = tk.Tk()
root.title("Calculator")
root.geometry("320x500")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

# ======================
# Display
# ======================

entry = tk.Entry(
    root,
    font=("Arial", 30),
    bg="#1e1e1e",
    fg="white",
    bd=0,
    justify="right"
)
entry.pack(fill="both", ipadx=8, ipady=30, padx=10, pady=20)

# ======================
# Button Layout
# ======================

buttons = [
    ["C", "/", "*", "-"],
    ["7", "8", "9", "+"],
    ["4", "5", "6", ""],
    ["1", "2", "3", "="],
    ["0", ".", "", ""]
]

for row in buttons:
    frame = tk.Frame(root, bg="#1e1e1e")
    frame.pack(expand=True, fill="both")

    for btn in row:
        if btn != "":
            color = "#AE6868"
            fg_color = "white"

            if btn in ["+", "-", "*", "/"]:
                color = "#ff9500"  # orange operator

            if btn == "=":
                color = "#28a745"  # green equal

            if btn == "C":
                color = "#dc3545"  # red clear

            button = tk.Button(
                frame,
                text=btn,
                font=("Arial", 20),
                bg=color,
                fg=fg_color,
                bd=0,
                command=lambda b=btn: click(b)
            )
            button.pack(side="left", expand=True, fill="both", padx=5, pady=5)

root.mainloop()
