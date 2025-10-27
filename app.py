import streamlit as st

st.title("🌱 Sistem Analisis Kebutuhan Air Tanaman")

suhu = st.number_input("Masukkan suhu udara (°C):", min_value=0.0)
kelembapan = st.number_input("Masukkan kelembapan udara (%):", min_value=0.0, max_value=100.0)

if st.button("Analisis"):
    if suhu >= 33 or kelembapan <= 35:
        kategori = "Tinggi"
        saran = "Tanaman memerlukan penyiraman lebih sering (2x sehari)."
    elif 25 <= suhu < 33 and 35 < kelembapan <= 70:
        kategori = "Sedang"
        saran = "Penyiraman cukup dilakukan secara normal (1x sehari)."
    else:
        kategori = "Rendah"
        saran = "Tanaman tidak perlu banyak air (cukup 2–3 hari sekali)."

    st.write(f"🌡️ **Suhu:** {suhu}°C")
    st.write(f"💧 **Kelembapan:** {kelembapan}%")
    st.success(f"📊 Tingkat kebutuhan air: **{kategori}**")
    st.info(saran)
