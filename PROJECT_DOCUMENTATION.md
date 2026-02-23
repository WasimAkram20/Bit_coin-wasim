# Project Documentation: Bitcoin Market Trend Prediction with Angular Reflection

---

## 1. What is This Project? (Simple Explanation)

Imagine you want to know: **"Will Bitcoin's price go UP or DOWN tomorrow?"**

This project tries to answer that question using a smart technique called **Angular Reflection** (technically called **Gramian Angular Fields — GAF**).

### Here's How It Works (Step by Step):

```
Step 1: COLLECT DATA
    → We download Bitcoin's daily price history from Yahoo Finance (last 1 year)

Step 2: CONVERT PRICES INTO AN IMAGE
    → We take the last 30 days of prices
    → We convert them into angles (like points on a clock)
    → We create a grid (matrix) showing how each day's angle relates to every other day
    → This grid looks like a colorful heatmap image

Step 3: ANALYZE THE IMAGE → PREDICT THE TREND
    → By studying the patterns in this heatmap, we predict if the price will go UP ▲ or DOWN ▼
    → We also show a confidence score (how sure the model is)

Step 4: DISPLAY EVERYTHING ON A DASHBOARD
    → A beautiful web page shows:
        ✔ Price history chart (last 365 days)
        ✔ Trend prediction (UP or DOWN)
        ✔ The GAF heatmap image (visual proof of the analysis)
```

### Real-World Analogy 🧠

Think of it like a **weather forecast**, but for Bitcoin:
- A weather app collects temperature data → analyzes patterns → predicts "sunny or rainy"
- Our app collects Bitcoin price data → analyzes patterns using Angular Reflection → predicts "UP or DOWN"

---

## 2. What is Angular Reflection / GAF? (Core Concept)

**Gramian Angular Field (GAF)** is a mathematical technique that converts a series of numbers (like daily prices) into a 2D image.

### Why Convert Numbers Into an Image?

| Normal Price Data | GAF Image |
|---|---|
| A list of numbers: `100, 102, 98, 105...` | A colorful heatmap showing relationships |
| Hard to see hidden patterns | Easy to spot visual patterns |
| Only shows "what happened each day" | Shows "how each day is connected to every other day" |

### The Math Behind It (Simplified):

1. **Normalize** — Scale all prices to a range between -1 and +1
2. **Arccos** — Convert each scaled price into an angle (like a direction on a compass)
3. **Matrix** — For every pair of days (Day 1 vs Day 2, Day 1 vs Day 3, etc.), calculate `cos(angle_i + angle_j)`
4. **Result** — A square grid (30×30 for 30 days) where each cell shows the angular relationship between two days

> **Key Insight**: If two days have similar price behavior, their cell in the GAF will show a similar color. Clusters of similar colors = a trend.

---

## 3. Project Architecture (How the Code is Organized)

```
py_project_w/
│
├── backend/                    ← 🐍 Python Server (Brain of the project)
│   ├── app.py                  ← Main server — handles all web requests
│   ├── model.py                ← The GAF algorithm + prediction logic
│   ├── utils.py                ← Downloads Bitcoin data from Yahoo Finance
│   ├── requirements.txt        ← List of Python packages needed
│   └── bitcoin_data.csv        ← Downloaded price data (auto-generated)
│
├── frontend/                   ← 🌐 Web Dashboard (Face of the project)
│   ├── index.html              ← Main webpage structure
│   ├── css/style.css           ← Dark theme styling (colors, layout)
│   └── js/script.js            ← Fetches data from server + draws charts
│
├── run.bat                     ← One-click launcher (Windows)
├── README.md                   ← Quick start guide
└── PROJECT_DOCUMENTATION.md    ← This file
```

---

## 4. How Each File Works

### Backend Files

| File | What It Does | Key Functions |
|---|---|---|
| `app.py` | Runs the web server on port 5000. Serves the frontend and provides 2 API endpoints. | `load_data()` — loads CSV, `/api/data` — sends prices to frontend, `/api/predict` — runs prediction |
| `model.py` | Contains the Angular Reflection (GAF) algorithm and the prediction model. | `transform_to_gaf(series)` — converts prices to heatmap, `predict(data)` — returns UP/DOWN + confidence |
| `utils.py` | Downloads Bitcoin price history from Yahoo Finance and saves it as a CSV file. | `fetch_data()` — downloads 1 year of BTC-USD data |

### Frontend Files

| File | What It Does |
|---|---|
| `index.html` | The webpage layout — has 4 cards: Price Chart, Prediction, GAF Heatmap, Model Info |
| `style.css` | Dark-themed modern design with glassmorphism effects |
| `script.js` | Calls the backend APIs, then draws the price chart and heatmap using Plotly.js |

---

## 5. API Endpoints (How Frontend Talks to Backend)

The frontend (HTML page) sends requests to the backend (Python server) to get data:

| API URL | What It Returns | Example Response |
|---|---|---|
| `GET /api/data` | Last 365 days of Bitcoin prices | `{"dates": ["2025-02-24", ...], "prices": [91418.17, ...]}` |
| `GET /api/predict?window=30` | Trend prediction + GAF heatmap data | `{"trend": "UP", "confidence": 0.75, "gaf": [[...], ...]}` |

### Data Flow Diagram:

```
User opens browser
       │
       ▼
  index.html loads
       │
       ▼
  script.js runs ──────► GET /api/data ──────► app.py reads bitcoin_data.csv
       │                                              │
       │                                              ▼
       │                                     Returns dates + prices
       │                                              │
       ▼                                              ▼
  script.js runs ──────► GET /api/predict ───► model.py runs GAF algorithm
       │                                              │
       │                                              ▼
       │                                     Returns trend + GAF matrix
       ▼
  Plotly.js draws:
    ✔ Price line chart
    ✔ UP/DOWN prediction
    ✔ GAF heatmap
```

---

## 6. Technology Stack

### Frontend (What the User Sees)

| Technology | Why We Use It |
|---|---|
| **HTML5** | Builds the structure of the dashboard (cards, headings, containers) |
| **CSS3** | Makes it look beautiful — dark theme, gradients, rounded cards |
| **JavaScript** | Fetches data from the server and updates the page dynamically |
| **Plotly.js** | Draws interactive charts (price line chart + GAF heatmap) |

### Backend (What Runs Behind the Scenes)

| Technology | Why We Use It |
|---|---|
| **Python 3.8+** | The main programming language — easy to read and powerful for data science |
| **Flask** | Creates the web server that serves the dashboard and APIs |
| **Pandas** | Reads and organizes Bitcoin price data from the CSV file |
| **NumPy** | Performs the math for GAF — normalization, trigonometry, matrix operations |
| **yfinance** | Downloads real Bitcoin market data from Yahoo Finance (free, no API key needed) |

### Optional Libraries

| Technology | Why We Use It |
|---|---|
| **scikit-learn** | For future improvement — can train more advanced ML prediction models |
| **matplotlib** | For debugging — lets developers visualize data during testing |

---

## 7. How to Run the Application

> **First-time setup?** See the [Stack Installation Guide](STACK_INSTALLATION_GUIDE.md) for detailed instructions.

### Quick Start (5 Steps)

1. **Open a terminal** (Command Prompt or PowerShell) and navigate to the project folder:
    ```bash
    cd path\to\py_project_w
    ```

2. **Install dependencies** (one-time only):
    ```bash
    python -m pip install -r backend/requirements.txt
    ```

3. **Fetch the latest Bitcoin data**:
    ```bash
    python backend/utils.py
    ```
    This downloads price data and saves it to `backend/bitcoin_data.csv`.

4. **Start the server**:
    ```bash
    python backend/app.py
    ```
    You should see: `Running on http://127.0.0.1:5000`

5. **Open the dashboard** — visit [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

---

## 8. What the Dashboard Shows

When you open the dashboard in the browser, you will see **4 sections**:

| Section | What It Shows |
|---|---|
| **Market Price History** | A line chart of Bitcoin's closing price over the last 365 days |
| **Trend Prediction** | A large **▲ UP** (green) or **▼ DOWN** (red) indicator with a confidence percentage |
| **Angular Reflection (GAF Heatmap)** | A color-coded 30×30 grid showing how each day's price relates to every other day |
| **Model Info** | A brief explanation of how the GAF technique works |

---

## 9. Key Concepts for Presentation

### What to Say When Asked "How Does It Predict?"

> "We take the last 30 days of Bitcoin prices, normalize them, convert them to angles using arccos, and build a matrix showing the relationship between every pair of days. This matrix is called a **Gramian Angular Field**. By studying the patterns in this matrix, we can identify whether the market is trending upward or downward."

### What to Say When Asked "Why Use Images Instead of Just Numbers?"

> "Raw price numbers only tell us what happened on each individual day. But when we convert them into a GAF image, we can see **how days are connected to each other** — this reveals hidden patterns that are hard to spot in a simple line chart."

### What to Say When Asked "Is This Accurate?"

> "This is a demonstration/research model using a mathematical heuristic. In a production system, the GAF image would be fed into a trained neural network (CNN) for more accurate predictions. The current model shows the concept and technique working end-to-end."

---

## 10. Troubleshooting Common Issues

| Problem | Solution |
|---|---|
| `'pip' is not recognized` | Use `python -m pip install ...` instead |
| `Module not found` | Make sure you ran `pip install -r backend/requirements.txt` |
| `Port already in use` | Change `port=5000` to another number in `backend/app.py` |
| `No data found` | Check your internet connection — yfinance needs internet to download data |
| `Data format error` | Delete `backend/bitcoin_data.csv` and re-run `python backend/utils.py` |

---

## 11. Future Improvements

- 🧠 Train a **CNN (Convolutional Neural Network)** on GAF images for higher accuracy
- 📊 Support multiple cryptocurrencies (ETH, SOL, etc.)
- 🔄 Add **real-time auto-refresh** to update predictions automatically
- 📱 Make the dashboard fully **mobile-responsive**

---

*Last Updated: February 2026*
