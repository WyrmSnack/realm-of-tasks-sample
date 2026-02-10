# Colab Quick Start – No Install Needed

Run the workshop notebooks in your browser with **Google Colab**. No Python, no terminal, no local setup.

---

## What is Colab?

Google Colab is a free service that lets you run Jupyter notebooks in the cloud. You don't install anything – you just open a link, sign in with Google, and run the cells.

---

## How to Use Colab

1. **Sign in:** Go to [colab.research.google.com](https://colab.research.google.com/) and sign in with your Google account.

2. **Open a notebook:** You can either:
   - Upload a notebook file from the workshop (File → Upload notebook)
   - Or use a Colab link if one is provided (see below)

3. **Run cells:** Click a cell once to select it, then press **Shift+Enter** or click the play icon (▶) to run it. Cells run in order.

4. **API keys:** For notebooks that call AI services, you'll need to add your API key. The first cell of such notebooks often prompts you. You can also run:
   ```
   from getpass import getpass
   import os
   os.environ["OPENAI_API_KEY"] = getpass("Paste your OpenAI key: ")
   ```
   Paste your key when prompted (it won't show as you type). Get a key from [platform.openai.com](https://platform.openai.com/).

5. **Install packages:** Some notebooks need extra packages. The first cell may include:
   ```
   !pip install langchain langchain-openai
   ```
   Run that cell first, wait for it to finish, then run the rest.

---

## Which Notebooks Work in Colab?

Most Phase 2 and Phase 3 notebooks can run in Colab. Phase 1 notebooks use basic Python and work well. Phase 4 and 5 may need minor adjustments (e.g., file paths).

**Recommended Colab notebooks to start:**
- `02.04-Prompt-Engineering` – Learn prompting with minimal setup
- `03.01-Agent-Systems-Design` – Concepts and simple code
- `03.06-Agent-Architecture-Tools` – Build a simple agent (needs API key)

---

## Opening Workshop Notebooks in Colab

**Option 1: Upload**
1. Download the workshop (ZIP or clone)
2. In Colab: File → Upload notebook
3. Select the `.ipynb` file you want (e.g., from `Phase3-Agentic-AI/03.06-Agent-Architecture-Tools.ipynb`)

**Option 2: Open from GitHub (if the workshop is in a repo)**
1. In Colab: File → Open notebook
2. Choose the "GitHub" tab
3. Enter the repository URL and browse to the notebook

**Option 3: Copy to Google Drive**
1. Upload the workshop folder to Google Drive
2. In Colab: File → Open notebook → Google Drive
3. Navigate to the notebook and open it

---

## Colab Tips

- **Runtime:** Colab may disconnect if idle. If you see "Runtime disconnected," run the first few cells again to reconnect.
- **GPU:** For this workshop, you usually don't need a GPU. The default CPU runtime is fine.
- **Saving:** Colab saves to your Google Drive if you've mounted it. Otherwise, download the notebook (File → Download) to keep your changes.
- **Cost:** Colab free tier is usually enough for learning. AI API calls (OpenAI, etc.) are billed separately by those services.

---

## After Colab

If you like the workshop and want to run it locally (offline, faster, more control), follow the [Zero-to-One Setup](00-Zero-to-One-Setup.md) guide.
