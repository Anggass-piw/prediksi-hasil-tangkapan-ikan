# prediksi-hasil-tangkapan-ikan

Prediksi hasil tangkapan ikan dari data SST dan klorofil-a dengan Random Forest, rekayasa fitur oseanografi, dan peta Zona Potensi Penangkapan Ikan (ZPPI).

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
