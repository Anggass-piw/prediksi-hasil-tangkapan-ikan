"""Peta Zona Potensi Penangkapan Ikan (ZPPI) berdasarkan prediksi hasil tangkapan."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from random_forest import train_model

ROOT = Path(__file__).resolve().parents[1]


def make_zppi_map(out=ROOT / "zppi_map.png"):
    res = train_model()
    df = res["df"]; df = df.assign(pred=res["model"].predict(df[__import__("feature_engineering").FEATURES]))
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    sc = axes[0].scatter(df["lon"], df["lat"], c=df["pred"], s=df["pred"] / 40, cmap="YlOrRd", alpha=0.8, edgecolor="gray", linewidth=0.3)
    plt.colorbar(sc, ax=axes[0], label="prediksi tangkapan (kg) - ZPPI")
    axes[0].set_title("Peta Zona Potensi Penangkapan Ikan (ZPPI)")
    axes[0].set_xlabel("Longitude"); axes[0].set_ylabel("Latitude"); axes[0].grid(alpha=0.3)
    sc2 = axes[1].scatter(df["chlorophyll_mg_m3"], df["sst_c"], c=df["catch_kg"], cmap="viridis", s=45, edgecolor="black", linewidth=0.3)
    plt.colorbar(sc2, ax=axes[1], label="tangkapan aktual (kg)")
    axes[1].set_xlabel("Klorofil-a (mg/m3)"); axes[1].set_ylabel("SST (C)"); axes[1].set_title("Relasi Klorofil, SST, dan Tangkapan"); axes[1].grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return out, res


if __name__ == "__main__":
    out, res = make_zppi_map()
    print("R2 model:", res["r2"], "| MAE:", res["mae"], "kg")
    print("gambar:", out)
