# Bitcoin Angular Reflection & Trend Prediction

This project uses Gramian Angular Fields (GAF) to encode Bitcoin time-series data into images and predicts future trends.

## Prerequisites

- Python 3.8+
- pip

## Installation

1.  Navigate to the project directory:
    ```bash
    cd c:\Users\hfale\Downloads\wasim-project
    ```

2.  Install dependencies:
    ```bash
    pip install -r backend/requirements.txt
    ```

## Running the Application

1.  **Fetch Initial Data** (Optional, app does this automatically on first run):
    ```bash
    python backend/utils.py
    ```

2.  **Start the Server**:
    ```bash
    python backend/app.py
    ```

3.  **Access the Dashboard**:
    Open your browser and go to: [http://localhost:5000](http://localhost:5000)

## Project Structure

- `backend/`: Flask server, GAF model, and data fetching logic.
- `frontend/`: HTML, CSS, JS for the dashboard.
