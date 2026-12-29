# DiabetesGuard AI

**Klasifikasi Risiko Diabetes Berdasarkan Indikator Kesehatan**  
**Pemilik proyek:** Muh. Fadil Idham  
**NIM:** 202510370110127  
**Tema:** Health  
**Jenis data:** Tabular

DiabetesGuard AI adalah aplikasi edukasi berbasis machine learning untuk mempelajari pola indikator kesehatan dan mengklasifikasikan target survei diabetes ke dalam tiga kelas. Aplikasi menyediakan dashboard, formulir input indikator, prediksi, serta perbandingan performa model.

> **Batasan medis:** aplikasi ini hanya untuk pembelajaran dan demonstrasi. Hasilnya bukan diagnosis, bukan saran pengobatan, dan tidak boleh digunakan untuk mengambil keputusan medis. Dataset berasal dari survei kesehatan Amerika Serikat dan belum divalidasi untuk populasi Indonesia.

## Model machine learning

Tiga algoritma dilatih dan dibandingkan:

1. **MLP (Multi-Layer Perceptron):** jaringan saraf tiruan feed-forward. Pipeline menggunakan imputasi median dan standardisasi fitur.
2. **Random Forest:** ensemble pohon keputusan dengan pembobotan kelas.
3. **XGBoost:** gradient-boosted decision trees dengan bobot sampel untuk membantu menangani ketidakseimbangan kelas.

Target dataset `Diabetes_012`:
- `0` — Tidak diabetes
- `1` — Prediabetes
- `2` — Diabetes

## Dataset

Gunakan file tiga kelas bernama:

`diabetes_012_health_indicators_BRFSS2015.csv`

Sumber dataset:
- [UCI Machine Learning Repository — CDC Diabetes Health Indicators](https://archive.ics.uci.edu/dataset/891/cdc+diabetes+health+indicators)
- [Kaggle — Diabetes Health Indicators Dataset](https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset)

Letakkan file CSV pada folder:

`data/raw/diabetes_012_health_indicators_BRFSS2015.csv`

Dataset tidak disertakan di repository. Pastikan kamu memeriksa ketentuan lisensi dan redistribusi dari sumber dataset sebelum membagikan salinannya.

## Instalasi dan menjalankan aplikasi (Windows)

Buka terminal pada folder `DiabetesGuard-AI`, lalu jalankan:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Jika PowerShell memblokir aktivasi environment, jalankan terminal Command Prompt dan gunakan:

```bat
.venv\Scripts\activate.bat
```

Setelah dataset diletakkan di `data/raw/`, latih semua model:

```powershell
python src/train.py
```

Jika training berhasil, tiga file model akan dibuat di `models/` dan laporan evaluasi di `reports/metrics.json`. Selanjutnya jalankan website:

```powershell
streamlit run app/main.py
```

Streamlit akan menampilkan alamat lokal untuk membuka aplikasi di browser.

## Struktur proyek

```text
DiabetesGuard-AI/
├── app/
│   └── main.py                 # Dashboard Streamlit dan prediksi
├── data/
│   └── raw/
│       └── README.md           # Petunjuk penempatan dataset
├── models/                     # Model hasil training (tidak di-commit)
├── reports/                    # Metrik hasil evaluasi (tidak di-commit)
├── src/
│   └── train.py                # Training dan evaluasi tiga model
├── .streamlit/
│   └── config.toml             # Tema Streamlit
├── .gitignore
├── LICENSE
├── PROJECT_INFO.txt
├── README.md
└── requirements.txt
```

## Alur sistem

1. Pengguna mengisi indikator kesehatan melalui halaman **Prediksi**.
2. Aplikasi menyusun input sesuai urutan fitur yang disimpan pada metadata training.
3. Input diproses oleh pipeline model yang sudah dilatih.
4. Pengguna dapat memilih MLP, Random Forest, XGBoost, atau membandingkan ketiganya.
5. Aplikasi menampilkan kelas prediksi dan skor probabilitas keluaran model.
6. Halaman **Evaluasi Model** menampilkan accuracy, macro precision, macro recall, macro F1-score, classification report, dan confusion matrix.

## Metode evaluasi

Data dibagi menjadi data latih dan data uji dengan rasio 80:20 menggunakan `train_test_split`, `random_state=42`, dan stratifikasi berdasarkan kelas target. Imputasi dan standardisasi dilakukan di dalam pipeline agar parameter preprocessing dipelajari dari data latih.

### Baseline pengujian pada file yang diberikan

File `diabetes_012_health_indicators_BRFSS2015.csv` yang diuji berisi 253.680 baris, 21 fitur, dan tidak memiliki nilai kosong. Distribusi targetnya:

| Kelas | Jumlah | Persentase |
|---|---:|---:|
| Tidak diabetes (0) | 213.703 | 84,24% |
| Prediabetes (1) | 4.631 | 1,83% |
| Diabetes (2) | 35.346 | 13,93% |

Pengujian baseline menggunakan stratified 80:20 split (`random_state=42`) menghasilkan:

| Model | Accuracy | Macro Precision | Macro Recall | Macro F1 |
|---|---:|---:|---:|---:|
| MLP | 84,87% | 47,02% | 38,69% | 39,73% |
| Random Forest | 81,69% | 43,64% | 45,69% | **44,57%** |
| XGBoost | 63,19% | 44,33% | **52,22%** | 42,20% |

**Interpretasi:** distribusi kelas sangat tidak seimbang. Pada baseline ini, MLP dan Random Forest tidak berhasil memprediksi kelas prediabetes pada data uji; XGBoost menemukan sebagian contoh prediabetes, tetapi precision kelas tersebut masih rendah. Karena itu, accuracy saja tidak cukup untuk memilih model. Macro F1, recall per kelas, precision per kelas, dan confusion matrix perlu diperhatikan. Hasil ini merupakan baseline pada dataset survei, bukan ukuran kinerja klinis. Jalankan `python src/train.py` untuk menghasilkan ulang model dan metrik pada lingkunganmu.

## Troubleshooting

- **Dataset tidak ditemukan:** periksa nama file dan pastikan berada di `data/raw/`.
- **Kolom target tidak ditemukan:** pastikan menggunakan CSV tiga kelas yang memiliki kolom `Diabetes_012` (atau salah satu variasi nama target yang didukung script).
- **Model belum tersedia di website:** jalankan training sampai selesai terlebih dahulu.
- **Dependensi gagal dipasang:** pastikan environment virtual aktif dan gunakan versi Python yang didukung oleh paket scikit-learn dan XGBoost.

## Referensi dataset

CDC Diabetes Health Indicators [Dataset]. (2017). UCI Machine Learning Repository. https://doi.org/10.24432/C53919.
