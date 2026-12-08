import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(
    page_title="Sistem Rekomendasi",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Header utama
st.caption("MODUL SISTEM REKOMENDASI • HALAMAN DASAR")
st.title("Sistem Rekomendasi")
st.markdown(
    "Halaman awal untuk menguji struktur antarmuka, parameter pencarian, "
    "dan format tampilan hasil sebelum dihubungkan ke dataset serta algoritma."
)

st.divider()

# Sidebar untuk pengaturan & status environment
with st.sidebar:
    st.header("Pengaturan")
    top_n = st.slider("Jumlah rekomendasi", min_value=1, max_value=15, value=5)
    min_score = st.select_slider(
        "Ambang batas relevansi",
        options=[0.1, 0.3, 0.5, 0.7, 0.9],
        value=0.5,
    )
    st.divider()
    st.subheader("Status Sistem")
    st.info("Dataset belum dimuat. Mode pratinjau antarmuka aktif.")

# Area utama: Form input di dalam container berbingkai
with st.container(border=True):
    st.subheader("Pencarian & Preferensi")
    col_input, col_kategori = st.columns([2.5, 1])

    with col_input:
        query = st.text_input(
            "Kata kunci atau deskripsi preferensi",
            placeholder="Masukkan kata kunci, karakteristik, atau kebutuhan...",
        )
    with col_kategori:
        kategori = st.selectbox(
            "Kategori / Filter",
            options=["Semua", "Kategori A", "Kategori B", "Kategori C"],
        )

    submitted = st.button("Proses Rekomendasi", type="primary", use_container_width=False)

st.markdown("")

# Ringkasan metrik singkat
m1, m2, m3 = st.columns(3)
m1.metric("Status Modul", "Siap Uji")
m2.metric("Target Tampilan", f"{top_n} Item")
m3.metric("Min. Relevansi", f"{min_score:.1f}")

# Area pratinjau hasil
st.subheader("Hasil & Pratinjau")

if submitted:
    with st.status("Memeriksa parameter input...", expanded=False) as status:
        status.update(label="Parameter valid. Menampilkan pratinjau awal.", state="complete")

    st.toast("Pratinjau tampilan berhasil diperbarui", icon="✅")

    preview_df = pd.DataFrame(
        [
            {"Peringkat": 1, "Item": "Contoh Item #1", "Kategori": kategori, "Skor": 0.92},
            {"Peringkat": 2, "Item": "Contoh Item #2", "Kategori": kategori, "Skor": 0.85},
            {"Peringkat": 3, "Item": "Contoh Item #3", "Kategori": kategori, "Skor": 0.78},
        ]
    ).head(top_n)

    st.dataframe(
        preview_df,
        use_container_width=True,
        hide_index=True,
    )
else:
    st.markdown(
        "> Isi kata kunci atau pilih filter di atas, lalu klik **Proses Rekomendasi** "
        "untuk melihat contoh struktur tampilan hasil."
    )