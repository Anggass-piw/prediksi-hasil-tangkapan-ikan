"""Model Random Forest untuk memprediksi hasil tangkapan ikan (kg)."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from feature_engineering import build_features, FEATURES

ROOT = Path(__file__).resolve().parents[1]


def train_model():
    df = build_features()
    cut = int(len(df) * 0.8)
    Xtr, ytr = df[FEATURES].iloc[:cut], df["catch_kg"].iloc[:cut]
    Xte, yte = df[FEATURES].iloc[cut:], df["catch_kg"].iloc[cut:]
    model = RandomForestRegressor(n_estimators=250, min_samples_leaf=2, random_state=42, n_jobs=2)
    model.fit(Xtr, ytr)
    pred = model.predict(Xte)
    importance = pd.Series(model.feature_importances_, index=FEATURES).sort_values(ascending=False)
    return {"model": model, "mae": round(float(mean_absolute_error(yte, pred)), 1), "r2": round(float(r2_score(yte, pred)), 3),
            "importance": importance.round(3), "df": df, "y_pred": pd.Series(pred, index=yte.index)}


if __name__ == "__main__":
    res = train_model()
    print("MAE (kg):", res["mae"], "| R2:", res["r2"])
    print("fitur terpenting:\n", res["importance"].head(6).to_string())
