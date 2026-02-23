import numpy as np
import pandas as pd

class AngularReflection:
    def __init__(self):
        pass

    def transform_to_gaf(self, series):
        """
        Transforms a 1D time series into a Gramian Angular Field (GAF) image.
        """
        # 1. Normalize the series to [-1, 1]
        min_val = np.min(series)
        max_val = np.max(series)
        if max_val - min_val == 0:
            return np.zeros((len(series), len(series)))
            
        scaled_series = (2 * series - max_val - min_val) / (max_val - min_val)
        
        # 2. Convert to polar coordinates
        # phi = arccos(x_i), -1 <= x_i <= 1
        # The values are clipped to handle potential float errors slightly outside [-1, 1]
        scaled_series = np.clip(scaled_series, -1, 1)
        phi = np.arccos(scaled_series)
        
        # 3. Compute the Gramian Angular Field (GASF - Summation Field is common)
        # GAF matrix: cos(phi_i + phi_j) = cos(phi_i)cos(phi_j) - sin(phi_i)sin(phi_j)
        # Note: scaled_series is cos(phi)
        
        # Create meshgrid of angles
        phi_i, phi_j = np.meshgrid(phi, phi)
        
        # GASF = cos(phi_i + phi_j)
        gaf = np.cos(phi_i + phi_j)
        
        return gaf

class PredictionModel:
    def predict(self, recent_data):
        """
        Predicts trend based on recent data.
        For demonstration, this uses a heuristic on the GAF.
        In a real scenario, this would load a trained CNN.
        """
        ar = AngularReflection()
        gaf_image = ar.transform_to_gaf(recent_data)
        
        # Simple heuristic:
        # If the average of the bottom-right quadrant (recent correlation) is higher than top-left
        # it might indicate a specific regime. 
        # For now, let's just return a mock prediction based on the last price change.
        
        last_price = recent_data[-1]
        prev_price = recent_data[-2]
        
        trend = "UP" if last_price > prev_price else "DOWN"
        confidence = 0.75 # Placeholder
        
        return {
            "trend": trend,
            "confidence": confidence,
            "gaf_image": gaf_image.tolist() # Convert to list for JSON serialization
        }
