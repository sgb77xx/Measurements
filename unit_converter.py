import tkinter as tk
from tkinter import ttk

def convert():
    try:
        value = float(entry.get())
        category = category_var.get()
        from_unit = from_var.get()
        to_unit = to_var.get()

        # Length (meters as base)
        length = {"Meters": 1, "Kilometers": 1000, "Centimeters": 0.01, "Millimeters": 0.001,
                  "Miles": 1609.34, "Yards": 0.9144, "Feet": 0.3048, "Inches": 0.0254}

        # Weight (grams as base)
        weight = {"Grams": 1, "Kilograms": 1000, "Pounds": 453.592, "Ounces": 28.3495}

        # Temperature
        if category == "Length":
            result = value * length[from_unit] / length[to_unit]
        elif category == "Weight":
            result = value * weight[from_unit] / weight[to_unit]
        elif category == "Temperature":
            if from_unit == "Celsius" and to_unit == "Fahrenheit":
                result = (value * 9/5) + 32
            elif from_unit == "Fahrenheit" and to_unit == "Celsius":
                result = (value - 32) * 5/9
            elif from_unit == "Celsius" and to_unit == "Kelvin":
                result = value + 273.15
            elif from_unit == "Kelvin" and to_unit == "Celsius":
                result = value - 273.15
            elif from_unit == "Fahrenheit" and to_unit == "Kelvin":
                result = (value - 32) * 5/9 + 273.15
            elif from_unit == "Kelvin" and to_unit == "Fahrenheit":
                result = (value - 273.15) * 9/5 + 32
            else:
                result = value
        else:
            result = value

        result_label.config(text=f"Result: {result:.4f} {to_unit}")
    except:
        result_label.config(text="Please enter a valid number")

def update_units(*args):
    category = category_var.get()
    if category == "Length":
        units = ["Meters", "Kilometers", "Centimeters", "Millimeters", "Miles", "Yards", "Feet", "Inches"]
    elif category == "Weight":
        units = ["Grams", "Kilograms", "Pounds", "Ounces"]
    else:
        units = ["Celsius", "Fahrenheit", "Kelvin"]

    from_menu["menu"].delete(0, "end")
    to_menu["menu"].delete(0, "end")
    for unit in units:
        from_menu["menu"].add_command(label=unit, command=lambda u=unit: from_var.set(u))
        to_menu["menu"].add_command(label=unit, command=lambda u=unit: to_var.set(u))
    from_var.set(units[0])
    to_var.set(units[1] if len(units) > 1 else units[0])

# Window
root = tk.Tk()
root.title("Unit Converter")
root.geometry("420x320")
root.resizable(False, False)

category_var = tk.StringVar(value="Length")
from_var = tk.StringVar()
to_var = tk.StringVar()

tk.Label(root, text="Unit Converter", font=("Arial", 18, "bold")).pack(pady=10)

# Category
tk.Label(root, text="Category:").pack()
category_menu = ttk.Combobox(root, textvariable=category_var, values=["Length", "Weight", "Temperature"], state="readonly")
category_menu.pack(pady=5)
category_menu.bind("<<ComboboxSelected>>", update_units)

# Input
tk.Label(root, text="Value:").pack()
entry = tk.Entry(root, font=("Arial", 14), width=15)
entry.pack(pady=5)

# From / To
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="From:").grid(row=0, column=0, padx=5)
from_menu = tk.OptionMenu(frame, from_var, "")
from_menu.grid(row=0, column=1, padx=5)

tk.Label(frame, text="To:").grid(row=0, column=2, padx=5)
to_menu = tk.OptionMenu(frame, to_var, "")
to_menu.grid(row=0, column=3, padx=5)

# Convert button
tk.Button(root, text="Convert", font=("Arial", 12), command=convert).pack(pady=10)

result_label = tk.Label(root, text="Result: ", font=("Arial", 14))
result_label.pack(pady=10)

update_units()  # initialize

root.mainloop()