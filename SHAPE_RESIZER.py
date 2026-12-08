
import tkinter as tk

colors = ["red", "orange", "gold", "green", "blue", "purple"]
color_index = 0


def draw_circle(value=None):
    """Redraw the circle on the Canvas using the current Scale value."""
    radius = scale.get()
    canvas.delete("all")
    canvas.create_oval(150 - radius, 150 - radius, 150 + radius, 150 + radius,
                       fill=colors[color_index], outline="black", width=2)
    size_label.config(text="Radius = " + str(radius) + " px")


def change_color():
    """Move to the next color in the list, then redraw."""
    global color_index
    color_index = (color_index + 1) % len(colors)
    draw_circle()


root = tk.Tk()
root.title("Shape Resizer")

canvas = tk.Canvas(root, width=300, height=300, bg="white")  
canvas.pack(padx=10, pady=10)

size_label = tk.Label(root, text="") 
tk.Label(root, text="Drag the slider to change the circle size:").pack()
scale = tk.Scale(root, from_=10, to=140, orient=tk.HORIZONTAL,
                 length=260, command=draw_circle)            
scale.set(60)
scale.pack()

size_label.pack(pady=2)
tk.Button(root, text="Change Color", command=change_color).pack(pady=(2, 10))

draw_circle()
root.mainloop()
