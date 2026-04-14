import tkinter as tk

def handle_click(event):
    print(f"Button clicked at X={event.x}, Y={event.y}")

def handle_key(event):
    print(f"Key pressed: {event.char}")

def change_color(event):
    event.widget.config(bg="lightblue")

def reset_color(event):
    event.widget.config(bg="SystemButtonFace")

window = tk.Tk()


label = tk.Label(window, text="Hello, Tkinter!", fg="blue", bg="yellow", padx=10, pady=5)
label.pack()


button = tk.Button(window, text="Click Me", width=15, command=lambda: print("Button clicked!"))
button.pack()

entry = tk.Entry(window)
entry.pack()

current_text = label.cget("text")
print("Current text:", current_text)

current_bg = label.config()["bg"][-1]
print("Current background:", current_bg)

label.config(text="Updated Text", fg="red", font=("Arial", 16))
label["bg"] = "lightgreen"

button.bind("<Button-1>", handle_click)
entry.bind("<Key>", handle_key)
button.bind("<Enter>", change_color)
button.bind("<Leave>", reset_color)

window.mainloop()