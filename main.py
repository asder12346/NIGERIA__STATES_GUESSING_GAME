import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

# Sample coordinates for 5 states (x, y on the image)
state_coords = {
    "lagos": (77, 368),
    "kano": (252, 131),
    "rivers": (191, 453),
    "kaduna": (213, 191),
    "abia": (212, 416),
    "sokoto": (130, 56,),
    "cross rivers": (253, 406),
    "plateau": (277, 265),
    "taraba": (311, 314),
    "adamawa":(392, 219),
    "borno": (420, 94),
    "yobe": (355, 107),
    "enugu": (204, 360 ),
    "kastina": (213, 81),
    "niger": (169, 219),
    "nasarawa": (227, 278),
    "abuja": (193, 267),
    "bayelsa": (165, 449),
    "kogi": (192, 320),
    "edo": (153, 355),
    "oyo": (70, 294),
    "kebbi": (82, 115),
    "ondo": (115, 357),
    "ekiti": (128, 314),
    "delta": (157, 416),
    "ogun": (61, 338),
    "akwa ibom": (224, 447),
    "anambara": (187, 390),
    "bauchi": (294, 193),
    "benue": (265, 331),
    "ebonyi": (223, 386),
    "gombe":(341, 195),
    "imo": (190, 416),
    "jigawa": (275, 98),
    "kwara": (102, 249),
    "osun": (108, 322),
    "zamfara": (163, 107),
}

guessed_states = set()

# Main app
class NigeriaMapGuessApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Nigeria Map Guess Game")
        self.root.geometry("600x600")

        # Load map image
        self.img = Image.open("ng-07.png")
        self.img = self.img.resize((500, 500), Image.LANCZOS)
        self.tk_img = ImageTk.PhotoImage(self.img)

        # Canvas for map
        self.canvas = tk.Canvas(root, width=500, height=500)
        self.canvas.pack(pady=10)
        self.canvas.create_image(0, 0, anchor=tk.NW, image=self.tk_img)

        # Entry and button
        self.entry = tk.Entry(root, font=("Arial", 14))
        self.entry.pack(pady=5)
        self.entry.bind('<Return>', self.check_state)

        self.button = tk.Button(root, text="Guess State", command=self.check_state)
        self.button.pack(pady=5)

        # Feedback label
        self.feedback = tk.Label(root, text="", font=("Arial", 12))
        self.feedback.pack(pady=5)

    def check_state(self, event=None):
        state = self.entry.get().strip().lower()
        if not state:
            self.feedback.config(text="Please enter a state name.", fg="red")
            return
        if state in guessed_states:
            self.feedback.config(text=f"You already guessed {state.title()}!", fg="orange")
            return
        if state in state_coords:
            x, y = state_coords[state]
            self.canvas.create_text(x, y, text=state.title(), fill="blue", font=("Arial", 8, "bold"))
            guessed_states.add(state)
            self.feedback.config(text=f"Correct! {state.title()} marked.", fg="green")
        else:
            self.feedback.config(text=f"{state.title()} is not in the list or misspelled.", fg="red")
        self.entry.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = NigeriaMapGuessApp(root)
    root.mainloop() 