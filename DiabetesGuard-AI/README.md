# DiabetesGuard AI

**Klasifikasi Risiko Diabetes Berdasarkan Indikator Kesehatan**  
**Pemilik proyek:** Muh. Fadil Idham  
**NIM:** 202510370110127  
**Tema:** Health  
**Jenis data:** Tabular

DiabetesGuard AI adalah aplikasi edukasi berbasis machine learning untuk mempelajari pola indikator kesehatan dan mengklasifikasikan target survei diabetes ke dalam tiga kelas. Aplikasi menyediakan dashboard, formulir input indikator, prediksi, serta perbandingan performa model.

> **Batasan medis:** aplikasi ini hanya untuk pembelajaran dan demonstrasi. Hasilnya bukan diagnosis, bukan saran pengobatan, dan tidak boleh digunakan untuk mengambil keputusan medis. Dataset berasal dari survei kesehatan Amerika Serikat dan belum divalidasi untuk populasi Indonesia.

## Model machine learning
1. **MLP (Multi-Layer Perceptron):** jaringan saraf tiruan feed-forward dengan imputasi median dan standardisasi fitur.
2. **Random Forest:** ensemble pohon keputusan dengan pembobotan kelas.
3. **XGBoost:** gradient-boosted decision trees dengan bobot sampel untuk membantu menangani ketidakseimbangan kelas.

Target utama `Diabetes_012`:
- `0` — Tidak diabetes
- `1` — Prediabetes
- `2` — Diabetes

## Dataset
Repository menyediakan tiga file CSV di `data/raw/`:
- `diabetes_012_health_indicators_BRFSS2015.csv` — dataset tiga kelas; **digunakan oleh script training saat ini**.
- `diabetes_binary_health_indicators_BRFSS2015.csv` — dataset alternatif klasifikasi biner.
- `diabetes_binary_5050split_health_indicators_BRFSS2015.csv` — dataset alternatif biner dengan distribusi kelas seimbang.

Sumber dan referensi:
- [UCI Machine Learning Repository — CDC Diabetes Health Indicators](https://archive.ics.uci.edu/dataset/891/cdc+diabetes+health+indicators)
- [Kaggle — Diabetes Health Indicators Dataset](https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset)

Perhatikan ketentuan lisensi dan redistribusi sumber dataset sebelum menggunakan atau membagikan ulang file.

## Instalasi dan menjalankan aplikasi (Windows)
Buka terminal pada folder `DiabetesGuard-AI`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Jika PowerShell memblokir aktivasi environment, gunakan Command Prompt:

```bat
.venv\Scripts\activate.bat
```

Latih semua model dan hasilkan metrik:

```powershell
python src/train.py
```

Training menghasilkan:
- `models/mlp_model.joblib`
- `models/random_forest_model.joblib`
- `models/xgboost_model.joblib`
- `reports/metrics.json`

Kemudian jalankan aplikasi:

```powershell
streamlit run app/main.py
```

## Mengelola model dan laporan
File `.joblib` adalah artefak biner hasil training, bukan source code. Ukur ukuran file sebelum mengunggah:

```powershell
Get-ChildItem models,reports -Recurse -File | Select-Object FullName,@{N="MB";E={[math]::Round($_.Length/1MB,2)}}
```

GitHub menerima file biasa melalui Git hingga 100 MiB per file. File di atas batas tersebut perlu Git LFS atau penyimpanan eksternal. Jangan mencoba mengunggah `random_forest_model.joblib` yang berukuran sekitar 1,2 GB sebagai file Git biasa. File model yang lebih kecil boleh diunggah jika ukurannya di bawah 100 MiB.

Setelah training selesai, `reports/metrics.json` dapat diunggah ke repository. Panduan rinci tersedia di:
- [models/README.md](models/README.md)
- [reports/README.md](reports/README.md)

## Struktur proyek
```text
DiabetesGuard-AI/
├── app/
│   └── main.py
├── data/
│   └── raw/                 # Tiga dataset CSV
├── models/                  # Model hasil training
├── reports/                 # metrics.json
├── src/
│   └── train.py
├── .streamlit/
├── .gitignore
├── LICENSE
├── PROJECT_INFO.txt
├── README.md
└── requirements.txt
```

## Alur sistem
1. Pengguna mengisi indikator kesehatan pada halaman **Prediksi**.
2. Aplikasi menyusun input sesuai urutan fitur dari metadata training.
3. Input diproses oleh pipeline model yang sudah dilatih.
4. Pengguna dapat memilih MLP, Random Forest, XGBoost, atau membandingkan ketiganya.
5. Aplikasi menampilkan kelas prediksi dan skor probabilitas keluaran model.
6. Halaman **Evaluasi Model** menampilkan metrik dan visualisasi evaluasi jika laporan tersedia.

## Evaluasi
Pembagian data pada script menggunakan train-test split 80:20, `random_state=42`, dan stratifikasi target. Imputasi dan standardisasi dilakukan di pipeline agar parameter preprocessing dipelajari dari data latih.

Distribusi kelas pada dataset tiga kelas yang digunakan dalam pengujian sebelumnya:

| Kelas | Jumlah | Persentase |
|---|---:|---:|
| Tidak diabetes (0) | 213.703 | 84,24% |
| Prediabetes (1) | 4.631 | 1,83% |
| Diabetes (2) | 35.346 | 13,93% |

Angka performa baseline sebelumnya bukan hasil training terbaru. Hasil yang dihasilkan dari lingkunganmu setelah menjalankan `python src/train.py` disimpan ke `reports/metrics.json` dan menjadi acuan evaluasi terbaru. Karena kelas tidak seimbang, perhatikan macro precision, macro recall, macro F1, classification report, dan confusion matrix; jangan menilai model dari accuracy saja.

## Troubleshooting
- **Dataset tidak ditemukan:** pastikan file tiga kelas berada di `data/raw/` dengan nama tepat.
- **Kolom target tidak ditemukan:** gunakan dataset utama dengan kolom `Diabetes_012`.
- **Model belum tersedia:** jalankan `python src/train.py` sampai selesai.
- **Dependensi gagal dipasang:** pastikan virtual environment aktif dan gunakan versi Python yang kompatibel dengan paket di `requirements.txt`.

## Referensi
CDC Diabetes Health Indicators [Dataset]. (2017). UCI Machine Learning Repository. https://doi.org/10.24432/C53919.
