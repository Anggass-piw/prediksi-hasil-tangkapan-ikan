# prediksi-hasil-tangkapan-ikan

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Pertanian%20%26%20Pangan-84CC16?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Prediksi hasil tangkapan ikan dari data SST dan klorofil-a dengan Random Forest, rekayasa fitur oseanografi, dan peta Zona Potensi Penangkapan Ikan (ZPPI).

![Preview prediksi-hasil-tangkapan-ikan](assets/preview.png)

## Struktur Proyek

```
prediksi-hasil-tangkapan-ikan/
├── .gitignore
├── requirements.txt
├── data/
│   ├── landing_catch.csv
│   ├── sst_chlorophyll.csv
├── src/
│   ├── feature_engineering.py
│   ├── random_forest.py
│   ├── zp_map.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/feature_engineering.py
python src/random_forest.py
python src/zp_map.py
```

Peta ZPPI tersimpan di `zppi_map.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
