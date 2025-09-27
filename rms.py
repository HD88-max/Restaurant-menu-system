import tkinter as tk
from tkinter import messagebox

prices={
    "burger":5,
    "pizza":8,
    "pasta":7,
    "french fries":4,
    "sandwich":2,
    "coke":1
}

def calculate_total():
    total=0
    for item, var in quantities.items():
        qty=var.get()
        if qty.isdigit():
            total += int(qty) * prices[item]
        else:
            messagebox.showerror("Invalid input", f"Please enter a valid quantity for {item}.")
            return
    tax = total*0.05
    service_charge = total*0.01
    grand_total = total + tax + service_charge
    result_var.set(f"subtotal: £{total}")

def reset():
    for var in quantities.values():
        var.set("0")
    result_var.set("")

def exit_app():
    root.destroy()

root = tk.Tk()
root.title("Restaurant Management System")
root.geometry("400x400")

tk.Label(root, text="Menu", font=("Arial", 16, "bold")).pack(pady=10)

quantities = {}

for item in prices:
    frame = tk.Frame(root)
    frame.pack(pady=5)
    tk.Label(frame, text=f"{item}(£ {prices[item]}):", width=15, anchor='w').pack(side="LEFT")
    var=tk.StringVar(value="0")
    tk.Entry(frame, textvariable=var, width=5).pack(side="LEFT")
    quantities[item]=var

tk.Button(root,text="Calculate Total", bg="lightblue", command=calculate_total).pack(pady=10)
tk.Button(root,text="Reset", bg="lightgreen", command=reset).pack(pady=5)
tk.Button(root,text="Exit", bg="lightcoral", command=exit_app).pack(pady=5)

result_var = tk.StringVar()
tk.Label(root, textvariable=result_var, font=("Arial", 14), justify="left").pack(pady=20)
root.mainloop()