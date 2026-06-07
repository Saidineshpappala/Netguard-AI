import os
import joblib
import numpy as np
import pandas as pd

BASE = os.path.join(os.path.dirname(__file__), "..", "models")

xgb_model = joblib.load(os.path.join(BASE, "ids_xgb_model.pkl"))
scaler = joblib.load(os.path.join(BASE, "ids_scaler.pkl"))
label_encoder = joblib.load(os.path.join(BASE, "ids_label_encoder.pkl"))
feature_columns = joblib.load(os.path.join(BASE, "ids_feature_columns.pkl"))

ATTACK_CLASSES = [
    "Bot", "DDoS", "DoS GoldenEye", "DoS Hulk", "DoS Slowhttptest",
    "DoS slowloris", "FTP-Patator", "PortScan", "SSH-Patator",
    "Web Attack  Brute Force", "Web Attack  XSS"
]

def preprocess(df):
    df.columns = df.columns.str.strip()

    if "Label" in df.columns:
        true_labels = df["Label"].tolist()
        df = df.drop(columns=["Label"])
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
        is_attack = pred_labels[i] != "BENIGN"
        row = {
            "row": i + 1,
            "predicted": pred_labels[i],
            "confidence": round(float(confidence[i]) * 100, 2),
            "is_attack": is_attack,
            "true_label": true_labels[i] if true_labels else None,
            "match": (true_labels[i] == pred_labels[i]) if true_labels else None
        }
        results.append(row)
    return results