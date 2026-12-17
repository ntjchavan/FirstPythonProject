# FirstPythonProject
First Python Project

# Create the Virtual Environment
python -m venv .venv

# Activate the new environment (powershell):
.\.venv\Scripts\Activate.ps1

# Activate the new environment (Command Prompt):
.venv\Scripts\activate.bat

# ----------- Active the environment daily process ---------------

How to Skip Doing It Manually Every Day

• Use VS Code's Play Button: Once you select .venv as your interpreter in VS Code (Ctrl + Shift + P -> Python: Select Interpreter), clicking the Run (▶) button at the top right of your editor automatically uses .venv—even if you haven't manually activated it in the terminal.
• Enable Auto-Activation in VS Code: VS Code can automatically activate .venv whenever you open a new integrated terminal:
	1. Press Ctrl + Shift + P and open Preferences: Open User Settings (JSON).
	2. Add this line inside the curly braces {}: 
        "python.terminal.activateEnvironment": true


# ---------------------- AI 103 required package ------------------------
pip install scikit-learn
pip install tiktoken
pip install sentence-transformers
pip install openai

python -m pip install requests
python -m pip install httpx
python -m pip install openai
python -m pip install python-dotenv
