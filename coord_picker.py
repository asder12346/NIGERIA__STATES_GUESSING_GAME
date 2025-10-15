import tkinter as tk
from PIL import Image, ImageTk

states = {}
state_counter = 0

def get_coords(event):
    global state_counter
    x, y = event.x, event.y
    print(f"Clicked at: x={x}, y={y}")
    
    # Increment the counter and use it as the key
    state_counter += 1
    state_key = state_counter

    state_name = input(f"Enter state name for coordinate pair {state_key}: ").strip().lower()
    if state_name:
        states[state_key] = (state_name, (x, y)) # Store as (state_name, (x, y))
        print(f"Current states dictionary: {states}")

# Main app
root = tk.Tk()
root.title("Coordinate Picker")
root.geometry("600x600")

# Load map image
img = Image.open("ng-07.png")
img = img.resize((500, 500), Image.LANCZOS)
tk_img = ImageTk.PhotoImage(img)

# Canvas for map
canvas = tk.Canvas(root, width=500, height=500)
canvas.pack(pady=10)
canvas.create_image(0, 0, anchor=tk.NW, image=tk_img)

# Bind mouse click event
canvas.bind("<Button-1>", get_coords)

info_label = tk.Label(root, text="Click on the map to get coordinates and enter state name.", font=("Arial", 12))
info_label.pack(pady=5)

root.mainloop() 