# DiabetesGuard AI
### AI-Based Diabetes Risk Prediction Using Health Indicators

Aplikasi machine learning berbasis Streamlit untuk mengklasifikasikan indikator kesehatan ke dalam tiga kategori target survei diabetes dari CDC Diabetes Health Indicators (BRFSS 2015).

> **Disclaimer:** proyek ini dibuat untuk edukasi dan pembelajaran. Hasil prediksi bukan diagnosis medis dan tidak menggantikan konsultasi tenaga kesehatan.

## Ringkasan
- **Tema:** Health
- **Target utama:** `Diabetes_012` (0 = tidak diabetes, 1 = prediabetes, 2 = diabetes)
- **Model:** Multi-Layer Perceptron (MLP), Random Forest, dan XGBoost
- **Antarmuka:** Streamlit
- **Dataset:** tiga file CSV tersedia di `DiabetesGuard-AI/data/raw/`
- **Folder aplikasi:** [DiabetesGuard-AI](DiabetesGuard-AI/)

## Struktur repository
```text
.
├── .github/
├── DiabetesGuard-AI/
│   ├── app/              # Aplikasi Streamlit
│   ├── data/raw/         # Dataset CSV
│   ├── models/           # Model hasil training (file kecil dapat di-commit)
│   ├── reports/          # metrics.json hasil evaluasi
│   ├── src/              # Kode training
│   ├── .streamlit/
│   ├── requirements.txt
│   └── README.md
├── .gitignore
└── README.md
```

## Dataset
Tiga file dataset yang tersedia:
- `diabetes_012_health_indicators_BRFSS2015.csv` — dataset utama untuk training tiga kelas dengan target `Diabetes_012`.
- `diabetes_binary_health_indicators_BRFSS2015.csv` — dataset alternatif dengan target biner.
- `diabetes_binary_5050split_health_indicators_BRFSS2015.csv` — dataset biner dengan distribusi kelas seimbang.

Script `src/train.py` saat ini menggunakan dataset tiga kelas pertama. Dua file biner disertakan sebagai dataset alternatif dan tidak otomatis digunakan oleh script tersebut.

## Menjalankan proyek
Jalankan perintah dari dalam folder `DiabetesGuard-AI`.

1. Buat dan aktifkan virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Instal dependensi:
   ```bash
   pip install -r requirements.txt
   ```

3. Latih model dan buat laporan evaluasi:
   ```bash
   python src/train.py
   ```
   Perintah ini menghasilkan `models/mlp_model.joblib`, `models/random_forest_model.joblib`, `models/xgboost_model.joblib`, dan `reports/metrics.json`.

4. Jalankan aplikasi:
   ```bash
   streamlit run app/main.py
   ```
   Buka alamat lokal yang ditampilkan Streamlit, biasanya http://localhost:8501.

## Model dan laporan di GitHub
File model dibuat ulang melalui training. File model yang berukuran di bawah 100 MiB dapat diunggah ke GitHub biasa. GitHub memblokir file tunggal yang lebih besar dari 100 MiB pada Git biasa; gunakan Git LFS atau penyimpanan eksternal untuk artefak yang lebih besar. Model Random Forest pada lingkungan pengembangan berukuran sekitar 1,2 GB sehingga tidak disertakan di repository.

Setelah training, `reports/metrics.json` dapat diunggah agar hasil evaluasi dapat dilihat di GitHub. Lihat README di folder `models/` dan `reports/` untuk aturan pengelolaan artefak.

## Dokumentasi
Baca [README lengkap DiabetesGuard AI](DiabetesGuard-AI/README.md) untuk penjelasan dataset, preprocessing, model, evaluasi, dan troubleshooting.

## Pemilik
**Muh. Fadil Idham**  
NIM: 202510370110127
