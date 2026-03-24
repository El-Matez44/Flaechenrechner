import tkinter as tk

# ------------------ FLÄCHENRECHNER ------------------

def calculate_area():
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
            area_result_label.config(text="Bitte eine Form auswählen.")
            return

        area_result_label.config(text=f"Fläche: {area:.2f}")
        area_formula_label.config(text=f"Formel: {formula}")

    except ValueError:
        area_result_label.config(text="Bitte gültige Zahlen eingeben.")
        area_formula_label.config(text="Formel:")


def update_area_inputs(*args):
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


# ------------------ VOLUMENRECHNER ------------------

def update_volume_inputs(*args):
    body = body_var.get()

    if body == "Würfel":
        vol_label_a.config(text="Kante a:")
        vol_label_b.config(text="-")
        vol_label_c.config(text="-")
        entry_va.config(state="normal")
        entry_vb.delete(0, tk.END)
        entry_vc.delete(0, tk.END)
        entry_vb.config(state="disabled")
        entry_vc.config(state="disabled")

    elif body == "Quader":
        vol_label_a.config(text="Seite a:")
        vol_label_b.config(text="Seite b:")
        vol_label_c.config(text="Seite c:")
        entry_va.config(state="normal")
        entry_vb.config(state="normal")
        entry_vc.config(state="normal")

    elif body == "Zylinder":
        vol_label_a.config(text="Radius r:")
        vol_label_b.config(text="Höhe h:")
        vol_label_c.config(text="-")
        entry_va.config(state="normal")
        entry_vb.config(state="normal")
        entry_vc.delete(0, tk.END)
        entry_vc.config(state="disabled")


def calculate_volume():
    try:
        body = body_var.get()

        if body == "Würfel":
            a = float(entry_va.get())
            volume = a ** 3
            formula = f"V = a³ = {a}³"

        elif body == "Quader":
            a = float(entry_va.get())
            b = float(entry_vb.get())
            c = float(entry_vc.get())
            volume = a * b * c
            formula = f"V = a · b · c = {a} · {b} · {c}"

        elif body == "Zylinder":
            r = float(entry_va.get())
            h = float(entry_vb.get())
            volume = 3.14159 * r * r * h
            formula = f"V = π · r² · h = 3.14159 · {r}² · {h}"

        else:
            volume_result_label.config(text="Bitte einen Körper auswählen.")
            return

        volume_result_label.config(text=f"Volumen: {volume:.2f}")
        volume_formula_label.config(text=f"Formel: {formula}")

    except ValueError:
        volume_result_label.config(text="Bitte gültige Zahlen eingeben.")
        volume_formula_label.config(text="Formel:")


# ------------------ GUI ------------------

root = tk.Tk()
root.title("Flächen- und Volumenrechner")
root.geometry("800x350")

# Zwei Bereiche nebeneinander
left_frame = tk.Frame(root, padx=20, pady=20)
left_frame.pack(side="left", fill="both", expand=True)

right_frame = tk.Frame(root, padx=20, pady=20)
right_frame.pack(side="right", fill="both", expand=True)

# ------------------ FLÄCHENRECHNER UI ------------------

tk.Label(left_frame, text="Flächenrechner", font=("Arial", 14, "bold")).pack()

shape_var = tk.StringVar(value="Rechteck")
shape_var.trace_add("write", update_area_inputs)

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

tk.Button(left_frame, text="Fläche berechnen", command=calculate_area).pack(pady=15)

area_result_label = tk.Label(left_frame, text="Fläche:")
area_result_label.pack(pady=5)

area_formula_label = tk.Label(left_frame, text="Formel:")
area_formula_label.pack(pady=5)

update_area_inputs()

# ------------------ VOLUMENRECHNER UI ------------------

tk.Label(right_frame, text="Volumenrechner", font=("Arial", 14, "bold")).pack()

body_var = tk.StringVar(value="Quader")
body_var.trace_add("write", update_volume_inputs)

tk.Label(right_frame, text="Körper auswählen:").pack(pady=(10, 5))
body_menu = tk.OptionMenu(right_frame, body_var, "Quader", "Würfel", "Zylinder")
body_menu.pack()

vol_label_a = tk.Label(right_frame, text="Seite a:")
vol_label_a.pack(pady=(10, 5))
entry_va = tk.Entry(right_frame)
entry_va.pack()

vol_label_b = tk.Label(right_frame, text="Seite b:")
vol_label_b.pack(pady=(10, 5))
entry_vb = tk.Entry(right_frame)
entry_vb.pack()

vol_label_c = tk.Label(right_frame, text="Seite c:")
vol_label_c.pack(pady=(10, 5))
entry_vc = tk.Entry(right_frame)
entry_vc.pack()

tk.Button(right_frame, text="Volumen berechnen", command=calculate_volume).pack(pady=15)

volume_result_label = tk.Label(right_frame, text="Volumen:")
volume_result_label.pack(pady=5)

volume_formula_label = tk.Label(right_frame, text="Formel:")
volume_formula_label.pack(pady=5)

update_volume_inputs()

root.mainloop()
