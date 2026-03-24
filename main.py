import tkinter as tk


def calculate():
    try:
        shape = shape_var.get()

        if shape == "Rechteck":
            a = float(entry_a.get())
            b = float(entry_b.get())
            area = a * b
            formula = f"A = a · b = {a} · {b}"
        elif shape == "Dreieck":
            a = float(entry_a.get())
            h = float(entry_b.get())
            area = (a * h) / 2
            formula = f"A = (a · h) / 2 = ({a} · {h}) / 2"
        elif shape == "Kreis":
            r = float(entry_a.get())
            area = 3.14159 * r * r
            formula = f"A = π · r² = 3.14159 · {r}²"
        else:
            result_label.config(text="Bitte eine Form auswählen.")
            return

        result_label.config(text=f"Fläche: {area:.2f}")
        formula_label.config(text=f"Formel: {formula}")

        # Verlauf zur Listbox hinzufügen
        history_listbox.insert(tk.END, f"{shape}: {formula} = {area:.2f}")

    except ValueError:
        result_label.config(text="Bitte gültige Zahlen eingeben.")
        formula_label.config(text="Formel:")


def update_inputs(*args):
    shape = shape_var.get()

    if shape == "Kreis":
        label_a.config(text="Radius r:")
        label_b.config(text="-")
        entry_b.delete(0, tk.END)
        entry_b.config(state="disabled")
    elif shape == "Rechteck":
        label_a.config(text="Seite a:")
        label_b.config(text="Seite b:")
        entry_b.config(state="normal")
    elif shape == "Dreieck":
        label_a.config(text="Grundseite a:")
        label_b.config(text="Höhe h:")
        entry_b.config(state="normal")


root = tk.Tk()
root.title("Flaechenrechner")
root.geometry("600x300")

# Frames für Layout
left_frame = tk.Frame(root)
right_frame = tk.Frame(root)
left_frame.pack(side=tk.LEFT, padx=10, pady=10)
right_frame.pack(side=tk.RIGHT, padx=10, pady=10)

shape_var = tk.StringVar(value="Rechteck")
shape_var.trace_add("write", update_inputs)

tk.Label(left_frame, text="Form auswählen:").pack(pady=(10, 5))
shape_menu = tk.OptionMenu(left_frame, shape_var, "Rechteck", "Dreieck", "Kreis")
shape_menu.pack()

label_a = tk.Label(left_frame, text="Seite a:")
label_a.pack(pady=(10, 5))
entry_a = tk.Entry(left_frame)
entry_a.pack()

label_b = tk.Label(left_frame, text="Seite b:")
label_b.pack(pady=(10, 5))
entry_b = tk.Entry(left_frame)
entry_b.pack()

calc_button = tk.Button(left_frame, text="Berechnen", command=calculate)
calc_button.pack(pady=15)

result_label = tk.Label(left_frame, text="Fläche:")
result_label.pack(pady=5)

formula_label = tk.Label(left_frame, text="Formel:")
formula_label.pack(pady=5)

# Listbox für Verlauf
tk.Label(right_frame, text="Berechnungsverlauf:").pack(pady=(10, 5))
history_listbox = tk.Listbox(right_frame, width=40, height=15)
history_listbox.pack()

# Knopf zum Löschen des Verlaufs
clear_button = tk.Button(right_frame, text="Verlauf leeren", command=lambda: history_listbox.delete(0, tk.END))
clear_button.pack(pady=10, anchor='e')

update_inputs()

root.mainloop()