
import tkinter as tk
from tkinter import messagebox

BASE_PRICE = 60  
ADD_ONS = {"Pearls": 10, "Pudding": 12, "Cheese Foam": 15}


def compute_total(quantity, selected_prices):
    """Total = quantity x (base price + chosen add-ons)."""
    return quantity * (BASE_PRICE + sum(selected_prices))


def compute():
    try:
        quantity = int(spin.get())
    except ValueError:
        messagebox.showerror("Invalid Quantity", "Please enter a whole number from 1 to 20.")
        return
    if quantity < 1 or quantity > 20:
        messagebox.showerror("Invalid Quantity", "Quantity must be from 1 to 20.")
        return
    chosen = [ADD_ONS[name] for name in ADD_ONS if check_vars[name].get() == 1]
    total = compute_total(quantity, chosen)
    result_label.config(text="Total: PHP " + str(total))


root = tk.Tk()
root.title("Milk Tea Order Calculator")
root.geometry("320x330")
root.update_idletasks()
window_width = root.winfo_width()
window_height = root.winfo_height()
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
position_x = (screen_width - window_width) // 2
position_y = (screen_height - window_height) // 2
root.geometry("+{}+{}".format(position_x, position_y))

tk.Label(root, text="Classic Milk Tea - PHP " + str(BASE_PRICE) + " per cup",
         font=("Arial", 11, "bold")).pack(pady=(12, 6))

tk.Label(root, text="Number of cups:").pack()
spin = tk.Spinbox(root, from_=1, to=20, width=6)              
spin.pack(pady=4)

tk.Label(root, text="Choose add-ons:").pack(pady=(8, 0))
check_vars = {}
for name, price in ADD_ONS.items():
    check_vars[name] = tk.IntVar()
    tk.Checkbutton(root, text=name + " (+PHP " + str(price) + ")",
                   variable=check_vars[name], onvalue=1, offvalue=0).pack(anchor="w", padx=70)  # Widget 2: Checkbutton

tk.Button(root, text="Compute Total", command=compute).pack(pady=10)
result_label = tk.Label(root, text="Total: PHP 0", font=("Arial", 13, "bold"))
result_label.pack()

root.mainloop()
