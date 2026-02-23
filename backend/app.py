from flask import Flask, jsonify, send_from_directory, request
import os
import pandas as pd
import numpy as np
import json  # Import json for robust serialization
from utils import fetch_data
from model import AngularReflection, PredictionModel

app = Flask(__name__, static_folder='../frontend', static_url_path='')

# Global variable to store loaded data
data_df = None


def load_data():
    global data_df
    file_path = os.path.join(os.path.dirname(__file__), 'bitcoin_data.csv')
    if not os.path.exists(file_path):
        fetch_data()

    if os.path.exists(file_path):
        # Try reading with multi-level header first (newer yfinance format)
        try:
            df = pd.read_csv(file_path, header=[0, 1], index_col=0)
            # Flatten MultiIndex columns
            df.columns = df.columns.get_level_values(0)
            df = df.reset_index()
            # Rename the index column to 'Date' if needed
            first_col = df.columns[0]
            if first_col != 'Date':
                df = df.rename(columns={first_col: 'Date'})
            data_df = df
        except Exception:
            # Fall back to simple single-header read
            data_df = pd.read_csv(file_path)

        # Ensure Date column is parsed
        if 'Date' in data_df.columns:
            data_df['Date'] = pd.to_datetime(data_df['Date'], errors='coerce')

        # If there's no 'Close' column, try 'Adj Close'
        if 'Close' not in data_df.columns and 'Adj Close' in data_df.columns:
            data_df['Close'] = data_df['Adj Close']

        print(
            f"Data loaded: {len(data_df)} rows, columns: {data_df.columns.tolist()}")


@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')


@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory(app.static_folder, path)


@app.route('/api/data')
def get_data():
    global data_df
    if data_df is None:
        load_data()

    if data_df is None:
        return jsonify({"error": "Data not available"}), 500

    # JSON-serializable format
    # Send last 365 days
    recent_data = data_df.tail(365)

    # Check structure
    dates = []
    prices = []

    # yfinance structure varies, let's be robust
    try:
        if 'Date' in recent_data.columns:
            dates = recent_data['Date'].dt.strftime('%Y-%m-%d').tolist()
        else:
            dates = recent_data.index.strftime('%Y-%m-%d').tolist()

        if 'Close' in recent_data:
            prices = recent_data['Close'].tolist()
        elif 'Adj Close' in recent_data:
            prices = recent_data['Adj Close'].tolist()

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    return jsonify({
        "dates": dates,
        "prices": prices
    })


@app.route('/api/predict')
def get_prediction():
    global data_df
    if data_df is None:
        load_data()

    window_size = request.args.get('window', default=30, type=int)

    # extraction
    if 'Close' in data_df:
        series = data_df['Close'].values
    else:
        series = data_df['Adj Close'].values

    # Get last window
    recent_series = series[-window_size:]

    model = PredictionModel()
    result = model.predict(recent_series)

    # Create GAF
    ar = AngularReflection()
    gaf = ar.transform_to_gaf(recent_series)

    # We need to flatten or structure the 2D array for JSON
    # A heatmap usually expects x, y, value
    # But for simplicity, let's send the raw 2D array

    return jsonify({
        "trend": result['trend'],
        "confidence": result['confidence'],
        "gaf": gaf.tolist()
    })


if __name__ == '__main__':
    load_data()
    app.run(debug=True, port=5000)
