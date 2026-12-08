import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="Sistem Rekomendasi", layout="wide")

st.title("Sistem Rekomendasi")
st.write("Halaman awal berhasil dimuat. Siap dihubungkan ke dataset dan logika rekomendasi.")

# Contoh cek komponen interaktif dasar
query = st.text_input("Kata kunci / preferensi awal", placeholder="Contoh: pedas, berkuah, murah...")
top_n = st.slider("Jumlah rekomendasi", min_value=1, max_value=10, value=5)

if st.button("Cek Tampilan"):
    st.success(f"Input terbaca — kata kunci: '{query or '-'}' | jumlah: {top_n}")