# AquaSense

AquaSense adalah aplikasi Streamlit untuk analisis kualitas air tanah dan karakterisasi akuifer.

## Dashboard

Dashboard berfungsi sebagai halaman pengenalan AquaSense, dengan ringkasan fitur, alur kerja, parameter yang didukung, dan navigasi ke Data Management. Statistik dan grafik analisis tetap tersedia pada halaman analisis masing-masing.

## Bahasa Antarmuka

Gunakan pilihan **Language / Bahasa** di bagian atas sidebar untuk beralih antara English dan Bahasa Indonesia. Pilihan tersimpan selama sesi aplikasi; label navigasi dan teks antarmuka utama mengikuti bahasa yang dipilih.

## Struktur Folder

```text
python code/
|-- app.py
|-- i18n.py
|-- reference_database.py
|-- test_reference_database.py
|-- test_i18n.py
|-- requirements.txt
|-- README.md
|-- aquasense_template.csv
```

## Instalasi di VS Code

1. Buka folder proyek di VS Code.
2. Buka Terminal.
3. Buat lingkungan Python:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

4. Jalankan aplikasi:

```powershell
streamlit run app.py
```

## Format CSV

Kolom minimum:

```csv
ID_Sumur,Latitude,Longitude,Elevasi_m,pH,TDS_mgL,EC_uScm,Temperatur_C,Kedalaman_MAT_m,Elevasi_MAT_m,Litologi,Jenis_Akuifer,Ketebalan_Akuifer_m,Konduktivitas_Hidraulik_m_hari
SW-001,-6.18,106.80,70,7.2,650,980,27.1,5.0,65,Aluvium,Akuifer Bebas,20,8.5
```

Kolom koordinat, numerik, dan kategorikal harus dipisahkan oleh koma. Gunakan titik sebagai pemisah desimal.

## Troubleshooting

- Kolom wajib hilang: unduh template CSV lalu lengkapi seluruh nama kolom.
- File Excel tidak terbaca: pastikan worksheet pertama berisi tabel, dan `openpyxl` sudah terpasang.
- Numerik terbaca sebagai teks: gunakan angka tanpa satuan dan titik sebagai desimal.
- Koordinat invalid: gunakan latitude -90 sampai 90 dan longitude -180 sampai 180.
- IDW tidak tersedia: diperlukan sedikitnya 3 koordinat unik yang tidak kolinear dengan nilai parameter valid; aplikasi menampilkan titik pengamatan dan peringatan.
- Tipe CRS salah: ubah pilihan CRS sumber pada sidebar sebelum melakukan transformasi UTM.

## Mengubah Sistem Koordinat

Pilih **UTM** untuk transformasi ke zona 48S, 49S, atau 50S. Pilih **DMS** untuk menampilkan Longitude/Latitude dalam derajat-menit-detik. Pilihan ini memperbarui seluruh peta sekaligus.

## Peta Interpolasi

Peta numerik kualitas air, karakteristik akuifer, dan elevasi MAT menggunakan IDW pangkat 2. Interpolasi memakai nilai valid per parameter; koordinat berulang dirata-ratakan hanya saat menghitung permukaan dan tidak mengubah data pengamatan. Peta MAT menambahkan garis kontur dari permukaan IDW. Litologi dan jenis akuifer menggunakan Nearest Neighbor pada CRS UTM terproyeksi, dengan warna kategori dinamis dari data dan masker convex hull. Koordinat duplikat dengan kategori berbeda dikeluarkan dari interpolasi dan ditandai sebagai konflik, tanpa memilih kategori acak. Jika sel grid berjarak sama dari beberapa titik, pemecahan seri deterministik mengikuti urutan kategori. Kedua metode membatasi hasil ke convex hull; area di luarnya ditampilkan sebagai No Data. Hasil kategori adalah estimasi indikatif, bukan batas geologi atau akuifer terverifikasi. Jika jumlah atau sebaran titik tidak cukup, aplikasi menampilkan titik dan peringatan.

Jalankan pengujian dengan:

```powershell
python -m unittest discover -v
```

## Reference Database

Halaman **Reference Database** berisi topik geologi dan hidrogeologi yang dapat ditelusuri menurut kategori dan subkategori, dengan pencarian teks, filter kata kunci, ringkasan konsep, rumus bila relevan, klasifikasi, aplikasi, keterbatasan, dan tautan ke sumber. Rekomendasi topik hanya dipicu oleh kolom berisi data pada dataset aktif; rekomendasi tersebut bukan interpretasi otomatis atas lokasi. Entri memisahkan ringkasan konsep dari bukti geologi lokasi, dan sumber regional tidak dianggap mewakili area studi di luar cakupannya. Acuan ringkas lama tetap tersedia dengan penanda bahwa nilainya bukan standar universal atau nasihat kesehatan.

Jalankan uji katalog dengan:

```powershell
python -m unittest test_reference_database -v
```
