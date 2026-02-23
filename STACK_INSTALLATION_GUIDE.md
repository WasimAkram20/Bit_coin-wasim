# Stack Installation Bundle

This guide provides detailed, step-by-step instructions on how to download and install the specific technologies used in this Bitcoin Prediction project: **Flask**, **Pandas**, **NumPy**, and **yfinance**.

## Prerequisites: Python

Before installing these libraries, you must have Python installed. The error `'pip' is not recognized` means Python is not fully set up in your system's PATH.

### 1. Download & Install Python
1.  Go to [python.org/downloads](https://www.python.org/downloads/).
2.  Click **Download Python 3.x.x** (latest version).
3.  **IMPORTANT**: When the installer opens, check the box **"Add Python to PATH"** at the bottom.
4.  Click **Install Now**.

### 2. Verify Installation
Open a NEW Command Prompt (cmd) or PowerShell window and type:
```bash
python --version
```
If it shows a version number, you are ready.

---

## Installing the Stack

We will use `pip`, Python's package installer, to download these libraries from the internet.

### Option A: The "One-Shot" Command (Easiest)
If you just want everything installed at once, run this single command in your terminal:

```bash
pip install flask pandas numpy yfinance
```

*If that fails with "pip not recognized", try:*
```bash
python -m pip install flask pandas numpy yfinance
```

---

### Option B: Individual Installation (Step-by-Step)

Here is how to install each component one by one, with an explanation of what is happening.

#### 1. Install Flask
**Command:**
```bash
pip install flask
```
**Explanation:** This downloads the **Flask** framework. It allows your Python code to start a web server (`app.py`) aimed at port 5000, so you can see your dashboard in a browser.

#### 2. Install Pandas
**Command:**
```bash
pip install pandas
```
**Explanation:** This installs **Pandas**, the data analysis library. We use it to read the CSV file (`bitcoin_data.csv`) and organize the time-series data (dates and prices) into a structured table format that Python can easily manipulate.

#### 3. Install NumPy
**Command:**
```bash
pip install numpy
```
**Explanation:** This installs **NumPy** (Numerical Python). It is essential for the "Angular Reflection" (GAF) algorithm. It handles the complex math, such as converting price arrays into matrices and performing trigonometric operations (`arccos`, `cos`) efficiently.

#### 4. Install yfinance
**Command:**
```bash
pip install yfinance
```
**Explanation:** This installs **Yahoo Finance** downloader. It connects to Yahoo's public API to fetch the latest historical market data for Bitcoin (BTC-USD), so you don't feature empty charts.

---

## Verifying the Stack
To make sure everything is installed correctly, run this quick check in your terminal:

```bash
python -c "import flask, pandas, numpy, yfinance; print('All packages installed successfully!')"
```
If you see the message **"All packages installed successfully!"**, you are ready to run the project!
