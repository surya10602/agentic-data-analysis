import pandas as pd
import numpy as np

def load_data(filepath):
    """Loads the dataset from a CSV file."""
    return pd.read_csv(filepath)

def detect_anomalies(df, metric, threshold=3):
    """
    Detects anomalies using Z-score.
    Returns the count, specific dates, and a summary.
    """
    if metric not in df.columns:
        return {"error": f"Metric '{metric}' not found in dataset."}
    
    
    df_clean = df.dropna(subset=[metric])
    
    mean = df_clean[metric].mean()
    std = df_clean[metric].std()
    
    if std == 0:
        return {"anomalies_detected": 0, "summary": "Standard deviation is 0, no anomalies."}

    
    z_scores = (df_clean[metric] - mean) / std
    anomalies = df_clean[np.abs(z_scores) > threshold]
    
    return {
        "anomalies_detected": len(anomalies),
        "dates": anomalies['date'].astype(str).tolist() if 'date' in df.columns else [],
        "summary": f"Detected {len(anomalies)} anomalies where {metric} deviated by >{threshold} standard deviations."
    }

def aggregate_metric(df, metric, aggregation):
    """
    Performs aggregation (mean, sum, median) on a specific metric.
    """
    if metric not in df.columns:
        return {"error": f"Metric '{metric}' not found."}
    
    if aggregation == "mean":
        value = df[metric].mean()
    elif aggregation == "sum":
        value = df[metric].sum()
    elif aggregation == "median":
        value = df[metric].median()
    else:
        return {"error": "Unsupported aggregation. Use mean, sum, or median."}
    
    return {
        "metric": metric,
        "aggregation": aggregation,
        "value": round(value, 2)
    }

def calculate_correlation(df, metric1, metric2):
    """
    Calculates Pearson correlation between two metrics.
    """
    if metric1 not in df.columns or metric2 not in df.columns:
        return {"error": "One or both metrics not found."}
    
    
    corr = df[metric1].corr(df[metric2])
    
    interpretation = "Weak"
    if abs(corr) > 0.5: interpretation = "Moderate"
    if abs(corr) > 0.8: interpretation = "Strong"
    
    direction = "positive" if corr > 0 else "negative"
    
    return {
        "correlation": round(corr, 2),
        "interpretation": f"{interpretation} {direction} correlation"
    }