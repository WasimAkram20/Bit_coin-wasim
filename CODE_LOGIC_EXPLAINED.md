# code Logic Explained (Easy Version)

This document explains **how the code works** behind the scenes, step-by-step, without getting bogged down in complex math.

## The Big Picture
Imagine this application as a factory line:
1.  **Input**: Raw Bitcoin price data (numbers).
2.  **Processing**: The "Angular Reflection" machine (Math).
3.  **Output**: A colored image (Heatmap) and a prediction (Up/Down).

---

## Part 1: The Backend (The Brain)
Located in `backend/` folder.

### 1. Getting the Data (`utils.py`)
Think of this as the "delivery truck".
-   It asks Yahoo Finance: "Hey, give me the Bitcoin prices for the last year."
-   It saves these prices into a file called `bitcoin_data.csv`.

### 2. The "Angular Reflection" Logic (`model.py`)
This is the core secret sauce. It turns a **Time Series** (a line of prices) into an **Image** (a grid of colors).

**How it works (Simplified):**
1.  **Normalize**: We take the prices (e.g., $40k, $42k) and squash them between -1 and 1.
2.  **Polar Coordinates**: We map these values to angles on a circle. Think of a clock hand moving based on price.
3.  **Gramian Matrix**: We compare every time point with every other time point using trigonometry ($cos(A + B)$).
    -   If prices at day 1 and day 5 are similar, the formula gives a high value (Bright Color).
    -   If they are opposite, it gives a low value (Dark Color).
*Result*: A colorful square grid where patterns represent market behavior.

### 3. The Server (`app.py`)
This is the "waiter" at a restaurant.
-   **Kitchen**: The Python code that calculates everything.
-   **Customer**: The Web Browser.
-   **The Route `/api/predict`**: When the browser asks for a prediction, the waiter runs the `model.py` logic and serves the result back as JSON data.

---

## Part 2: The Frontend (The Face)
Located in `frontend/` folder.

### 1. The Dashboard (`index.html`)
This is the empty skeleton of the page. It has empty boxes waiting for charts.

### 2. The Artist (`script.js`)
This script brings the page to life.
1.  It calls the waiter (`/api/data`) to get price history.
2.  It uses a tool called **Plotly** to draw the blue line chart.
3.  It calls the waiter again (`/api/predict`) to get the "Angular Reflection" matrix.
4.  It paints that matrix as a **Heatmap** (the colorful square at the bottom right).

---

## Summary of Files
-   **`utils.py`**: The Data Fetcher.
-   **`model.py`**: The Math Magician (Transforming numbers to images).
-   **`app.py`**: The Web Server (Connecting everything).
-   **`script.js`**: The Painter (Drawing the charts in your browser).
