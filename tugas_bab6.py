import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
from tempfile import mkdtemp

@st.cache_resource
def buat_pembayaran():
    folder = Path(mkdtemp())
    (folder / "index.html").write_text("""<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="utf-8">
    <meta name="color-scheme" content="light dark">
    <title>Pembayaran</title>
</head>
<body style="font: 14px Arial; margin: 0">
    <form id="bayar">
        <label for="uang">Uang bayar (Rp)</label><br>
        <input type="number" id="uang" min="0" required style="padding: 8px; margin-top: 6px; width: 45%">
        <button style="padding: 8px; cursor: pointer">Hitung kembalian</button>
    </form>
    <p id="hasil"></p>

    <script type="module">
        import "./kembalian.js";
    </script>
</body>
</html>
""", encoding="utf-8")
    (folder / "kembalian.js").write_text("""let total = 0;
let uang = document.getElementById("uang");
let hasil = document.getElementById("hasil");

window.addEventListener("message", function(event) {
    if (event.source == window.parent && event.data.type == "streamlit:render") {
        if (total != event.data.args.total) {
            total = event.data.args.total;
            hasil.innerText = "";
        }
    }
});

uang.oninput = function() {
    hasil.innerText = "";
};

document.getElementById("bayar").onsubmit = function(event) {
    event.preventDefault();
    let kembali = Number(uang.value) - total;

    if (kembali < 0) {
        hasil.innerText = "Uang kurang Rp" + (-kembali).toLocaleString("id-ID");
    } else if (kembali == 0) {
        hasil.innerText = "Uang pas";
    } else {
        hasil.innerText = "Kembalian Rp" + kembali.toLocaleString("id-ID");
    }

    window.parent.postMessage({
        isStreamlitMessage: true,
        type: "streamlit:setComponentValue",
        value: Date.now()
    }, "*");
};

window.parent.postMessage({
    isStreamlitMessage: true,
    type: "streamlit:componentReady",
    apiVersion: 1
}, "*");

window.parent.postMessage({
    isStreamlitMessage: true,
    type: "streamlit:setFrameHeight",
    height: 110
}, "*");
""", encoding="utf-8")
    return folder

folder = buat_pembayaran()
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
