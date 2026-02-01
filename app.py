import streamlit as st
import pandas as pd
from datetime import datetime
from streamlit_js_eval import get_geolocation
from streamlit_gsheets import GSheetsConnection

st.set_page_config(page_title="FOD Pro System", layout="centered")

st.title("🛡️ FOD PRO: Sistem Inspeksi")
st.write("Laporan otomatis tersimpan ke Cloud Google Sheets.")

# 1. Koneksi ke Google Sheets
conn = st.connection("gsheets", type=GSheetsConnection)

# 2. Ambil Lokasi GPS
loc = get_geolocation()

if loc:
    lat = loc['coords']['latitude']
    lon = loc['coords']['longitude']
    st.success(f"📍 GPS Terkunci: {lat}, {lon}")
    
    # 3. Input Foto dan Keterangan
    foto = st.camera_input("Ambil Foto Temuan")
    keterangan = st.text_input("Catatan Tambahan (Misal: Runway 01, Baut Berkarat)")

    if st.button("KIRIM LAPORAN SEKARANG"):
        if foto:
            waktu = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            
            # Data untuk dikirim
            data_baru = pd.DataFrame([{
                "Waktu": waktu,
                "Latitude": lat,
                "Longitude": lon,
                "Keterangan": keterangan
            }])
            
            # Simpan ke Google Sheets (Menambah baris baru)
            existing_data = conn.read(worksheet="Sheet1")
            updated_df = pd.concat([existing_data, data_baru], ignore_index=True)
            conn.update(worksheet="Sheet1", data=updated_df)
            
            st.balloons()
            st.success("✅ Laporan Berhasil Disimpan di Google Sheets!")
        else:
            st.error("Silakan ambil foto dulu sebelum mengirim.")
else:
    st.info("🔄 Sedang mencari lokasi... Pastikan GPS HP Aktif.")
