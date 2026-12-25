"""Penggabungan data oseanografi (SST, klorofil) dan hasil tangkapan ikan."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def load_data():
    ocean = pd.read_csv(ROOT / "data/sst_chlorophyll.csv", parse_dates=["date"])
    catch = pd.read_csv(ROOT / "data/landing_catch.csv", parse_dates=["date"])
    df = catch.merge(ocean, on=["date", "lat", "lon"], how="left").sort_values("date").reset_index(drop=True)
    return df


def build_features(df=None, lags=(1, 7, 30)):
    if df is None:
        df = load_data()
    out = df.sort_values("date").copy()
    out["month"] = out["date"].dt.month
    out["doy_sin"] = np.sin(2 * np.pi * out["date"].dt.dayofyear / 365)
    out["doy_cos"] = np.cos(2 * np.pi * out["date"].dt.dayofyear / 365)
    out["sst_anomaly"] = out["sst_c"] - out["sst_c"].rolling(30, min_periods=5).mean()
    out["chl_log"] = np.log1p(out["chlorophyll_mg_m3"])
    out["sst_optimal_dist"] = np.abs(out["sst_c"] - 29.0)
    out["interaction_chl_sst"] = out["chl_log"] * out["sst_optimal_dist"]
    for lag in lags:
        out[f"chl_lag{lag}"] = out["chlorophyll_mg_m3"].shift(lag)
        out[f"sst_lag{lag}"] = out["sst_c"].shift(lag)
    return out.dropna().reset_index(drop=True)


FEATURES = ["sst_c", "chlorophyll_mg_m3", "chl_log", "sst_anomaly", "sst_optimal_dist", "interaction_chl_sst",
            "month", "doy_sin", "doy_cos", "chl_lag1", "chl_lag7", "sst_lag1", "sst_lag7"]

if __name__ == "__main__":
    df = build_features()
    print("baris:", len(df), "| korelasi chl-catch:", round(df["chlorophyll_mg_m3"].corr(df["catch_kg"]), 3))
