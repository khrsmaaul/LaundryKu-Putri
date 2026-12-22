# 🧺 LaundryKu Hitung

Aplikasi web untuk menghitung biaya laundry kiloan di Laundry Bersih Jaya. Dibuat dengan Python dan Streamlit sebagai proyek UAS Pemrograman Dasar.

**Coba langsung:** https://laundryku-putri.streamlit.app/

## Fitur
- Hitung biaya layanan reguler atau ekspres
- Diskon otomatis berdasarkan berat dan status member
- Struk berisi total bayar dan estimasi selesai
- Validasi nama dan berat cucian

## Aturan Tarif

| Layanan | Tarif per kg | Estimasi |
|---|---|---|
| Reguler | Rp7.000 | 2 hari |
| Ekspres | Rp12.000 | 6 jam |

| Diskon | Syarat | Potongan |
|---|---|---|
| Berat | minimal 10 kg | 15% |
| Berat | 5 sampai kurang dari 10 kg | 10% |
| Member | gold | 5% |
| Member | silver | 3% |

Diskon berat dan diskon member dijumlahkan.

## Cara Menjalankan

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

Aplikasi terbuka di http://localhost:8501.

## Cara Menggunakan
1. Isi nama pelanggan dan berat cucian.
2. Pilih jenis layanan dan status member.
3. Klik **Hitung**.

## Pembuat
Putri Dewi Aryanti, Kelas 1B, Teknologi Informasi, UIN Salatiga
