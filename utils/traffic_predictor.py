import os
import joblib
import numpy as np
import pandas as pd

BASE = os.path.join(os.path.dirname(__file__), "..", "models")

xgb_model = joblib.load(os.path.join(BASE, "xgb_model.pkl"))
scaler = joblib.load(os.path.join(BASE, "scaler.pkl"))
label_encoder = joblib.load(os.path.join(BASE, "label_encoder.pkl"))
feature_columns = joblib.load(os.path.join(BASE, "feature_columns.pkl"))

def preprocess(df):
    if "ProtocolName" in df.columns:
        true_labels = df["ProtocolName"].tolist()
        df = df.drop(columns=["ProtocolName"])
    else:
        true_labels = None

    for col in feature_columns:
        if col not in df.columns:
            df[col] = 0

    df = df[feature_columns]
    df = df.replace([np.inf, -np.inf], np.nan)
    df = df.fillna(df.median(numeric_only=True))
    return df, true_labels

def predict(df):
    X, true_labels = preprocess(df)
    X_scaled = scaler.transform(X)
    preds = xgb_model.predict(X_scaled)
    proba = xgb_model.predict_proba(X_scaled)
    pred_labels = label_encoder.inverse_transform(preds)
    confidence = np.max(proba, axis=1)

    results = []
    for i in range(len(pred_labels)):
        row = {
            "row": i + 1,
            "predicted": pred_labels[i],
            "confidence": round(float(confidence[i]) * 100, 2),
            "true_label": true_labels[i] if true_labels else None,
            "match": (true_labels[i] == pred_labels[i]) if true_labels else None
        }
        results.append(row)
    return results