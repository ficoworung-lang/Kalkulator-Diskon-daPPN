import streamlit as st

st.set_page_config(
    page_title="Kalkulator Diskon & PPN",
    page_icon="🧾",
    layout="centered",
)

# Data promo/voucher referensi untuk nomor urut 1 sampai 50
PROMO_URUTAN = {
    i: {
        "kode_promo": f"PROMO-{i:02d}",
        "nama_promo": f"Paket Promo Urutan #{i}",
        "diskon_persen": float(((i - 1) % 30) + 5),  # 5% sampai 34%
        "ppn_persen": 11.0,
    }
    for i in range(1, 51)
}


def petakan_nomor_urut(no_input: int) -> int:
    """Nomor 1-50 tetap; nomor 50 ke atas (> 50) kembali mulai dari 1."""
    if no_input < 1:
        return 1
    return ((no_input - 1) % 50) + 1


def format_rupiah(nominal: float) -> str:
    return f"Rp {nominal:,.0f}".replace(",", ".")


st.title("🧾 Kalkulator Diskon Belanja & PPN")
st.caption("Aturan nomor urut: 1–50 sesuai urutan; nomor 50 ke atas kembali ke nomor 1.")

st.divider()

no_urut_input = st.number_input(
    "Nomor Urut Belanja / Promo",
    min_value=1,
    max_value=500,
    value=1,
    step=1,
)

no_aktif = petakan_nomor_urut(int(no_urut_input))
promo_aktif = PROMO_URUTAN[no_aktif]
is_kembali = int(no_urut_input) > 50

if is_kembali:
    st.info(
        f"Nomor input **{int(no_urut_input)}** di atas 50, sehingga kembali ke **Nomor {no_aktif}** ({promo_aktif['kode_promo']})."
    )
else:
    st.success(
        f"Nomor input **{int(no_urut_input)}** menggunakan **Nomor {no_aktif}** ({promo_aktif['kode_promo']})."
    )

st.subheader("Input Belanja")
harga_awal = st.number_input(
    "Harga Awal Belanja (Rp)",
    min_value=0,
    value=100000,
    step=5000,
)

pakai_promo_urutan = st.checkbox(
    f"Gunakan diskon bawaan nomor {no_aktif} ({promo_aktif['diskon_persen']:.0f}%)",
    value=True,
)

diskon_persen = st.number_input(
    "Persentase Diskon (%)",
    min_value=0.0,
    max_value=100.0,
    value=promo_aktif["diskon_persen"] if pakai_promo_urutan else 10.0,
    step=1.0,
)

ppn_persen = st.number_input(
    "Tarif PPN (%)",
    min_value=0.0,
    max_value=100.0,
    value=promo_aktif["ppn_persen"],
    step=0.5,
)

# Perhitungan diskon dan PPN
nominal_diskon = harga_awal * (diskon_persen / 100.0)
harga_setelah_diskon = harga_awal - nominal_diskon
nominal_ppn = harga_setelah_diskon * (ppn_persen / 100.0)
total_bayar = harga_setelah_diskon + nominal_ppn

st.divider()
st.subheader("Ringkasan Pembayaran")

col1, col2 = st.columns(2)
col1.metric("Nomor Terpetakan", f"No. {no_aktif}")
col2.metric("Total Bayar", format_rupiah(total_bayar))

st.write(f"- **Harga Awal:** {format_rupiah(harga_awal)}")
st.write(f"- **Potongan Diskon ({diskon_persen:.1f}%):** -{format_rupiah(nominal_diskon)}")
st.write(f"- **Harga Setelah Diskon:** {format_rupiah(harga_setelah_diskon)}")
st.write(f"- **PPN ({ppn_persen:.1f}%):** +{format_rupiah(nominal_ppn)}")
st.write(f"- **Total Akhir:** **{format_rupiah(total_bayar)}**")

with st.expander("Lihat Daftar Nomor Urut 1–50"):
    rows = [
        {
            "No. Urut": k,
            "Kode": v["kode_promo"],
            "Diskon (%)": f"{v['diskon_persen']:.0f}%",
            "PPN (%)": f"{v['ppn_persen']:.0f}%",
        }
        for k, v in PROMO_URUTAN.items()
    ]
    st.dataframe(rows, use_container_width=True, hide_index=True)
