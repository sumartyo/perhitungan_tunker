import streamlit as st
import pandas as pd
from datetime import date

# ============================================
# KONFIGURASI HALAMAN
# ============================================
st.set_page_config(
    page_title="Kalkulator Tunker Proporsional",
    page_icon="",
    layout="centered"
)

# ============================================
# DATA TUNJANGAN KELAS JABATAN (Sheet2)
# ============================================
data_tunjangan = {
    17: 33240000,
    16: 27577500,
    15: 19280000,
    14: 17064000,
    13: 10936000,
    12: 9896000,
    11: 8757600,
    10: 5979200,
    9: 5079200,
    8: 4595150,
    7: 3915950,
    6: 3510400,
    5: 3134250,
    4: 2985000,
    3: 2898000,
    2: 2708250,
    1: 2531250,
}

# ============================================
# HEADER
# ============================================
st.title("Kalkulator Tunker Proporsional - Kanwil Ditjenpas Babel")
st.markdown("Perhitungan Tunjangan Kinerja (Tunker) secara proporsional berdasarkan grade lama dan grade baru.")
st.divider()

# ============================================
# INPUT SECTION
# ============================================
st.subheader("📝 Input Data")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Grade Lama**")
    grade_lama = st.selectbox(
        "Pilih Nilai Grade Lama",
        options=list(data_tunjangan.keys()),
        index=4,  # default grade 5
        key="grade_lama"
    )
    nilai_grade_lama = data_tunjangan[grade_lama]
    st.info(f"Tunjangan: Rp {nilai_grade_lama:,.0f}")

with col2:
    st.markdown("**Grade Baru**")
    grade_baru = st.selectbox(
        "Pilih Nilai Grade Baru",
        options=list(data_tunjangan.keys()),
        index=7,  # default grade 8
        key="grade_baru"
    )
    nilai_grade_baru = data_tunjangan[grade_baru]
    st.info(f"Tunjangan: Rp {nilai_grade_baru:,.0f}")

st.divider()

col3, col4 = st.columns(2)

with col3:
    jumlah_hari_lama = st.number_input(
        "Jumlah Hari Lama",
        min_value=0,
        max_value=31,
        value=2,
        step=1,
        help="Jumlah hari pada grade lama"
    )

with col4:
    jumlah_hari_baru = st.number_input(
        "Jumlah Hari Baru",
        min_value=0,
        max_value=31,
        value=19,
        step=1,
        help="Jumlah hari pada grade baru"
    )

# Jumlah total hari (otomatis, bisa juga manual)
jumlah_total_hari = jumlah_hari_lama + jumlah_hari_baru

# Validasi total hari
st.caption("⚠️ Total hari harus sama dengan jumlah hari dalam aplikasi star-asn pada bulan berjalan (maksimal 31 hari).")
st.caption(f"📅 Jumlah Total Hari: **{jumlah_total_hari} hari**")

if jumlah_total_hari == 0:
    st.warning("⚠️ Jumlah total hari tidak boleh 0. Silakan isi jumlah hari lama/baru.")
    st.stop()

if jumlah_total_hari > 31:
    st.warning(f"⚠️ Total hari ({jumlah_total_hari}) melebihi 31 hari. Periksa kembali input Anda.")

st.divider()

# ============================================
# PERHITUNGAN
# ============================================
st.subheader("📊 Hasil Perhitungan")

# Rumus proporsional:
# Tunker Lama = (Hari Lama / Total Hari) * Tunjangan Grade Lama
# Tunker Baru = (Hari Baru / Total Hari) * Tunjangan Grade Baru
# Total Tunker = Tunker Lama + Tunker Baru

tunker_lama = (jumlah_hari_lama / jumlah_total_hari) * nilai_grade_lama
tunker_baru = (jumlah_hari_baru / jumlah_total_hari) * nilai_grade_baru
total_tunker = tunker_lama + tunker_baru

# Tampilkan detail perhitungan
st.markdown("### Rincian Perhitungan")

hasil_df = pd.DataFrame({
    "Komponen": [
        "Grade Lama",
        "Grade Baru",
        "Tunker Proporsional Lama",
        "Tunker Proporsional Baru",
    ],
    "Keterangan": [
        f"Grade {grade_lama} | {jumlah_hari_lama} hari",
        f"Grade {grade_baru} | {jumlah_hari_baru} hari",
        f"({jumlah_hari_lama}/{jumlah_total_hari}) × Rp {nilai_grade_lama:,.0f}",
        f"({jumlah_hari_baru}/{jumlah_total_hari}) × Rp {nilai_grade_baru:,.0f}",
    ],
    "Nilai": [
        f"Rp {nilai_grade_lama:,.0f}",
        f"Rp {nilai_grade_baru:,.0f}",
        f"Rp {tunker_lama:,.0f}",
        f"Rp {tunker_baru:,.0f}",
    ]
})

st.dataframe(hasil_df, use_container_width=True, hide_index=True)

# ============================================
# TOTAL TUNKER
# ============================================
st.markdown("### 💵 Total Tunker Diterima")
st.success(f"## Rp {total_tunker:,.0f}")

# Breakdown persentase
st.markdown("### 📈 Proporsi")
pct_lama = (jumlah_hari_lama / jumlah_total_hari) * 100
pct_baru = (jumlah_hari_baru / jumlah_total_hari) * 100

col_a, col_b = st.columns(2)
col_a.metric("Proporsi Grade Lama", f"{pct_lama:.1f}%", f"{jumlah_hari_lama} hari")
col_b.metric("Proporsi Grade Baru", f"{pct_baru:.1f}%", f"{jumlah_hari_baru} hari")

st.progress(pct_lama / 100, text=f"Grade Lama {pct_lama:.1f}%")

# ============================================
# FOOTER
# ============================================
st.divider()
st.caption(
    "Rumus: Tunker = (Hari Lama / Total Hari × Tunjangan Grade Lama) + "
    "(Hari Baru / Total Hari × Tunjangan Grade Baru)"
)
st.caption("© Kalkulator Tunker Proporsional - Keuangan Kanwil Ditjenpas Babel - @2026")