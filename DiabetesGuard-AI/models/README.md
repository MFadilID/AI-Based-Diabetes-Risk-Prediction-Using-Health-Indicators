# Model Artifacts

File model dihasilkan secara lokal oleh:

```powershell
python src/train.py
```

Script menghasilkan:
- `mlp_model.joblib`
- `random_forest_model.joblib`
- `xgboost_model.joblib`

File model kecil dapat di-commit ke GitHub jika masing-masing di bawah 100 MiB. File `random_forest_model.joblib` pada lingkungan pengembangan berukuran sekitar 1,2 GB dan sengaja dikecualikan dari Git biasa. Jangan mengubah aturan pengecualian tersebut kecuali menggunakan Git LFS atau penyimpanan artefak eksternal.

Untuk memeriksa ukuran file:

```powershell
Get-ChildItem models -File | Select-Object Name,@{N="MB";E={[math]::Round($_.Length/1MB,2)}}
```
