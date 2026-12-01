import streamlit as st
import pandas as pd

# ============================================
# KONFIGURASI HALAMAN
# ============================================
st.set_page_config(
    page_title="Kalkulator Tunker Proporsional",
    page_icon="💰",
    layout="centered"
)

# ============================================
# DATA TUNJANGAN KELAS JABATAN (Sheet2)
# ============================================
data_tunjangan = {
    17: 33240000, 16: 27577500, 15: 19280000, 14: 17064000,
    13: 10936000, 12: 9896000, 11: 8757600, 10: 5979200,
    9: 5079200, 8: 4595150, 7: 3915950, 6: 3510400,
    5: 3134250, 4: 2985000, 3: 2898000, 2: 2708250, 1: 2531250,
}

# ============================================
# HEADER
# ============================================
st.title("💰 Kalkulator Tunker Proporsional")
st.markdown("**Kanwil Ditjenpas Babel** — Perhitungan Tunjangan Kinerja (Tunker) proporsional berdasarkan grade lama & baru.")
st.divider()

# ============================================
# INPUT GRADE
# ============================================
st.subheader("📝 Input Data")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Grade Lama**")
    grade_lama = st.selectbox(
        "Pilih Nilai Grade Lama",
        options=list(data_tunjangan.keys()),
        index=4,
        key="grade_lama"
    )
    nilai_grade_lama = data_tunjangan[grade_lama]
    st.info(f"Tunjangan: Rp {nilai_grade_lama:,.0f}")

with col2:
    st.markdown("**Grade Baru**")
    grade_baru = st.selectbox(
        "Pilih Nilai Grade Baru",
        options=list(data_tunjangan.keys()),
        index=7,
        key="grade_baru"
    )
    nilai_grade_baru = data_tunjangan[grade_baru]
    st.info(f"Tunjangan: Rp {nilai_grade_baru:,.0f}")

st.divider()

# ============================================
# INPUT HARI
# ============================================
st.markdown("### 📅 Input Hari (Jumlah hari sesuai data pada Star-ASN)")

col3, col4 = st.columns(2)

with col3:
    jumlah_hari_lama = st.number_input(
        "Jumlah Hari Grade Lama",
        min_value=0,
        max_value=31,
        value=2,
        step=1,
        help="Jumlah hari pada grade lama sesuai Star-ASN"
    )

with col4:
    jumlah_hari_baru = st.number_input(
        "Jumlah Hari Grade Baru",
        min_value=0,
        max_value=31,
        value=19,
        step=1,
        help="Jumlah hari pada grade baru sesuai Star-ASN"
    )

# ⭐ Total hari = mengikuti Star-ASN (input manual)
jumlah_total_hari = st.number_input(
    "Jumlah Total Hari (sesuai Star-ASN)",
    min_value=1,
    max_value=31,
    value=jumlah_hari_lama + jumlah_hari_baru,
    step=1,
    help="Total hari yang tercatat di Star-ASN pada bulan berjalan. "
         "Biasanya = Hari Lama + Hari Baru, tetapi bisa berbeda jika ada hari tidak masuk."
)

total_hari_input = jumlah_hari_lama + jumlah_hari_baru
st.caption(f"📊 Hari Lama + Hari Baru = **{total_hari_input} hari** | Total Star-ASN = **{jumlah_total_hari} hari**")

st.divider()

# ============================================
# VALIDASI KETAT
# ============================================
error_flag = False

if jumlah_total_hari == 0:
    st.error("❌ Total hari Star-ASN tidak boleh 0.")
    error_flag = True

if total_hari_input > jumlah_total_hari:
    st.error(
        f"❌ Hari Lama + Hari Baru ({total_hari_input}) **melebihi** Total Hari Star-ASN "
        f"({jumlah_total_hari}). Periksa kembali input Anda."
    )
    error_flag = True

if total_hari_input < jumlah_total_hari:
    sisa = jumlah_total_hari - total_hari_input
    st.warning(
        f"⚠️ Ada **{sisa} hari** yang tidak terhitung (tidak masuk / tidak dibayarkan). "
        f"Tunker akan dipotong proporsional."
    )

if error_flag:
    st.stop()

# ============================================
# PERHITUNGAN
# ============================================
st.subheader("📊 Hasil Perhitungan")

tunker_lama = (jumlah_hari_lama / jumlah_total_hari) * nilai_grade_lama
tunker_baru = (jumlah_hari_baru / jumlah_total_hari) * nilai_grade_baru
total_tunker = tunker_lama + tunker_baru

# ============================================
# RINCIAN
# ============================================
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


# ===========================================
# INPUT POTONGAN MANUAL (Opsional)
st.markdown("### ⚙️ Input Potongan Manual (Opsional)")
total_potongan = st.number_input(
    "Masukkan total potongan (jika ada)",
    min_value=0,
    value=0,
    step=10000,
    help="Jika ada potongan manual (misal: sanksi, denda, dsb), masukkan jumlahnya di sini."
)
# tampilkan versi terformat
st.caption(f" Nilai potongan: **Rp {total_potongan:,.0f}**". replace(",", "."))


total_tunker -= total_potongan
# ============================================

# ============================================
# TOTAL TUNKER
# ============================================
st.markdown("### 💵 Total Tunker Diterima")
st.success(f"## Rp {total_tunker:,.0f}")

# ============================================
# PROPorsi
# ============================================
st.markdown("### 📈 Proporsi")

pct_lama = (jumlah_hari_lama / jumlah_total_hari) * 100
pct_baru = (jumlah_hari_baru / jumlah_total_hari) * 100
pct_kosong = 100 - pct_lama - pct_baru

col_a, col_b = st.columns(2)
col_a.metric("Proporsi Grade Lama", f"{pct_lama:.1f}%", f"{jumlah_hari_lama} hari")
col_b.metric("Proporsi Grade Baru", f"{pct_baru:.1f}%", f"{jumlah_hari_baru} hari")

st.progress(min(pct_lama / 100, 1.0), text=f"Grade Lama {pct_lama:.1f}%")
st.progress(min(pct_baru / 100, 1.0), text=f"Grade Baru {pct_baru:.1f}%")

if pct_kosong > 0:
    st.caption(f"⚠️ **{pct_kosong:.1f}%** hari tidak terhitung (tidak dibayarkan).")

# ============================================
# FOOTER
# ============================================
st.divider()
st.caption(
    "Rumus: Tunker = (Hari Lama / Total Hari Star-ASN × Tunjangan Grade Lama) + "
    "(Hari Baru / Total Hari Star-ASN × Tunjangan Grade Baru)"
)
st.caption("© Kalkulator Tunker Proporsional — Keuangan Kanwil Ditjenpas Babel — @2026")