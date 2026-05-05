import pandas as pd
import streamlit as st

FILE = "Luas_Panen_Komoditas_Pertanian.xlsx"

SHEET_CONFIG = {
    "Cabai Besar-Prov":  ["No","Kode Provinsi","Provinsi","Jan-Jun","Jul-Des","Total"],
    "Cabai Rawit-Prov":  ["No","Kode Provinsi","Provinsi","Jan-Jun","Jul-Des","Total"],
    "Bawang Merah-Prov": ["No","Kode Provinsi","Provinsi","Jan-Jun","Jul-Des","Total"],
    "Bawang Putih-Prov": ["No","Kode Provinsi","Provinsi","Jan-Jun","Jul-Des","Total"],
    "Manggis-Prov":      ["No","Kode Provinsi","Provinsi","Tanaman","Produksi","Produktivitas"],
    "Pisang-Prov":       ["No","Kode Provinsi","Provinsi","Tanaman","Produksi","Produktivitas"],
    "Durian-Prov":       ["No","Kode Provinsi","Provinsi","Tanaman","Produksi","Produktivitas"],
    "Jeruk Prov":        ["No","Kode Provinsi","Provinsi","Tanaman","Produksi","Produktivitas"],
    "Jahe-Prov":         ["No","Kode Provinsi","Provinsi","Jan-Jun","Jul-Des","Total"],
    "Anggrek-Prov":      ["No","Kode Provinsi","Provinsi","Jan-Jun","Jul-Des","Total"],
}

@st.cache_data
def load_kode_prov():
    return pd.read_excel(FILE, sheet_name="Kode Prov")

@st.cache_data
def load_sheet(sheet, cols):
    df = pd.read_excel(FILE, sheet_name=sheet, header=None, skiprows=7)
    df.columns = cols[:len(df.columns)]
    return df

st.title("🌾 Data Luas Panen Komoditas Pertanian")
st.subheader("Per Provinsi - Tahun 2024")

kode_prov = load_kode_prov()
daftar_provinsi = kode_prov["Nama Provinsi"].tolist()

pilihan = st.selectbox("Pilih Provinsi:", ["-- Pilih --"] + daftar_provinsi)

if pilihan != "-- Pilih --":
    kode = kode_prov[kode_prov["Nama Provinsi"] == pilihan].iloc[0]["Kode Provinsi"]

    st.markdown(f"### 📍 {pilihan}")

    ada_data = False
    for nama_sheet, cols in SHEET_CONFIG.items():
        try:
            df = load_sheet(nama_sheet, cols)
            hasil = df[df["Kode Provinsi"] == kode]
            if hasil.empty:
                continue

            komoditas = nama_sheet.replace("-Prov","").replace(" Prov","").strip()
            st.markdown(f"**🌿 {komoditas}**")

            tampil = hasil[cols[2:]].reset_index(drop=True)
            st.dataframe(tampil, use_container_width=True)
            ada_data = True
        except Exception:
            continue

    if not ada_data:
        st.warning("Tidak ada data untuk provinsi ini.")