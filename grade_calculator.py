import tkinter as tk
from tkinter import messagebox

# Demonstration scale only; replace with your school's official grading scale.
GRADE_EQUIVALENTS = {
    1.00: "100%", 1.25: "94–96%", 1.50: "91–93%",
    1.75: "88–90%", 2.00: "85–87%", 2.25: "82–84%",
    2.50: "79–81%", 2.75: "76–78%", 3.00: "75%",
    5.00: "Failed"
}

def calculate_grade():
    name = name_entry.get().strip()
    grade_text = grade_entry.get().strip()

    if not name:
        messagebox.showwarning("Missing Name", "Please enter your name.")
        name_entry.focus()
        return
    if not grade_text:
        messagebox.showwarning("Missing Grade", "Please enter your college grade.")
        grade_entry.focus()
        return

    try:
        grade = round(float(grade_text), 2)
    except ValueError:
        messagebox.showerror("Invalid Grade", "Enter a number such as 1.00.")
        grade_entry.focus()
        return

    if grade not in GRADE_EQUIVALENTS:
        allowed = ", ".join(f"{value:.2f}" for value in GRADE_EQUIVALENTS)
        messagebox.showerror("Grade Not Found", f"Use one of these grades: {allowed}")
        grade_entry.focus()
        return

    percentage_equivalent = GRADE_EQUIVALENTS[grade]

    result_name.config(text=f"Student Name: {name}")
    result_grade.config(text=f"College Grade: {percentage_equivalent}")
    result_equivalent.config(text=f"College Grade Equivalent: {percentage_equivalent}")
    result_status.config(text=f"Status: {'Failed' if grade == 5.00 else 'Passed'}")

def clear_fields():
    name_entry.delete(0, tk.END)
    grade_entry.delete(0, tk.END)
    for label in (result_name, result_grade, result_equivalent, result_status):
        label.config(text="")
    name_entry.focus()

root = tk.Tk()
root.title("College Grade Equivalent Calculator")
root.geometry("480x520")
root.resizable(False, False)
root.configure(bg="#f2efff")

tk.Label(root, text="COLLEGE GRADE CALCULATOR",
         font=("Arial", 17, "bold"), bg="#f2efff",
         fg="#4b2e83").pack(pady=(25, 8))
tk.Label(root, text="Enter your name and college grade",
         font=("Arial", 10), bg="#f2efff",
         fg="#555555").pack(pady=(0, 22))

form = tk.Frame(root, bg="white", padx=25, pady=22)
form.pack(padx=30, fill="x")

tk.Label(form, text="Student Name", font=("Arial", 10, "bold"),
         bg="white", fg="#333333").pack(anchor="w")
name_entry = tk.Entry(form, font=("Arial", 12), relief="solid", bd=1)
name_entry.pack(fill="x", ipady=7, pady=(6, 16))

tk.Label(form, text="College Grade (e.g. 1.00)", font=("Arial", 10, "bold"),
         bg="white", fg="#333333").pack(anchor="w")
grade_entry = tk.Entry(form, font=("Arial", 12), relief="solid", bd=1)
grade_entry.pack(fill="x", ipady=7, pady=(6, 18))

buttons = tk.Frame(form, bg="white")
buttons.pack(fill="x")
tk.Button(buttons, text="Calculate", command=calculate_grade,
          font=("Arial", 10, "bold"), bg="#6c4ab6", fg="white",
          activebackground="#563695", activeforeground="white",
          relief="flat", cursor="hand2").pack(
              side="left", expand=True, fill="x", padx=(0, 6), ipady=7)
tk.Button(buttons, text="Clear", command=clear_fields,
          font=("Arial", 10, "bold"), bg="#e6e0f5", fg="#4b2e83",
          activebackground="#d7cbed", relief="flat",
          cursor="hand2").pack(
              side="left", expand=True, fill="x", padx=(6, 0), ipady=7)

results = tk.Frame(root, bg="#e5def5", padx=20, pady=17)
results.pack(padx=30, pady=20, fill="x")
tk.Label(results, text="CALCULATION RESULT", font=("Arial", 11, "bold"),
         bg="#e5def5", fg="#4b2e83").pack(anchor="w", pady=(0, 10))

result_name = tk.Label(results, text="", font=("Arial", 10),
                       bg="#e5def5", fg="#333333", anchor="w")
result_name.pack(fill="x", pady=3)
result_grade = tk.Label(results, text="", font=("Arial", 10),
                        bg="#e5def5", fg="#333333", anchor="w")
result_grade.pack(fill="x", pady=3)
result_equivalent = tk.Label(results, text="", font=("Arial", 10, "bold"),
                             bg="#e5def5", fg="#4b2e83", anchor="w")
result_equivalent.pack(fill="x", pady=3)
result_status = tk.Label(results, text="", font=("Arial", 10, "bold"),
                         bg="#e5def5", fg="#333333", anchor="w")
result_status.pack(fill="x", pady=3)

tk.Label(root,
         text="Sample grading equivalents only. Confirm your school's official scale.",
         font=("Arial", 8), bg="#f2efff", fg="#666666",
         wraplength=420).pack(pady=(0, 10))

name_entry.focus()
root.mainloop()
