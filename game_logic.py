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
    "katsina": (213, 81),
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

def check_state(state):
    state = state.strip().lower()
    if not state:
        return {"status": "empty", "message": "Please enter a state name."}
    if state in guessed_states:
        return {"status": "duplicate", "message": f"You already guessed {state.title()}!"}
    if state in state_coords:
        guessed_states.add(state)
        return {"status": "correct", "message": f"Correct! {state.title()} marked.", "coords": state_coords[state], "state": state.title()}
    else:
        return {"status": "incorrect", "message": f"{state.title()} is not in the list or misspelled."}
