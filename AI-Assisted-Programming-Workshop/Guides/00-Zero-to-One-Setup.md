# Zero-to-One Setup Guide

**For people who have never used Python or Jupyter.** If you can browse the web, use a mouse, and open files, you can do this.

---

## What You Need

- A computer (Windows, Mac, or Linux)
- Internet connection
- A web browser (Chrome, Edge, Firefox, etc.)
- **That's it.** No prior coding experience required.

---

## Choose Your Path

### Option A: Easiest – Use Google Colab (No Install)

**Best if:** You want to try the workshop without installing anything on your computer.

1. Go to [Google Colab](https://colab.research.google.com/)
2. Sign in with your Google account
3. Open the [Colab Quick Start](Colab-Quick-Start.md) guide
4. Click the Colab link for the notebook you want to run
5. Run the cells by clicking the play button or pressing Shift+Enter

**You're done.** No Python, no pip, no terminal. Colab runs everything in the cloud.

---

### Option B: Run Locally on Your Computer

**Best if:** You want to work offline or keep everything on your own machine.

Follow the steps below. Take your time. If something doesn't work, check the Troubleshooting section at the end.

---

## Step 1: What is Python?

Python is a programming language – a way to give instructions to a computer. Many AI tools are built with Python. You don't need to learn to "speak" Python; we'll run pre-written code. Think of it like using a recipe: you follow the steps, and the computer does the work.

---

## Step 2: Install Python

1. Go to [python.org/downloads](https://www.python.org/downloads/)
2. Click the big yellow button that says "Download Python 3.x.x"
3. Run the installer
4. **Important:** On the first screen, check the box that says **"Add Python to PATH"**. This lets your computer find Python when you need it.
5. Click "Install Now" and wait for it to finish
6. Click "Close"

**To verify:** Open a terminal (see Step 3) and type `python --version`. You should see something like `Python 3.11.0`. If you see "command not found" or similar, Python may not be in your PATH – try reinstalling and make sure "Add to PATH" was checked.

---

## Step 3: What is a Terminal (or Command Prompt)?

The terminal is a window where you type text commands instead of clicking. It's how you tell the computer to run Python and Jupyter.

**How to open it:**
- **Windows:** Press the Windows key, type `cmd` or `PowerShell`, press Enter
- **Mac:** Press Command+Space, type `Terminal`, press Enter
- **Linux:** Press Ctrl+Alt+T or search for "Terminal"

You'll see a window with a blinking cursor. Type your command and press Enter.

---

## Step 4: Install Jupyter

Jupyter lets you run code in small blocks called "cells" and see results right away. It's like a document where you can mix instructions and live code.

1. Open your terminal (see Step 3)
2. Type this and press Enter:
   ```
   pip install jupyter
   ```
   **What is pip?** Pip is the tool that installs Python packages (add-on tools). It comes with Python. When you run `pip install jupyter`, you're saying "install the Jupyter tool."

3. Wait for it to finish. You may see a lot of text scrolling. When you get your cursor back (and no red error messages), it's done.

---

## Step 5: Get the Workshop Files

You need the workshop folder on your computer. If you received a ZIP file:

1. Download the ZIP
2. Right-click it and choose "Extract" or "Extract All"
3. Choose a folder (e.g., Desktop or Documents)
4. Open the extracted folder – you should see `Phase1-Foundation`, `Phase2-AI-ML-Fundamentals`, etc.

If you're using Git: open a terminal in the folder where you want the workshop, then run `git clone` with the repository URL (your instructor or README will provide this).

---

## Step 6: Install Workshop Dependencies

The workshop uses extra Python packages (LangChain, etc.). Install them:

1. Open a terminal
2. Navigate to the workshop folder. For example:
   - `cd Desktop\AI-Assisted-Programming-Workshop` (Windows)
   - `cd ~/Desktop/AI-Assisted-Programming-Workshop` (Mac/Linux)
3. Run:
   ```
   pip install -r requirements.txt
   ```
4. Wait for it to finish (may take several minutes the first time)

---

## Step 7: Get an API Key (For AI-Powered Notebooks)

Some notebooks call AI services (like OpenAI's GPT). To use them, you need an **API key** – a secret code that proves you're allowed to use the service. Think of it like a password.

1. Go to [platform.openai.com](https://platform.openai.com/)
2. Sign up or log in
3. Go to API keys (usually under your account or "Developers")
4. Create a new key
5. Copy it and save it somewhere safe. You won't be able to see it again.

**Cost:** OpenAI charges per use. For learning, use `gpt-4o-mini` in the notebooks – it's much cheaper. A few dollars can cover many experiments.

---

## Step 8: Create a .env File

The `.env` file stores your API key so the notebooks can use it without you typing it every time.

1. Open a text editor (Notepad, TextEdit, VS Code, etc.)
2. Create a new file
3. Type exactly this (replace `your_key_here` with your actual key):
   ```
   OPENAI_API_KEY=your_key_here
   ```
4. Save the file as `.env` (including the dot) in the **workshop root folder** – the same folder that contains `Phase1-Foundation`, `README.md`, etc.

**Note:** Some editors try to add `.txt` at the end. The file must be named `.env` with nothing after it. On Windows, you may need to save as "All Files" and type `.env` in the name.

---

## Step 9: Run Jupyter

1. Open a terminal
2. Navigate to the workshop folder (same as Step 6)
3. Type:
   ```
   jupyter notebook
   ```
4. A browser window should open with the Jupyter interface. You'll see the workshop folders.
5. Click a folder (e.g., `Phase1-Foundation`), then click a notebook (e.g., `01.01-Python-Fluency.ipynb`)
6. To run a cell: click it, then press **Shift+Enter** or click the Run button (play icon)

---

## Troubleshooting

| If you see... | Try this... |
|---------------|-------------|
| `python` or `pip` not found | Reinstall Python and check "Add Python to PATH". Restart your terminal after installing. |
| `ModuleNotFoundError` when running a notebook | Make sure you ran `pip install -r requirements.txt` from the workshop folder. Restart the Jupyter kernel (Kernel → Restart) and run the cells again. |
| `AuthenticationError` or "Invalid API key" | Check that your `.env` file is in the workshop root folder, has the correct key (no extra spaces), and is named `.env`. Restart the Jupyter kernel. |
| Jupyter opens but in the wrong folder | In the terminal, `cd` to the workshop folder first, then run `jupyter notebook`. |
| A cell runs forever or freezes | Some cells call the internet. Check your connection. If it's an AI call, check your API key and that you have credits. |
| "Kernel not found" or similar | In Jupyter, go to Kernel → Change Kernel → Python 3. If no Python appears, reinstall Jupyter with `pip install jupyter`. |

---

## Next Steps

- Read the [Glossary](GLOSSARY.md) to learn any new terms
- Choose your [Learning Path](LEARNING-PATHS.md) – Understand (no code) or Hands-On (full)
- Start with [Phase 1](WORKSHOP-MAP.md) or jump to [START-HERE](../START-HERE.md)
