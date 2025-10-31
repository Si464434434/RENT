 
import tkinter as tk
from tkinter import messagebox
from decimal import Decimal, ROUND_HALF_UP

def compute_split(rent, food, electricity_units, charge_per_unit, persons):
    rent = Decimal(str(rent))
    food = Decimal(str(food))
    electricity_units = Decimal(str(electricity_units))
    charge_per_unit = Decimal(str(charge_per_unit))
    persons = int(persons)
    if persons <= 0:
        raise ValueError("Number of persons must be at least 1")
    electricity_bill = (electricity_units * charge_per_unit).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    total_cost = (rent + food + electricity_bill).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    per_person = (total_cost / Decimal(persons)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    return electricity_bill, total_cost, per_person

def create_app():
    root = tk.Tk()
    root.title("Rent Splitter")

    labels = ["Rent:", "Food:", "Electricity units:", "Charge per unit:", "Persons:"]
    entries = {}

    for i, text in enumerate(labels):
        tk.Label(root, text=text).grid(row=i, column=0, sticky="e", padx=6, pady=4)
        ent = tk.Entry(root, width=30)
        ent.grid(row=i, column=1, padx=6, pady=4)
        entries[text] = ent

    output = tk.Text(root, height=6, width=50, state="disabled")
    output.grid(row=len(labels), column=0, columnspan=2, padx=6, pady=(8,4))

    def on_calculate():
        try:
            rent = entries["Rent:"].get().strip() or '0'
            food = entries["Food:"].get().strip() or '0'
            units = entries["Electricity units:"].get().strip() or '0'
            rate = entries["Charge per unit:"].get().strip() or '0'
            persons = entries["Persons:"].get().strip() or '1'

            eb, total, per = compute_split(rent, food, units, rate, persons)
        except Exception as e:
            messagebox.showerror("Input error", str(e))
            return

        output.configure(state="normal")
        output.delete("1.0", tk.END)
        output.insert(tk.END, f"Electricity bill: {format(eb, '.2f')}\n")
        output.insert(tk.END, f"Total bill: {format(total, '.2f')}\n")
        output.insert(tk.END, f"Each person will pay: {format(per, '.2f')}\n")
        output.configure(state="disabled")

    calc_btn = tk.Button(root, text="Calculate", command=on_calculate)
    calc_btn.grid(row=len(labels)+1, column=0, columnspan=2, pady=(4,10))

    return root

if __name__ == '__main__':
    app = create_app()
    app.mainloop()
