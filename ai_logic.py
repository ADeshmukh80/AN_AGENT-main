import subprocess
import math
import os
import datetime
import ctypes
import pyttsx3
import random
import webbrowser
import psutil
import pyautogui
import shutil
import re
from sympy import symbols, Eq, solve

# Initialize text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def process_input(user_input):
    user_input = user_input.lower().replace('\u00a0', ' ').strip()

    # Respond to greetings
    if "hello" in user_input or "hi" in user_input:
        return "Hello! I’m AN, your assistant. How can I help you?"

    # Handle date and time queries
    if "time" in user_input:
        return f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}."
    if "date" in user_input:
        return f"Today's date is {datetime.datetime.now().strftime('%Y-%m-%d')}."

    # Handle math expressions
    if any(op in user_input for op in ["+", "-", "*", "/", "^"]):
        try:
            result = eval(user_input.replace("^", "**"))
            return f"The result is: {result}"
        except Exception as e:
            pass  # fallback to other checks

    # Solve equations
    if "solve" in user_input:
        return solve_equation(user_input)

    # Check prime number
    if "prime" in user_input:
        return check_prime(user_input)

    # Factorial
    if "factorial" in user_input:
        return calculate_factorial(user_input)

    # Trigonometric functions
    if "sin" in user_input or "cos" in user_input or "tan" in user_input:
        return calculate_trigonometry(user_input)

    # Programming tasks
    if "code" in user_input or "write" in user_input:
        return write_code(user_input)

    # Open folders or files
    if "open file" in user_input or "open folder" in user_input:
        return open_file_or_folder(user_input)

    # Search Google
    if "search" in user_input:
        return search_google(user_input)

    # Take a screenshot
    if "screenshot" in user_input:
        return take_screenshot()

    # Lock the screen
    if "lock screen" in user_input:
        return lock_screen()

    # Empty the Recycle Bin
    if "empty recycle bin" in user_input:
        return empty_recycle_bin()

    # Get system info
    if "system info" in user_input or "cpu" in user_input or "ram" in user_input:
        return get_system_info()

    # Random joke
    if "joke" in user_input:
        return tell_joke()

    return "I'm sorry, I didn't understand that. Can you rephrase?"

# Function to solve equations
def solve_equation(user_input):
    try:
        user_input = user_input.replace("solve", "").replace("=", "==")
        user_input = re.sub(r'\s+', '', user_input)

        x = symbols('x')
        if "==" not in user_input:
            return "Please provide a valid equation like: solve 2x+3=7"

        lhs, rhs = user_input.split("==")

        # Handle implicit multiplication like 2x -> 2*x
        lhs = re.sub(r'(\d)(x)', r'\1*\2', lhs)
        rhs = re.sub(r'(\d)(x)', r'\1*\2', rhs)

        equation = Eq(eval(lhs), eval(rhs))
        solution = solve(equation)

        return f"The solution is: x = {solution[0]}"
    except Exception as e:
        return f"Could not solve the equation. Error: {e}"

# Function to check if a number is prime
def check_prime(user_input):
    try:
        match = re.search(r'\d+', user_input)
        if not match:
            return "Please include a number to check."
        number = int(match.group())
        if number < 2:
            return f"{number} is not a prime number."
        for i in range(2, int(math.sqrt(number)) + 1):
            if number % i == 0:
                return f"{number} is not a prime number."
        return f"{number} is a prime number."
    except Exception as e:
        return f"Could not process the prime check. Error: {e}"

# Function to calculate factorial
def calculate_factorial(user_input):
    try:
        match = re.search(r'\d+', user_input)
        if not match:
            return "Please include a number to calculate factorial."
        number = int(match.group())
        if number < 0:
            return "Factorial is not defined for negative numbers."
        return f"The factorial of {number} is {math.factorial(number)}."
    except Exception as e:
        return f"Could not calculate factorial. Error: {e}"

# Function to calculate trigonometric functions
def calculate_trigonometry(user_input):
    try:
        match = re.search(r'(\d+(\.\d+)?)', user_input)
        if not match:
            return "Please provide an angle to calculate."
        angle = float(match.group())
        if "sin" in user_input:
            return f"The sine of {angle} degrees is {math.sin(math.radians(angle)):.4f}."
        elif "cos" in user_input:
            return f"The cosine of {angle} degrees is {math.cos(math.radians(angle)):.4f}."
        elif "tan" in user_input:
            return f"The tangent of {angle} degrees is {math.tan(math.radians(angle)):.4f}."
    except Exception as e:
        return f"Could not calculate trigonometric function. Error: {e}"

# Function to write code based on user input
def write_code(user_input):
    code_snippets = {
        "prime": '''def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True
print(is_prime(7))''',
        "factorial": '''def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
print(factorial(5))'''
    }
    for task in code_snippets:
        if task in user_input:
            return f"Here's the code:\n{code_snippets[task]}"
    return "I can write code for prime checking and factorial calculation."

# Function to open files or folders
# Function to open files or folders
def open_file_or_folder(user_input):
    try:
        # Remove 'open file' or 'open folder' part from the input
        path = user_input.replace("open file", "").replace("open folder", "").strip()

        # Check if the path exists and open it
        if os.path.exists(path):
            subprocess.Popen(f'explorer "{path}"')
            return f"Opening {path}..."
        else:
            return f"Could not find the file or folder: {path}"
    except Exception as e:
        return f"Could not open the file or folder. Error: {e}"


# Function to search Google
def search_google(user_input):
    query = re.sub(r"search( on google| google|)", "", user_input).strip()
    if query:
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Searching Google for: {query}"
    return "Please provide a search query."

# Function to take a screenshot
def take_screenshot():
    try:
        screenshot = pyautogui.screenshot()
        screenshot.save("screenshot.png")
        return "Screenshot taken and saved as 'screenshot.png'."
    except Exception as e:
        return f"Could not take a screenshot. Error: {e}"

# Function to lock the screen
def lock_screen():
    try:
        ctypes.windll.user32.LockWorkStation()
        return "Screen locked."
    except Exception as e:
        return f"Could not lock the screen. Error: {e}"

# Function to empty the Recycle Bin
def empty_recycle_bin():
    try:
        if os.name == 'nt':
            import winshell
            winshell.recycle_bin().empty(confirm=False, show_progress=False, sound=True)
            return "Recycle bin emptied."
        return "This task is only available on Windows."
    except Exception as e:
        return f"Could not empty the Recycle Bin. Error: {e}"

# Function to get system info
def get_system_info():
    try:
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent
        return f"CPU usage: {cpu}%\nRAM usage: {ram}%"
    except Exception as e:
        return f"Could not fetch system info. Error: {e}"

# Function to tell a joke
def tell_joke():
    jokes = [
        "Why don’t skeletons fight each other? They don’t have the guts.",
        "Why did the programmer quit his job? Because he didn’t get arrays.",
        "Why do programmers prefer dark mode? Because light attracts bugs!"
    ]
    return random.choice(jokes)

