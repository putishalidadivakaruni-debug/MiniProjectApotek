import streamlit as st
import pandas as pd

st.set_page_config(page_title="Monitoring Kadaluarsa Obat", layout="wide")
st.title("💊 Sistem Monitoring Kadaluarsa Obat")

uploaded_file = st.file_uploader("Upload file Excel", type=["xlsx"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)

    df["Tanggal kadaluwarsa"] = pd.to_datetime(df["Tanggal kadaluwarsa"])
    today = pd.Timestamp.today().normalize()
    df["Sisa Hari"]=(df["Tanggal kadaluwarsa"]-today).dt.days

    def status(x):
        if x < 0:
            return "❌ Kadaluarsa"
        elif x <= 30:
            return "🟡 Akan Kadaluarsa"
        else:
            return "🟢 Belum Kadaluarsa"

    df["Status"]=df["Sisa Hari"].apply(status)

    c1,c2,c3=st.columns(3)
    c1.metric("Kadaluarsa",(df["Status"]=="❌ Kadaluarsa").sum())
    c2.metric("Akan Kadaluarsa",(df["Status"]=="🟡 Akan Kadaluarsa").sum())
    c3.metric("Belum Kadaluarsa",(df["Status"]=="🟢 Belum Kadaluarsa").sum())

    st.dataframe(df,use_container_width=True)

    st.download_button("Download Hasil CSV",
                       df.to_csv(index=False).encode(),
                       "hasil_monitoring.csv",
                       "text/csv")
