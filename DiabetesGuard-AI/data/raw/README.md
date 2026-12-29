# Dataset

Folder ini berisi tiga dataset CSV dari CDC Diabetes Health Indicators (BRFSS 2015):

1. `diabetes_012_health_indicators_BRFSS2015.csv` — dataset utama tiga kelas dengan target `Diabetes_012`; digunakan oleh `src/train.py`.
2. `diabetes_binary_health_indicators_BRFSS2015.csv` — dataset alternatif klasifikasi biner.
3. `diabetes_binary_5050split_health_indicators_BRFSS2015.csv` — dataset alternatif klasifikasi biner dengan distribusi kelas seimbang.

Untuk menjalankan training proyek saat ini, file utama tiga kelas harus tersedia di folder ini. Dua file biner hanya disertakan sebagai dataset alternatif dan tidak digunakan otomatis oleh script training.

Sumber dataset:
- https://archive.ics.uci.edu/dataset/891/cdc+diabetes+health+indicators
- https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset

Periksa ketentuan lisensi dan redistribusi dari sumber dataset sebelum membagikan ulang file.
