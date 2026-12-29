# Evaluation Reports

File `metrics.json` dibuat otomatis setelah seluruh proses training dan evaluasi selesai:

```powershell
python src/train.py
```

Laporan mencakup metrik accuracy, macro precision, macro recall, macro F1, classification report, confusion matrix, fitur, jumlah data, dan distribusi kelas.

Setelah file terbentuk, unggah ke GitHub dari folder repository:

```powershell
git add DiabetesGuard-AI/reports/metrics.json
git commit -m "Add latest model evaluation metrics"
git push origin main
```

Pastikan file tersebut berasal dari proses training terbaru, bukan angka yang diketik manual.
