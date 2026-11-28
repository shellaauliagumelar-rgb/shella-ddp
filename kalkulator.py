import streamlit as st

# Konfigurasi halaman
st.set_page_config(
    page_title="Aesthecel bucket Calculator",
    page_icon="💐",
    layout="wide"
)

# Tema warna
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #E0F2FE, #FCE7F3, #FFF4C2);
    color: #334155;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #BAE6FD, #FBCFE8, #FEF3C7);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #567A9F !important;
}

div[data-testid="stMetric"] {
    background: linear-gradient(135deg, #DBEAFE, #FCE7F3);
    border: 1px solid #D6E4F0;
    padding: 20px;
    border-radius: 18px;
}

div[data-testid="stMetricValue"] {
    color: #567A9F;
}

div.stButton > button {
    background: linear-gradient(90deg, #7DD3FC, #F9A8D4, #FDE68A);
    color: #334155;
    border: none;
    border-radius: 12px;
    height: 3em;
    width: 100%;
    font-weight: bold;
}

div.stButton > button:hover {
    border: 1px solid #93C5FD;
    color: #334155;
}

</style>
""", unsafe_allow_html=True)


# Daftar buket dan harga
produk = {
    "Buket Mawar": 85000,
    "Buket Lily": 100000,
    "Buket Tulip": 120000,
    "Buket Mix Flower": 150000,
    "Buket Snack": 75000,
    "Buket Custom": 200000
}


# Format Rupiah
def rupiah(angka):
    return f"Rp {angka:,.0f}".replace(",", ".")


# Sidebar
with st.sidebar:

    st.title("💐 Bloom Bouquet")

    st.caption("Bouquet Sales Management")

    st.divider()

    st.subheader("🌷 Daftar Produk")

    for nama_produk, harga in produk.items():
        st.write(f"• {nama_produk}")
        st.caption(rupiah(harga))

    st.divider()

    st.info(
        "Aplikasi untuk membantu menghitung "
        "transaksi penjualan buket."
    )

    st.caption("Sky Blue × Light Pink × Butter Yellow")


# Header
st.title("💐 Bouquet Sales Calculator")

st.subheader("🌷 Bloom with Love")

st.write(
    "Aplikasi sederhana untuk menghitung transaksi "
    "penjualan buket secara praktis."
)

st.divider()


# Layout input
col1, col2 = st.columns([1.2, 1])

with col1:

    st.subheader("🛍️ Input Pesanan")

    pelanggan = st.text_input("Nama Pelanggan")

    pilihan_buket = st.selectbox(
        "Pilih Jenis Buket",
        list(produk.keys())
    )

    harga = produk[pilihan_buket]

    st.metric("💐 Harga Satuan", rupiah(harga))

    jumlah = st.number_input(
        "Jumlah Buket",
        min_value=1,
        max_value=100,
        value=1
    )

    wrapping = st.number_input(
        "Biaya Wrapping Tambahan",
        min_value=0,
        value=5000,
        step=1000
    )

    diskon = st.slider(
        "Diskon (%)",
        0,
        50,
        0
    )


with col2:

    st.subheader("✨ Informasi Produk")

    st.markdown("""
    ### 🌸 Chell with Flowers

    Temukan berbagai pilihan buket
    untuk hadiah dan momen spesial.

    **Kategori Produk:**

    - 🌹 Buket Mawar
    - 🌷 Buket Tulip
    - 🌼 Buket Lily
    - 💐 Mix Flower
    - 🍫 Buket Snack
    - 🎀 Buket Custom

    **Fitur Sistem:**

    - Perhitungan otomatis
    - Diskon transaksi
    - Biaya wrapping
    - Ringkasan pembelian
    """)


st.divider()


# Tombol transaksi
if st.button("🌷 Hitung Total Pembelian"):

    if pelanggan.strip() == "":
        st.warning("Nama pelanggan harus diisi.")

    else:

        subtotal = harga * jumlah
        total_wrapping = wrapping * jumlah
        total_sebelum_diskon = subtotal + total_wrapping
        potongan = total_sebelum_diskon * diskon / 100
        total = total_sebelum_diskon - potongan

        st.header("🧾 Ringkasan Pesanan")

        st.success(
            f"Pesanan berhasil dihitung untuk {pelanggan}!"
        )

        # Kartu ringkasan
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("💐 Produk", pilihan_buket)

        with col2:
            st.metric("🛍️ Jumlah", f"{jumlah} buket")

        with col3:
            st.metric("💗 Diskon", f"{diskon}%")

        st.divider()

        # Hasil pembayaran
        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "💰 Subtotal Produk",
                rupiah(subtotal)
            )

        with col2:
            st.metric(
                "🎀 Total Wrapping",
                rupiah(total_wrapping)
            )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "🌼 Potongan Diskon",
                rupiah(potongan)
            )

        with col2:
            st.metric(
                "💳 Total Pembayaran",
                rupiah(total)
            )

        st.divider()

        # Rincian transaksi
        st.subheader("📋 Detail Transaksi")

        st.write(f"👤 Pelanggan: {pelanggan}")

        st.write(f"💐 Produk: {pilihan_buket}")

        st.write(f"🔢 Jumlah: {jumlah} buket")

        st.write(f"💵 Harga satuan: {rupiah(harga)}")

        st.write(f"🛍️ Subtotal produk: {rupiah(subtotal)}")

        st.write(f"🎀 Biaya wrapping: {rupiah(total_wrapping)}")

        st.write(f"🌼 Diskon: {diskon}%")

        st.write(f"💗 Potongan: {rupiah(potongan)}")

        st.info(
            f"Total yang harus dibayar: {rupiah(total)}"
        )

        st.balloons()

        st.caption(
            "💐 Thank you for choosing Bloom with Love!"
        )