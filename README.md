# Analisis US Accidents

Dasbor web untuk menganalisis dataset **US Accidents (2016–2023)** dari Kaggle.
Unggah file CSV, pilih jenis analisis, lalu lihat negara bagian, jam, hari,
cuaca, dan tahun yang paling parah dalam bentuk grafik batang, donat, garis,
dan peta panas.

Pengolahan data berjalan **sepenuhnya di browser**, jadi file CSV tidak dikirim
ke server dan file besar tetap bisa dibaca secara bertahap (streaming).

## Fitur

- Unggah atau seret file CSV (contoh: `US_Accidents_March23.csv`)
- Mode demo dengan data simulasi 200.000 baris
- Analisis negara bagian, tingkat keparahan, jam dan hari, tren tahun dan bulan, serta cuaca
- "Parah" berarti severity 3 atau 4; peringkat persentase parah hanya memakai kategori dengan jumlah kasus cukup besar

## Struktur proyek

```
us-accidents/
├── app.py            # aplikasi Streamlit (menampilkan index.html)
├── index.html        # dasbor (HTML, CSS, JS dalam satu file)
├── requirements.txt  # dependensi Python
└── README.md
```

## Menjalankan secara lokal

```bash
pip install -r requirements.txt
streamlit run app.py
```

Alternatif tanpa Python: cukup buka `index.html` langsung di browser.

## Deploy ke Streamlit Community Cloud

1. Push `app.py`, `index.html`, `requirements.txt`, dan `README.md` ke GitHub (di root repo).
2. Buka share.streamlit.io, pilih repo dan branch `main`.
3. Main file path: `app.py`, lalu Deploy.

## Dataset

Unduh dari Kaggle: *US Accidents (A Countrywide Traffic Accident Dataset)*.
Kolom yang dipakai: `Severity`, `Start_Time`, `State`, `Weather_Condition`.
