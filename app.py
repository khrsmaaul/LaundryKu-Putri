import streamlit as st


def hitung_laundry(berat_kg, jenis_layanan, status_member):
    # Validasi dan tarif
    if berat_kg <= 0:
        return None
    if jenis_layanan == "reguler":
        tarif_per_kg, estimasi = 7000, "2 hari"
    elif jenis_layanan == "ekspres":
        tarif_per_kg, estimasi = 12000, "6 jam"
    else:
        return None

    # Diskon berat
    if berat_kg >= 10:
        diskon_berat = 15
    elif berat_kg >= 5:
        diskon_berat = 10
    else:
        diskon_berat = 0

    # Diskon member
    if status_member == "gold":
        diskon_member = 5
    elif status_member == "silver":
        diskon_member = 3
    else:
        diskon_member = 0

    subtotal = berat_kg * tarif_per_kg
    total_diskon = diskon_berat + diskon_member
    potongan = subtotal * total_diskon / 100
    return {
        "subtotal": subtotal,
        "total_diskon": total_diskon,
        "potongan": potongan,
        "total_bayar": subtotal - potongan,
        "estimasi": estimasi,
    }


def rupiah(angka):
    return "Rp" + f"{angka:,.0f}".replace(",", ".")


st.set_page_config(page_title="LaundryKu Hitung", page_icon="🧺")
st.title("🧺 LaundryKu Hitung")
st.caption("Laundry Bersih Jaya")

nama = st.text_input("Nama pelanggan")
berat = st.number_input("Berat cucian (kg)", value=0.0, step=0.5, format="%.1f")
layanan = st.selectbox("Jenis layanan", ["reguler", "ekspres"])
member = st.selectbox("Status member", ["non", "silver", "gold"])

if st.button("Hitung", type="primary"):
    hasil = hitung_laundry(berat, layanan, member)
    if nama.strip() == "":
        st.error("Input tidak valid. Nama pelanggan harus diisi.")
    elif hasil is None:
        st.error("Input tidak valid. Berat harus lebih dari 0 kg.")
    else:
        berat_teks = f"{berat:.1f}".replace(".", ",")
        st.code(
            "===== STRUK LAUNDRYKU =====\n"
            f"Pelanggan    : {nama}\n"
            f"Layanan      : {layanan} ({berat_teks} kg)\n"
            f"Subtotal     : {rupiah(hasil['subtotal'])}\n"
            f"Total diskon : {hasil['total_diskon']}% ({rupiah(hasil['potongan'])})\n"
            f"TOTAL BAYAR  : {rupiah(hasil['total_bayar'])}\n"
            f"Estimasi     : {hasil['estimasi']}\n"
            "===========================",
            language=None,
        )
