import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

folder = Path(__file__).parent / "pembayaran"
pembayaran = components.declare_component("pembayaran", path=folder)

st.title("Biaya Cetak Tugas")

with st.expander("Daftar harga cetak"):
    st.write("Hitam putih Rp500 per halaman")
    st.write("Berwarna Rp1.500 per halaman")

with st.container(border=True):
    jenis = st.selectbox("Jenis cetak", ["Hitam putih", "Berwarna"])

    kiri, kanan = st.columns(2)
    with kiri:
        halaman = st.number_input("Jumlah halaman", min_value=1, step=1)
    with kanan:
        rangkap = st.number_input("Jumlah rangkap", min_value=1, step=1)

    if jenis == "Hitam putih":
        harga = 500
    else:
        harga = 1500

    total = harga * halaman * rangkap
    rupiah = f"{total:,}".replace(",", ".")
    st.success("Total biaya cetak Rp" + rupiah)

    klik = pembayaran(total=total, key="bayar")

    if klik and klik != st.session_state.get("klik_terakhir"):
        st.session_state.klik_terakhir = klik
        st.balloons()

st.divider()
st.caption("Nama: Ilham  |  NIM: 26111005")
