
from pathlib import Path
import json

import joblib
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
METRICS_PATH = ROOT / "reports" / "metrics.json"

st.set_page_config(
    page_title="DiabetesGuard AI | Health Intelligence",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================
# VISUAL SYSTEM
# =========================================================

st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');

      :root {
        --dg-ink: #18313b;
        --dg-muted: #70838b;
        --dg-teal: #168b80;
        --dg-teal-deep: #116d67;
        --dg-mint: #eaf6f3;
        --dg-line: #e6edef;
        --dg-card: #ffffff;
        color-scheme: light;
      }

      html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
      }

      .stApp {
        background: #f6f9f9;
        color: var(--dg-ink);
      }

      [data-testid="stHeader"] {
        background: rgba(246,249,249,.94);
      }

      [data-testid="stSidebar"] {
        background: #12333b;
        border-right: 1px solid rgba(255,255,255,.06);
      }

      [data-testid="stSidebar"] * {
        color: #edf7f5;
      }

      [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #bdd0d0;
      }

      [data-testid="stSidebar"] [data-testid="stRadio"] label {
        border-radius: 11px;
        padding: 8px 10px;
        transition: background .18s ease;
      }

      [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
        background: rgba(255,255,255,.08);
      }

      .block-container {
        max-width: 1190px;
        padding-top: 2.1rem;
        padding-bottom: 3.5rem;
      }

      h1, h2, h3 {
        font-family: 'Manrope', sans-serif;
        color: var(--dg-ink);
        letter-spacing: -.035em;
      }

      h1 {
        font-size: 2.12rem !important;
        font-weight: 800 !important;
        line-height: 1.18 !important;
      }

      h2 {
        font-size: 1.42rem !important;
        font-weight: 750 !important;
      }

      h3 {
        font-size: 1.04rem !important;
        font-weight: 700 !important;
      }

      p, label, .stCaption {
        color: #526a73;
      }

      div[data-baseweb="select"] > div,
      div[data-baseweb="input"] > div,
      div[data-baseweb="textarea"] > div {
        background: #ffffff !important;
        color: #213942 !important;
        border: 1px solid #dce7e9 !important;
        border-radius: 12px !important;
        box-shadow: none !important;
        min-height: 44px;
      }

      div[data-baseweb="select"] *,
      div[data-baseweb="input"] *,
      div[data-baseweb="textarea"] * {
        color: #213942 !important;
      }

      div[data-baseweb="popover"] > div,
      ul[role="listbox"] {
        background: #ffffff !important;
        border: 1px solid #e1e9eb !important;
        border-radius: 12px !important;
        box-shadow: 0 14px 36px rgba(22,48,57,.13) !important;
      }

      li[role="option"] {
        color: #213942 !important;
      }

      li[role="option"]:hover {
        background: #edf7f5 !important;
      }

      input, textarea {
        color: #213942 !important;
      }

      div[data-testid="stSlider"] [data-baseweb="slider"] {
        padding-top: 7px;
      }

      div[data-testid="stMetric"] {
        background: #fff;
        border: 1px solid var(--dg-line);
        border-radius: 17px;
        padding: 17px 19px;
        box-shadow: 0 4px 16px rgba(24,49,59,.035);
      }

      div[data-testid="stMetricLabel"] {
        color: var(--dg-muted);
      }

      div[data-testid="stMetricValue"] {
        color: var(--dg-ink);
        font-family: 'Manrope', sans-serif;
        font-weight: 800;
      }

      div[data-testid="stForm"] {
        background: #fff;
        border: 1px solid var(--dg-line);
        padding: 25px 26px;
        border-radius: 22px;
        box-shadow: 0 8px 26px rgba(24,49,59,.035);
      }

      .stButton > button,
      .stFormSubmitButton > button {
        border: 0;
        border-radius: 12px;
        min-height: 45px;
        padding: .68rem 1.3rem;
        background: linear-gradient(135deg, #168f83, #116f69);
        color: #fff !important;
        font-weight: 700;
        box-shadow: 0 5px 13px rgba(21,139,129,.15);
        transition: transform .18s ease, box-shadow .18s ease;
      }

      .stButton > button:hover,
      .stFormSubmitButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 8px 17px rgba(21,139,129,.2);
        color: #fff !important;
      }

      div[data-testid="stExpander"] {
        border: 1px solid var(--dg-line);
        border-radius: 14px;
        background: #fff;
      }

      .dg-hero {
        padding: 29px 31px;
        border-radius: 23px;
        background: linear-gradient(118deg, #123b45 0%, #176d70 58%, #218d83 100%);
        color: #fff;
        box-shadow: 0 12px 30px rgba(16,77,83,.12);
        margin: 4px 0 25px 0;
      }

      .dg-hero h1 {
        color: #fff !important;
        margin: 0 0 9px 0;
      }

      .dg-hero p {
        color: #d9efec !important;
        margin: 0;
        font-size: .98rem;
        max-width: 720px;
        line-height: 1.65;
      }

      .dg-eyebrow {
        color: #b8e6df;
        font-size: .72rem;
        font-weight: 800;
        letter-spacing: .14em;
        text-transform: uppercase;
        margin-bottom: 11px;
      }

      .dg-pill {
        display: inline-block;
        background: rgba(225,255,250,.12);
        border: 1px solid rgba(225,255,250,.2);
        color: #effffb;
        border-radius: 99px;
        padding: 6px 11px;
        font-size: .72rem;
        font-weight: 700;
        margin-top: 17px;
      }

      .dg-section {
        margin: 23px 0 13px 0;
        padding: 13px 16px;
        border: 1px solid #e3efed;
        border-left: 4px solid #28a99b;
        border-radius: 0 13px 13px 0;
        background: #f0f8f6;
      }

      .dg-section strong {
        color: #175d59;
        font-size: .98rem;
      }

      .dg-section span {
        display: block;
        color: #71888a;
        font-size: .81rem;
        margin-top: 4px;
        line-height: 1.5;
      }

      .dg-note {
        background: #fffaf0;
        border: 1px solid #f1e7ca;
        color: #80683a;
        border-radius: 13px;
        padding: 13px 16px;
        font-size: .84rem;
        line-height: 1.6;
      }

      .dg-result {
        border-radius: 17px;
        padding: 20px;
        background: #eff8f5;
        border: 1px solid #d5ebe4;
        min-height: 125px;
      }

      .dg-result-title {
        font-size: .75rem;
        color: #477c73;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: .09em;
      }

      .dg-result-value {
        font-family: 'Manrope', sans-serif;
        font-size: 1.45rem;
        font-weight: 800;
        color: #145d56;
        margin-top: 5px;
      }

      .dg-small {
        color: #78909a;
        font-size: .8rem;
      }

      .dg-brand {
        font-family: 'Manrope', sans-serif;
        font-weight: 800;
        font-size: 1.1rem;
        color: #fff;
      }

      .dg-sidebar-sub {
        font-size: .73rem;
        color: #a8c2c4 !important;
        margin-top: -4px;
        letter-spacing: .04em;
      }

      #MainMenu, footer {
        visibility: hidden;
      }

      @media (max-width: 760px) {
        .block-container {
          padding: 1rem 1rem 2.5rem;
        }

        .dg-hero {
          padding: 22px;
          border-radius: 18px;
        }

        h1 {
          font-size: 1.7rem !important;
        }

        div[data-testid="stForm"] {
          padding: 17px;
        }
      }
    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:
    st.markdown(
        '<div class="dg-brand">✚ DiabetesGuard AI</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="dg-sidebar-sub">HEALTH INTELLIGENCE PLATFORM</div>',
        unsafe_allow_html=True,
    )

    st.markdown("---")

    page = st.radio(
        "NAVIGASI",
        ["Ringkasan", "Prediksi", "Evaluasi Model", "Tentang Proyek"],
        label_visibility="visible",
    )

    st.markdown("---")
    st.markdown("**Project**")
    st.markdown("Muh. Fadil Idham")
    st.markdown("NIM: 202510370110127")

    st.markdown(
        '<div class="dg-sidebar-sub">Educational machine-learning project</div>',
        unsafe_allow_html=True,
    )


# =========================================================
# LOAD TRAINED MODELS
# =========================================================

required_models = {
    "MLP": MODEL_DIR / "mlp_model.joblib",
    "Random Forest": MODEL_DIR / "random_forest_model.joblib",
    "XGBoost": MODEL_DIR / "xgboost_model.joblib",
}

if not all(path.exists() for path in required_models.values()) or not METRICS_PATH.exists():

    st.markdown(
        '<div class="dg-hero">'
        '<div class="dg-eyebrow">HEALTH • MACHINE LEARNING</div>'
        '<h1>DiabetesGuard AI</h1>'
        '<p>Memahami pola indikator kesehatan melalui tiga pendekatan machine learning.</p>'
        '<span class="dg-pill">MLP · Random Forest · XGBoost</span>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.info(
        "Model belum tersedia. Pastikan dataset sudah ditempatkan "
        "di data/raw/, lalu jalankan python src/train.py dari folder proyek."
    )

    st.stop()


try:
    models = {
        name: joblib.load(path)
        for name, path in required_models.items()
    }

    with open(METRICS_PATH, encoding="utf-8") as f:
        metadata = json.load(f)

except Exception as exc:
    st.error(f"Gagal memuat model atau laporan evaluasi: {exc}")
    st.stop()


features = metadata.get("features", [])

if (
    not isinstance(features, list)
    or not features
    or len(features) != len(set(features))
):
    st.error(
        "Daftar fitur pada reports/metrics.json tidak valid. "
        "Jalankan ulang training."
    )
    st.stop()


if not isinstance(metadata.get("metrics"), dict):
    st.error(
        "Struktur metrik tidak valid. Jalankan ulang training melalui src/train.py."
    )
    st.stop()


labels = {
    0: "Tidak diabetes",
    1: "Prediabetes",
    2: "Diabetes",
}


# =========================================================
# REUSABLE FUNCTIONS
# =========================================================

def hero(eyebrow, title, subtitle, pill=None):
    pill_html = (
        f'<span class="dg-pill">{pill}</span>'
        if pill else ""
    )

    st.markdown(
        f'<div class="dg-hero">'
        f'<div class="dg-eyebrow">{eyebrow}</div>'
        f'<h1>{title}</h1>'
        f'<p>{subtitle}</p>'
        f'{pill_html}</div>',
        unsafe_allow_html=True,
    )


def section(title, subtitle):
    st.markdown(
        f'<div class="dg-section">'
        f'<strong>{title}</strong>'
        f'<span>{subtitle}</span>'
        f'</div>',
        unsafe_allow_html=True,
    )


def metric_table():
    rows = []

    for model_name, scores in metadata["metrics"].items():

        required_scores = [
            "accuracy",
            "precision_macro",
            "recall_macro",
            "f1_macro",
        ]

        if not all(key in scores for key in required_scores):
            continue

        rows.append({
            "Model": model_name,
            "Accuracy": float(scores["accuracy"]),
            "Precision (Macro)": float(scores["precision_macro"]),
            "Recall (Macro)": float(scores["recall_macro"]),
            "F1-score (Macro)": float(scores["f1_macro"]),
        })

    if not rows:
        return pd.DataFrame(
            columns=[
                "Accuracy",
                "Precision (Macro)",
                "Recall (Macro)",
                "F1-score (Macro)",
            ]
        )

    return pd.DataFrame(rows).set_index("Model")


# =========================================================
# PAGE 1: RINGKASAN
# =========================================================

if page == "Ringkasan":

    hero(
        "HEALTH • MACHINE LEARNING DASHBOARD",
        "Kenali pola kesehatan.\nPahami risikonya.",
        "Dashboard analisis indikator kesehatan dengan dukungan "
        "tiga model machine learning dalam satu ruang yang mudah dipahami.",
        "3 MODEL AI · 21 INDIKATOR · 3 KELAS TARGET",
    )

    st.markdown("### Ikhtisar proyek")

    a, b, c, d = st.columns(4)

    a.metric(
        "Data digunakan",
        f"{metadata['dataset_rows_used']:,}",
    )

    b.metric("Fitur prediksi", len(features))
    b.caption("Indikator input")

    c.metric("Model AI", "03")
    d.metric("Kelas target", "03")

    st.markdown(" ")

    left, right = st.columns([1.25, 1], gap="large")

    with left:
        section(
            "Tiga pendekatan model",
            "Setiap model mempelajari pola data dengan cara berbeda.",
        )

        st.markdown(
            "**🧠 MLP — Neural Network**  \n"
            "Mempelajari hubungan pola melalui lapisan neuron."
        )

        st.markdown(
            "**🌳 Random Forest**  \n"
            "Menggabungkan keputusan dari banyak pohon keputusan."
        )

        st.markdown(
            "**⚡ XGBoost**  \n"
            "Membangun model bertahap untuk memperbaiki kesalahan prediksi."
        )

    with right:
        section(
            "Alur penggunaan",
            "Mulai dari input sampai hasil analisis.",
        )

        st.markdown(
            "1. Isi indikator kesehatan.\n"
            "2. Pilih satu atau bandingkan tiga model.\n"
            "3. Lihat hasil dan probabilitas keluaran model.\n"
            "4. Tinjau evaluasi performa model."
        )

    st.markdown(
        '<div class="dg-note">'
        'Catatan: proyek ini bersifat edukatif. Dataset bersumber '
        'dari survei kesehatan Amerika Serikat; hasil model bukan '
        'diagnosis medis dan tidak menggantikan pemeriksaan tenaga kesehatan.'
        '</div>',
        unsafe_allow_html=True,
    )


# =========================================================
# PAGE 2: PREDIKSI
# =========================================================

elif page == "Prediksi":

    hero(
        "PERSONAL HEALTH INDICATORS",
        "Analisis indikator kesehatan",
        "Lengkapi informasi berikut. Form dibagi ke beberapa bagian "
        "agar lebih nyaman dibaca dan tidak terasa padat.",
        "FORM INPUT · 21 INDIKATOR",
    )

    binary = {
        "HighBP": ("Tekanan darah tinggi", "Tidak", "Ya"),
        "HighChol": ("Kolesterol tinggi", "Tidak", "Ya"),
        "CholCheck": (
            "Pemeriksaan kolesterol dalam 5 tahun terakhir",
            "Tidak",
            "Ya",
        ),
        "Smoker": (
            "Pernah merokok minimal 100 batang seumur hidup",
            "Tidak",
            "Ya",
        ),
        "Stroke": ("Riwayat stroke", "Tidak", "Ya"),
        "HeartDiseaseorAttack": (
            "Riwayat penyakit jantung/serangan jantung",
            "Tidak",
            "Ya",
        ),
        "PhysActivity": (
            "Aktivitas fisik dalam 30 hari terakhir",
            "Tidak",
            "Ya",
        ),
        "Fruits": ("Mengonsumsi buah setiap hari", "Tidak", "Ya"),
        "Veggies": ("Mengonsumsi sayuran setiap hari", "Tidak", "Ya"),
        "HvyAlcoholConsump": (
            "Konsumsi alkohol berat menurut definisi dataset",
            "Tidak",
            "Ya",
        ),
        "AnyHealthcare": (
            "Memiliki akses/jaminan layanan kesehatan",
            "Tidak",
            "Ya",
        ),
        "NoDocbcCost": (
            "Tidak berobat karena kendala biaya dalam 12 bulan terakhir",
            "Tidak",
            "Ya",
        ),
        "DiffWalk": (
            "Kesulitan berjalan atau menaiki tangga",
            "Tidak",
            "Ya",
        ),
        "Sex": (
            "Jenis kelamin pada dataset",
            "Perempuan",
            "Laki-laki",
        ),
    }

    values = {}

    with st.form("health_profile"):

        section(
            "01 · Kondisi kesehatan",
            "Informasi kesehatan umum dan riwayat kondisi kesehatan.",
        )

        c1, c2, c3 = st.columns(3)

        with c1:
            values["BMI"] = st.number_input(
                "BMI · Indeks massa tubuh",
                min_value=10,
                max_value=100,
                value=25,
                help="Masukkan nilai BMI jika diketahui.",
            )

            values["GenHlth"] = st.select_slider(
                "Kondisi kesehatan umum",
                options=[1, 2, 3, 4, 5],
                value=3,
                format_func=lambda x: {
                    1: "1 · Sangat baik",
                    2: "2 · Baik",
                    3: "3 · Cukup",
                    4: "4 · Buruk",
                    5: "5 · Sangat buruk",
                }[x],
            )

        with c2:
            values["MentHlth"] = st.slider(
                "Hari kesehatan mental kurang baik",
                0,
                30,
                0,
                help="Jumlah hari dalam 30 hari terakhir.",
            )

        with c3:
            values["PhysHlth"] = st.slider(
                "Hari kesehatan fisik kurang baik",
                0,
                30,
                0,
                help="Jumlah hari dalam 30 hari terakhir.",
            )

        section(
            "02 · Riwayat dan kebiasaan",
            "Pilih jawaban yang paling sesuai dengan informasi yang diketahui.",
        )

        binary_keys = [
            "HighBP",
            "HighChol",
            "CholCheck",
            "Smoker",
            "Stroke",
            "HeartDiseaseorAttack",
            "PhysActivity",
            "Fruits",
            "Veggies",
            "HvyAlcoholConsump",
            "AnyHealthcare",
            "NoDocbcCost",
            "DiffWalk",
            "Sex",
        ]

        cols = st.columns(2, gap="large")

        for idx, key in enumerate(binary_keys):

            label, no_label, yes_label = binary[key]

            with cols[idx % 2]:

                choice = st.selectbox(
                    label,
                    [no_label, yes_label],
                    key=f"input_{key}",
                )

                values[key] = (
                    1 if choice == yes_label else 0
                )

        section(
            "03 · Informasi demografis",
            "Kategori usia, pendidikan, dan pendapatan mengikuti kode dataset sumber.",
        )

        d1, d2, d3 = st.columns(3)

        with d1:
            values["Age"] = st.select_slider(
                "Kelompok usia · kode 1–13",
                options=list(range(1, 14)),
                value=8,
                help="Kode kelompok usia pada dataset, bukan usia dalam tahun.",
            )

        with d2:
            values["Education"] = st.select_slider(
                "Pendidikan · kode 1–6",
                options=list(range(1, 7)),
                value=4,
            )

        with d3:
            values["Income"] = st.select_slider(
                "Pendapatan · kode 1–8",
                options=list(range(1, 9)),
            )

        section(
            "04 · Mesin analisis",
            "Pilih model yang ingin digunakan untuk menghasilkan keluaran.",
        )

        model_choice = st.radio(
            "Model prediksi",
            [
                "Bandingkan ketiganya",
                "MLP",
                "Random Forest",
                "XGBoost",
            ],
            horizontal=True,
        )

        submitted = st.form_submit_button(
            "✨  Jalankan analisis",
            use_container_width=True,
        )

    # =====================================================
    # PREDICTION PROCESS
    # =====================================================

    if submitted:

        missing_features = [
            feature
            for feature in features
            if feature not in values
        ]

        if missing_features:

            st.error(
                "Form belum menyediakan seluruh fitur yang dibutuhkan model: "
                + ", ".join(missing_features)
                + ". Periksa kesesuaian form dengan dataset dan latih ulang model."
            )

        else:

            try:

                row = pd.DataFrame(
                    [
                        {
                            feature: values[feature]
                            for feature in features
                        }
                    ],
                    columns=features,
                )

                row = row.apply(
                    pd.to_numeric,
                    errors="raise",
                )

                if row.isna().any().any():
                    raise ValueError(
                        "Input masih mengandung nilai kosong."
                    )

                chosen = (
                    list(models)
                    if model_choice == "Bandingkan ketiganya"
                    else [model_choice]
                )

                results = {}
                score_data = {}

                # Jalankan model
                for name in chosen:

                    model = models[name]

                    prediction = int(
                        model.predict(row)[0]
                    )

                    prediction_label = labels.get(
                        prediction,
                        str(prediction),
                    )

                    results[name] = {
                        "prediction": prediction,
                        "label": prediction_label,
                    }

                    if hasattr(model, "predict_proba"):

                        probabilities = model.predict_proba(row)[0]

                        class_ids = getattr(
                            model,
                            "classes_",
                            list(range(len(probabilities))),
                        )

                        score_data[name] = {
                            labels.get(int(class_id), str(class_id)):
                                float(probability) * 100
                            for class_id, probability
                            in zip(class_ids, probabilities)
                        }

                # =================================================
                # MAIN RESULTS
                # =================================================

                st.markdown("---")
                st.markdown("## Hasil analisis")

                st.caption(
                    "Hasil berikut merupakan keluaran model "
                    "berdasarkan pola yang dipelajari dari dataset."
                )

                predictions = [
                    result["label"]
                    for result in results.values()
                ]

                all_agree = len(set(predictions)) == 1

                if len(chosen) > 1:

                    if all_agree:

                        st.success(
                            f"Semua model memberikan hasil yang sama: "
                            f"{predictions[0]}."
                        )

                    else:

                        st.warning(
                            "Model memberikan hasil prediksi yang berbeda. "
                            "Perhatikan perbandingan masing-masing model."
                        )

                # =================================================
                # RESULT CARDS
                # =================================================

                st.markdown("### Ringkasan prediksi model")

                result_cols = st.columns(len(chosen))

                for col, name in zip(result_cols, chosen):

                    with col:

                        prediction_label = results[name]["label"]

                        st.markdown(
                            f"""
                            <div class="dg-result">
                                <div class="dg-result-title">
                                    {name}
                                </div>
                                <div class="dg-result-value">
                                    {prediction_label}
                                </div>
                                <div class="dg-small">
                                    Hasil prediksi model
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )

                        if name in score_data:

                            predicted_score = score_data[name].get(
                                prediction_label
                            )

                            if predicted_score is not None:

                                st.metric(
                                    "Skor kelas hasil prediksi",
                                    f"{predicted_score:.2f}%",
                                )

                # =================================================
                # COMPARISON TABLE
                # =================================================

                st.markdown("---")
                st.markdown("### Perbandingan hasil prediksi")

                comparison_rows = []

                for name in chosen:

                    prediction_label = results[name]["label"]

                    predicted_score = (
                        score_data[name].get(prediction_label)
                        if name in score_data
                        else None
                    )

                    comparison_rows.append({
                        "Model": name,
                        "Hasil Prediksi": prediction_label,
                        "Skor Kelas Prediksi": (
                            f"{predicted_score:.2f}%"
                            if predicted_score is not None
                            else "Tidak tersedia"
                        ),
                    })

                comparison_df = pd.DataFrame(
                    comparison_rows
                )

                st.dataframe(
                    comparison_df,
                    use_container_width=True,
                    hide_index=True,
                )

                # =================================================
                # PROBABILITY DETAILS
                # =================================================

                if score_data:

                    st.markdown("---")
                    st.markdown("### Detail skor setiap kelas")

                    st.caption(
                        "Skor keluaran model untuk masing-masing kategori."
                    )

                    class_order = [
                        "Tidak diabetes",
                        "Prediabetes",
                        "Diabetes",
                    ]

                    score_df = pd.DataFrame(
                        {
                            name: [
                                score_data[name].get(label, None)
                                for label in class_order
                            ]
                            for name in chosen
                        },
                        index=class_order,
                    )

                    score_df.index.name = "Kategori"

                    st.dataframe(
                        score_df.style.format(
                            "{:.2f}%",
                            na_rep="-",
                        ),
                        use_container_width=True,
                    )

                    # =================================================
                    # COMBINED CHART
                    # =================================================

                    st.markdown("---")
                    st.markdown(
                        "### Grafik perbandingan skor model"
                    )

                    st.bar_chart(
                        score_df,
                        height=350,
                        use_container_width=True,
                    )

                # =================================================
                # RESULT EXPLANATION
                # =================================================

                with st.expander(
                    "Bagaimana membaca hasil analisis?"
                ):

                    st.markdown(
                        """
                        - **Tidak diabetes:** model mengklasifikasikan
                          input ke kelas 0.
                        - **Prediabetes:** model mengklasifikasikan
                          input ke kelas 1.
                        - **Diabetes:** model mengklasifikasikan
                          input ke kelas 2.
                        - **Skor keluaran:** menunjukkan nilai keluaran
                          model untuk setiap kelas.
                        - **Perbedaan hasil:** setiap algoritma memiliki
                          cara belajar pola yang berbeda sehingga
                          hasil prediksinya dapat berbeda.
                        """
                    )

                st.markdown(
                    """
                    <div class="dg-note">
                        Catatan: skor di atas merupakan keluaran model
                        machine learning, bukan peluang klinis atau
                        diagnosis seseorang. Sistem ini hanya untuk
                        tujuan edukasi dan tidak menggantikan
                        pemeriksaan tenaga kesehatan.
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            except Exception as exc:

                st.error(
                    f"Prediksi gagal dijalankan: {exc}"
                )


# =========================================================
# PAGE 3: EVALUASI MODEL
# =========================================================

elif page == "Evaluasi Model":

    hero(
        "MODEL PERFORMANCE",
        "Evaluasi dan perbandingan",
        "Bandingkan performa MLP, Random Forest, dan XGBoost "
        "menggunakan metrik evaluasi pada data uji.",
        "ACCURACY · PRECISION · RECALL · F1-SCORE",
    )

    comparison_df = metric_table()

    if comparison_df.empty:

        st.warning(
            "Metrik evaluasi belum tersedia atau formatnya tidak lengkap. "
            "Jalankan ulang python src/train.py."
        )

    else:

        best_name = comparison_df[
            "F1-score (Macro)"
        ].idxmax()

        x1, x2, x3 = st.columns(3)

        x1.metric(
            "Model dengan F1 tertinggi",
            best_name,
        )

        x2.metric(
            "F1-score (Macro)",
            f"{comparison_df.loc[best_name, 'F1-score (Macro)']:.3f}",
        )

        x3.metric(
            "Data uji",
            f"{metadata.get('test_rows', 0):,}",
        )

        section(
            "Ringkasan metrik",
            "Nilai lebih tinggi menunjukkan performa yang lebih baik pada metrik tersebut.",
        )

        st.dataframe(
            comparison_df.style.format("{:.4f}"),
            use_container_width=True,
        )

        section(
            "Visualisasi performa",
            "Perbandingan accuracy dan macro F1-score.",
        )

        st.bar_chart(
            comparison_df[
                ["Accuracy", "F1-score (Macro)"]
            ],
            height=300,
        )

    st.markdown(
        """
        <div class="dg-note">
            Karena distribusi kelas target dapat tidak seimbang,
            jangan menilai model hanya dari accuracy. Perhatikan
            juga macro precision, macro recall, macro F1-score,
            dan confusion matrix.
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander(
        "Lihat classification report dan confusion matrix"
    ):

        for name, scores in metadata["metrics"].items():

            st.markdown(f"**{name}**")

            report = scores.get(
                "classification_report",
                {},
            )

            if report:

                st.dataframe(
                    pd.DataFrame(report).T,
                    use_container_width=True,
                )

            matrix = scores.get("confusion_matrix")

            if matrix:

                st.write(
                    "Confusion matrix "
                    "(baris = label aktual, kolom = prediksi)"
                )

                st.dataframe(
                    pd.DataFrame(
                        matrix,
                        index=[
                            "Aktual: Tidak diabetes",
                            "Aktual: Prediabetes",
                            "Aktual: Diabetes",
                        ],
                        columns=[
                            "Pred: Tidak diabetes",
                            "Pred: Prediabetes",
                            "Pred: Diabetes",
                        ],
                    ),
                    use_container_width=True,
                )


# =========================================================
# PAGE 4: TENTANG PROYEK
# =========================================================

else:

    hero(
        "ABOUT THE PROJECT",
        "Tentang DiabetesGuard AI",
        "Proyek pembelajaran mesin untuk mengeksplorasi hubungan "
        "indikator kesehatan dengan kategori target diabetes pada dataset survei.",
        "MUH. FADIL IDHAM · 202510370110127",
    )

    section(
        "Tujuan",
        "Membangun dan membandingkan tiga pendekatan klasifikasi.",
    )

    st.write(
        "DiabetesGuard AI menggunakan indikator kesehatan dan gaya hidup "
        "sebagai fitur untuk mempelajari pola pada dataset CDC Diabetes "
        "Health Indicators. Sistem ini dibuat sebagai demonstrasi "
        "machine learning dan bukan sebagai alat diagnosis."
    )

    section(
        "Dataset",
        "CDC Diabetes Health Indicators — survei kesehatan Amerika Serikat.",
    )

    st.write(
        f"Jumlah baris yang digunakan: **{metadata['dataset_rows_used']:,}**"
    )

    st.write(
        f"Jumlah fitur: **{len(features)}**"
    )

    st.write(
        f"Kolom target: **{metadata['target']}**"
    )

    st.markdown(
        "Sumber: [UCI Machine Learning Repository]"
        "(https://archive.ics.uci.edu/dataset/891/"
        "cdc+diabetes+health+indicators) · "
        "[Kaggle dataset]"
        "(https://www.kaggle.com/datasets/alexteboul/"
        "diabetes-health-indicators-dataset)"
    )

    section(
        "Model yang dibandingkan",
        "Tiga algoritma dengan karakteristik berbeda.",
    )

    st.markdown(
        """
        - **MLP:** jaringan saraf tiruan feed-forward.
        - **Random Forest:** ensemble dari pohon keputusan.
        - **XGBoost:** gradient-boosted decision trees.
        """
    )

    st.markdown(
        """
        <div class="dg-note">
            Peringatan: data survei dan hasil model tidak dapat
            menggantikan pemeriksaan medis. Model tidak divalidasi
            untuk penggunaan klinis dan belum tentu mewakili
            populasi Indonesia.
        </div>
        """,
        unsafe_allow_html=True,
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown(" ")

st.markdown(
    """
    <div style="
        text-align:center;
        color:#91a2aa;
        font-size:.76rem;
        padding:18px 0 4px 0;
    ">
        DIABETESGUARD AI · MACHINE LEARNING EDUCATION PROJECT · 2026
    </div>
    """,
    unsafe_allow_html=True,
)
