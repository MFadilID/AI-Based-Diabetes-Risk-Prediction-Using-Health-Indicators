# DiabetesGuard AI
### AI-Based Diabetes Risk Prediction Using Health Indicators

Aplikasi machine learning berbasis Streamlit untuk memperkirakan kategori diabetes berdasarkan indikator kesehatan dari dataset CDC Diabetes Health Indicators (BRFSS 2015).

> **Disclaimer:** proyek ini dibuat untuk keperluan edukasi dan pembelajaran. Hasil prediksi bukan diagnosis medis dan tidak menggantikan konsultasi tenaga kesehatan.

## Ringkasan
- **Tema:** Health
- **Target:** `Diabetes_012` (0 = tidak diabetes, 1 = prediabetes, 2 = diabetes)
- **Model:** Multi-Layer Perceptron (MLP), Random Forest, dan XGBoost
- **Antarmuka:** Streamlit
- **Folder aplikasi:** [DiabetesGuard-AI](DiabetesGuard-AI/)

## Struktur repository
```text
.
├── .github/
│   └── workflows/
├── DiabetesGuard-AI/
│   ├── app/              # Aplikasi Streamlit
│   ├── data/raw/         # Lokasi dataset mentah (tidak di-commit)
│   ├── models/           # Artefak model hasil training (tidak di-commit)
│   ├── reports/          # Metrik evaluasi hasil training (tidak di-commit)
│   ├── src/              # Kode training
│   ├── .streamlit/       # Konfigurasi Streamlit
│   ├── requirements.txt
│   └── README.md         # Dokumentasi lengkap proyek
├── .gitignore
└── README.md
```

## Menjalankan proyek
Jalankan perintah dari dalam folder `DiabetesGuard-AI`.

1. Buat dan aktifkan virtual environment:
   ```bash
   python -m venv .venv
   ```
   Windows PowerShell:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

2. Instal dependensi:
   ```bash
   pip install -r requirements.txt
   ```

3. Letakkan dataset `diabetes_012_health_indicators_BRFSS2015.csv` ke folder `data/raw/`. Detail dataset dan sumbernya dijelaskan di README proyek.

4. Latih model:
   ```bash
   python src/train.py
   ```

5. Jalankan aplikasi:
   ```bash
   streamlit run app/main.py
   ```

## Dokumentasi
Baca [README lengkap DiabetesGuard AI](DiabetesGuard-AI/README.md) untuk penjelasan dataset, preprocessing, model, evaluasi, dan troubleshooting.

## Pemilik
**Muh. Fadil Idham**  
NIM: 202510370110127
