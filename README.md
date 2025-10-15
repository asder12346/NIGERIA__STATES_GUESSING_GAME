# Nigeria States Guessing Game

A Flask web application that allows users to guess the names of Nigerian states and see them marked on a map.

## About the App

This interactive game helps users learn the locations of Nigerian states by guessing their names. When a correct state name is entered, the app marks it on the Nigeria map at the correct location. The game prevents duplicate guesses and provides feedback for incorrect entries.

## Features

- Interactive Nigeria map
- Real-time feedback on guesses
- Visual marking of correctly guessed states
- Duplicate guess prevention
- Responsive web design

## Prerequisites

- Python 3.6 or higher
- pip (Python package installer)

## How to Run the App

### Method 1: Using Virtual Environment (Recommended)

1. **Create a virtual environment:**
   ```bash
   python -m venv .venv
   ```

2. **Activate the virtual environment:**
   
   On Windows (Command Prompt):
   ```cmd
   .venv\Scripts\activate
   ```
   
   On Windows (PowerShell):
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   
   On macOS/Linux:
   ```bash
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   python app.py
   ```

5. **Open your browser and navigate to:**
   ```
   http://127.0.0.1:5000
   ```

### Method 2: Direct Installation

1. **Install dependencies directly:**
   ```bash
   pip install Flask Pillow
   ```

2. **Run the application:**
   ```bash
   python app.py
   ```

3. **Open your browser and navigate to:**
   ```
   http://127.0.0.1:5000
   ```

## Troubleshooting

### Windows PowerShell Execution Policy

If you encounter an error when trying to activate the virtual environment in PowerShell:

1. **Change the execution policy:**
   ```powershell
   Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
   ```

2. **Activate the virtual environment:**
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

### Python Not Found

If `python` command is not recognized:

1. Try using `py` instead:
   ```bash
   py -m venv .venv
   py -m pip install -r requirements.txt
   py app.py
   ```

2. Or use the full path to Python:
   ```bash
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   .\.venv\Scripts\python.exe app.py
   ```

### Command Separator Issues in PowerShell

If you encounter issues with the `&&` command separator in PowerShell:

1. Run commands separately:
   ```powershell
   cd "c:\Users\Cornelius Teemarmerh\Desktop\NIGERIA__STATES_GUESSING_GAME"
   python app.py
   ```

2. Or use semicolons instead:
   ```powershell
   cd "c:\Users\Cornelius Teemarmerh\Desktop\NIGERIA__STATES_GUESSING_GAME"; python app.py
   ```

### Port Already in Use

If you get an error that port 5000 is already in use:

1. Find and terminate the process using port 5000:
   ```powershell
   Get-NetTCPConnection -LocalPort 5000
   ```
   
2. Or run the app on a different port:
   ```python
   # In app.py, change the last lines to:
   if __name__ == '__main__':
       app.run(debug=True, port=5001)
   ```

### Missing Static Files

If the Nigeria map doesn't load:

1. Ensure the [static/ng-07.png](file:///C:/Users/Cornelius%20Teemarmerh/Desktop/NIGERIA__STATES_GUESSING_GAME/static/ng-07.png) file exists
2. Check that the file permissions allow reading
3. Verify the path in the HTML template is correct:
   ```html
   <img id="map-img" src="/static/ng-07.png" alt="Nigeria Map">
   ```

## How to Play

1. Open the application in your web browser
2. Type the name of a Nigerian state in the input field
3. Click "Guess State" or press Enter
4. If correct, the state name will appear on the map at its location
5. Continue guessing until you've identified all states

## Project Structure

```
NIGERIA_STATES_GUESSING_GAME/
├── app.py                 # Main Flask application
├── game_logic.py          # Game logic and state validation
├── coord_picker.py        # Coordinate selection tool
├── requirements.txt       # Python dependencies
├── README.md              # This file
├── ng-07.png              # Nigeria map image
├── static/                # Static files directory
│   └── ng-07.png          # Nigeria map image
└── templates/             # HTML templates directory
    └── index.html         # Main game interface
```

## Dependencies

- Flask: Web framework for the application
- Pillow: Python Imaging Library (used for image processing)

## Supported Platforms

This application can run on:
- Windows (7, 8, 10, 11)
- macOS
- Linux

As long as Python 3.6+ is installed, the app should work correctly.

## Development

To modify the application:

1. Edit [app.py](file:///C:/Users/Cornelius%20Teemarmerh/Desktop/NIGERIA__STATES_GUESSING_GAME/app.py) for Flask routes and application logic
2. Edit [game_logic.py](file:///C:/Users/Cornelius%20Teemarmerh/Desktop/NIGERIA__STATES_GUESSING_GAME/game_logic.py) for game-specific functionality
3. Modify [templates/index.html](file:///C:/Users/Cornelius%20Teemarmerh/Desktop/NIGERIA__STATES_GUESSING_GAME/templates/index.html) for frontend changes
4. Update styles in the `<style>` section of the HTML file

## License

This project is open source and available under the MIT License.