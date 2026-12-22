let total = 0;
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
