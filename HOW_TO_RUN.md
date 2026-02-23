# How to Run This Project (Complete Beginner Guide)

This guide will walk you through running the project step by step using the **terminal** (Command Prompt or PowerShell on Windows).

---

## 📌 Before You Start

Make sure you have **Python** installed. To check, open a terminal and type:
```
python --version
```
If you see something like `Python 3.10.x`, you're good. If not, download Python from [python.org](https://www.python.org/downloads/) and **check "Add Python to PATH"** during installation.

---

## Step 1: Open the Terminal

- Press `Windows + R`, type `cmd`, and press Enter.
  **OR**
- Open **VS Code**, press `` Ctrl + ` `` (backtick key) to open the built-in terminal.

---

## Step 2: Navigate to the Project Folder

Type this command to go to the project folder:
```
cd C:\wasim-project\py_project_w
```

> 💡 **What does `cd` mean?** It stands for "Change Directory" — it moves you into a folder.

---

## Step 3: Install Python Packages (One-Time Only)

The backend needs some libraries to work. Install them by running:
```
pip install -r backend/requirements.txt
```

If the above gives an error like `'pip' is not recognized`, try:
```
python -m pip install -r backend/requirements.txt
```

> 💡 This installs: Flask (web server), Pandas (data handling), NumPy (math), yfinance (Bitcoin data downloader)

**You only need to do this ONCE.** After the first time, skip this step.

---

## Step 4: Run the Backend (Python Server)

### 4a. Fetch Bitcoin Data
```
python backend/utils.py
```
- **What it does:** Downloads the latest 1 year of Bitcoin price data from Yahoo Finance.
- **What you'll see:** `Fetching data for BTC-USD...` then `Data saved to ...\bitcoin_data.csv`
- **You only need to do this once** (or again if you want fresh/updated data).

### 4b. Start the Server
```
python backend/app.py
```
- **What it does:** Starts a local web server on your computer.
- **What you'll see:**
  ```
  Data loaded: 365 rows, columns: ['Date', 'Close', 'High', 'Low', 'Open', 'Volume']
   * Running on http://127.0.0.1:5000
   * Debug mode: on
  ```
- ⚠️ **Keep this terminal window open!** If you close it, the server stops.

---

## Step 5: Run the Frontend (Open the Dashboard)

The frontend does NOT need a separate command. It is served automatically by the backend.

Simply **open your web browser** (Chrome, Edge, Firefox) and go to:
```
http://127.0.0.1:5000
```

> 💡 **What is 127.0.0.1:5000?** It means "this computer, port 5000". The Flask server is running on your own machine.

You should now see the **Bitcoin Angular Reflection Dashboard** with:
- 📈 A price chart (last 365 days)
- 🔮 A trend prediction (UP or DOWN)
- 🟩 A colorful GAF heatmap

---

## Step 6: Stop the Server

When you're done, go back to the terminal where the server is running and press:
```
Ctrl + C
```
This stops the server.

---

## Quick Reference (All Commands in Order)

```
cd C:\wasim-project\py_project_w          ← Go to project folder
pip install -r backend/requirements.txt   ← Install packages (first time only)
python backend/utils.py                   ← Download Bitcoin data (first time only)
python backend/app.py                     ← Start the server
```
Then open browser → `http://127.0.0.1:5000`

---

## One-Click Run (Alternative)

Instead of typing all commands, you can double-click the `run.bat` file in the project folder. It runs the server automatically.

---

## Common Problems & Fixes

| Problem | Fix |
|---|---|
| `'python' is not recognized` | Reinstall Python and check **"Add Python to PATH"** |
| `'pip' is not recognized` | Use `python -m pip install ...` instead |
| `ModuleNotFoundError` | You forgot Step 3. Run `pip install -r backend/requirements.txt` |
| `No data found` | Check internet connection. yfinance needs internet. |
| Browser shows "This site can't be reached" | The server isn't running. Go back to Step 4b. |
| `Address already in use` | Another program is using port 5000. Close it, or change `port=5000` to `port=5001` in `backend/app.py` |

---

*💡 Remember: The backend (Python) must be running in the terminal for the frontend (browser) to work. They work together!*
