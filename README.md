# 🐍 Personal Introduction Program

## 📌 Project Overview
This project is part of **Week 1: Python Basics** internship task. The goal
was to learn core Python fundamentals — variables, data types, string
operations, and basic input/output — and apply them by building a simple
**Personal Introduction Program**.

The program asks the user for their **name**, **age**, and **favorite
hobby**, then displays a friendly, personalized welcome message using
Python's `input()`, variables, and f-strings.

### Objectives
- Understand how a Python program runs step by step
- Practice using variables to store different types of data (strings, integers)
- Use `input()` to collect data from a user
- Use `print()` and f-strings to display formatted output

---

## ⚙️ Setup and Installation Instructions

### 1. Install Python
- **Windows:** Download the installer from [python.org/downloads](https://www.python.org/downloads/), run it, and check **"Add Python to PATH"** during installation.
- **macOS:** Install via [python.org](https://www.python.org/downloads/) or run `brew install python3` (if Homebrew is installed).
- **Linux:** Most distros come with Python pre-installed. If not: `sudo apt install python3`

### 2. Verify Installation
Open a terminal / command prompt and run:
```bash
python --version
# or
python3 --version
```
You should see something like `Python 3.x.x`.

### 3. Get the Project
```bash
git clone <your-repo-url>
cd personal-intro-project
```

### 4. Install Dependencies
This project only uses Python's built-in features, so no external
libraries are required.
```bash
pip install -r requirements.txt
```

### 5. Run the Program
```bash
python personal_intro.py
```

---

## 📁 Code Structure
```
personal-intro-project/
│
├── README.md            # Project documentation (this file)
├── personal_intro.py     # Main Python program
├── requirements.txt      # Project dependencies (none needed, kept for structure)
└── screenshot.png        # Screenshot of the program running
```

### Explanation of `personal_intro.py`
| Section              | What it does                                            |
|-----------------------|------------------------------------------------------------|
| Step 1                | Collects `name`, `age`, and `hobby` using `input()`        |
| Step 2                | Converts `age` from a string to an integer using `int()`   |
| Step 3                | Prints a personalized welcome message using f-strings      |

---

## 🧠 Technical Details

### Concepts Used
| Concept              | Where it's used                                   |
|-----------------------|-----------------------------------------------------|
| Variables             | Storing `name`, `age`, and `hobby`                   |
| `input()`             | Collecting user responses from the terminal           |
| Type conversion        | Converting `age` from string to integer (`int()`)     |
| Strings & f-strings    | Building the personalized welcome message              |
| `print()`             | Displaying formatted, friendly output                  |

### How the Program Meets the Technical Requirements
- ✅ Uses `input()` to get user information (name, age, hobby)
- ✅ Uses variables to store the answers
- ✅ Uses `print()` to display the welcome message
- ✅ Includes 3 questions (name, age, hobby)
- ✅ Output is friendly and welcoming, using emojis and clear formatting

### Program Flow (Algorithm)
1. Prompt the user for their name, age, and hobby.
2. Convert `age` to an integer so it can be used in calculations if needed.
3. Print a friendly, formatted welcome message using f-strings.

---

## 🧪 Testing Evidence

### Sample Test Run
**Input:**
```
What is your name? Paras Ahuja
How old are you? 24
What is your favorite hobby? coding
```

**Output:**
```
🎉 Welcome Paras Ahuja! 🎉
You are 24 years old and you love coding.
```

### Edge Cases Considered
- Non-numeric age input would raise a `ValueError` when converted with
  `int()`. For this beginner-level project, the user is expected to enter
  a valid number; this could be improved later with a `try/except` block
  for input validation.
- Each `input()` prompt must be answered one at a time, in order — the
  program pauses at each question until the user types a response and
  presses Enter.

---

## 📸 Screenshots
See `screenshot.png` for a screenshot of the program running successfully
in the terminal, showing both the user's input and the final welcome
message.

---

## 💭 What I Learned
Through this project, I learned:
- How Python scripts execute sequentially, line by line.
- How to declare and use variables of different data types (strings, integers).
- How `input()` always returns a string, and why type conversion (`int()`)
  matters when working with numeric user input.
- How to use f-strings for clean, readable string formatting.
- How to structure a small project professionally with clear documentation,
  organized code, and a proper README.

---

## 👤 Author
**Paras Ahuja** — Week 1 Python Basics Internship Task