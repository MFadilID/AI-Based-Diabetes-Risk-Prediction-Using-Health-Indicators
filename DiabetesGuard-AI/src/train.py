from pathlib import Path
import json
import warnings

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score, classification_report, confusion_matrix,
    f1_score, precision_score, recall_score
)
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.utils.class_weight import compute_sample_weight
from xgboost import XGBClassifier

warnings.filterwarnings("ignore", category=UserWarning)

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw" / "diabetes_012_health_indicators_BRFSS2015.csv"
MODEL_DIR = ROOT / "models"
REPORT_DIR = ROOT / "reports"

TARGET_CANDIDATES = ["Diabetes_012", "Diabetes012", "diabetes_012"]
DROP_COLUMNS = ["ID"]

def main():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset tidak ditemukan: {DATA_PATH}\n"
            "Unduh file diabetes_012_health_indicators_BRFSS2015.csv "
            "dari halaman Kaggle yang tercantum di README, lalu letakkan di data/raw/."
        )

    df = pd.read_csv(DATA_PATH)
    target = next((c for c in TARGET_CANDIDATES if c in df.columns), None)
    if target is None:
        raise ValueError(
            f"Kolom target tiga kelas tidak ditemukan. Kolom tersedia: {list(df.columns)}. "
            "Pastikan menggunakan file diabetes_012_health_indicators_BRFSS2015.csv."
        )

    y = pd.to_numeric(df[target], errors="coerce")
    X = df.drop(columns=[target] + [c for c in DROP_COLUMNS if c in df.columns])
    X = X.apply(pd.to_numeric, errors="coerce")

    valid = y.isin([0, 1, 2])
    X, y = X.loc[valid].copy(), y.loc[valid].astype(int)
    if X.empty:
        raise ValueError("Dataset tidak memiliki baris target valid (0, 1, 2).")
    if not X.columns.tolist():
        raise ValueError("Dataset tidak memiliki kolom fitur untuk training.")
    missing_columns = X.columns[X.isna().all()].tolist()
    if missing_columns:
        raise ValueError(
            "Kolom fitur berikut seluruh nilainya kosong atau bukan numerik: "
            + ", ".join(missing_columns)
            + ". Periksa file dataset sebelum training."
        )
    class_counts = y.value_counts().reindex([0, 1, 2], fill_value=0)
    if (class_counts < 2).any():
        raise ValueError(
            "Setiap kelas target (0, 1, 2) harus memiliki minimal dua baris agar "
            "pembagian data stratified dapat dilakukan. Distribusi saat ini: "
            + str(class_counts.to_dict())
        )

    # Keep the same feature order for training and web inference.
    feature_names = X.columns.tolist()
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    # MLP: median imputation + scaling are fitted only on training data.
    mlp = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("model", MLPClassifier(
            hidden_layer_sizes=(64, 32),
            activation="relu",
            solver="adam",
            alpha=0.001,
            learning_rate_init=0.001,
            max_iter=200,
            early_stopping=True,
            validation_fraction=0.1,
            random_state=42,
            verbose=False
        ))
    ])

    # Random Forest: tree ensemble with class balancing.
    random_forest = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("model", RandomForestClassifier(
            n_estimators=300,
            min_samples_split=5,
            min_samples_leaf=2,
            class_weight="balanced",
            random_state=42,
            n_jobs=-1
        ))
    ])

    # XGBoost: class-balanced sample weights address target imbalance.
    xgb = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("model", XGBClassifier(
            objective="multi:softprob",
            num_class=3,
            n_estimators=350,
            max_depth=5,
            learning_rate=0.05,
            subsample=0.85,
            colsample_bytree=0.85,
            reg_lambda=1.0,
            eval_metric="mlogloss",
            tree_method="hist",
            random_state=42,
            n_jobs=-1
        ))
    ])

    weights = compute_sample_weight(class_weight="balanced", y=y_train)
    print("Training MLP...")
    mlp.fit(X_train, y_train)
    print("Training Random Forest...")
    random_forest.fit(X_train, y_train)
    print("Training XGBoost...")
    xgb.fit(X_train, y_train, model__sample_weight=weights)

    MODEL_DIR.mkdir(exist_ok=True)
    REPORT_DIR.mkdir(exist_ok=True)
    joblib.dump(mlp, MODEL_DIR / "mlp_model.joblib")
    joblib.dump(random_forest, MODEL_DIR / "random_forest_model.joblib")
    joblib.dump(xgb, MODEL_DIR / "xgboost_model.joblib")

    results = {}
    for name, model in [
        ("MLP", mlp),
        ("Random Forest", random_forest),
        ("XGBoost", xgb)
    ]:
        pred = model.predict(X_test)
        results[name] = {
            "accuracy": float(accuracy_score(y_test, pred)),
            "precision_macro": float(precision_score(y_test, pred, average="macro", zero_division=0)),
            "recall_macro": float(recall_score(y_test, pred, average="macro", zero_division=0)),
            "f1_macro": float(f1_score(y_test, pred, average="macro", zero_division=0)),
            "classification_report": classification_report(
                y_test, pred, labels=[0, 1, 2],
                target_names=["No diabetes", "Prediabetes", "Diabetes"],
                output_dict=True, zero_division=0
            ),
            "confusion_matrix": confusion_matrix(y_test, pred, labels=[0, 1, 2]).tolist()
        }
        print(f"\n{name}")
        print(json.dumps({k: v for k, v in results[name].items()
                          if k not in ["classification_report", "confusion_matrix"]}, indent=2))

    metadata = {
        "features": feature_names,
        "target": target,
        "class_labels": {"0": "No diabetes", "1": "Prediabetes", "2": "Diabetes"},
        "dataset_rows_used": int(len(X)),
        "train_rows": int(len(X_train)),
        "test_rows": int(len(X_test)),
        "class_distribution": {
            str(int(class_id)): int(count)
            for class_id, count in class_counts.items()
        },
        "class_distribution_percent": {
            str(int(class_id)): float(count / len(y) * 100)
            for class_id, count in class_counts.items()
        },
        "metrics": results
    }
    with open(REPORT_DIR / "metrics.json", "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2)

    print(f"\nSelesai. Model tersimpan di {MODEL_DIR}")
    print(f"Metrik tersimpan di {REPORT_DIR / 'metrics.json'}")

if __name__ == "__main__":
    main()
