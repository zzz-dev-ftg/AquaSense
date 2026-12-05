"""Centralized interface translations for AquaSense."""

from __future__ import annotations

import re
from typing import Any


_INDONESIAN_TO_ENGLISH = {
    "Data & Navigasi": "Data & Navigation",
    "Data Management": "Data Management",
    "Cleaning Data & Validasi": "Data Cleaning & Validation",
    "Kelola sumber data dan filter yang digunakan oleh seluruh halaman.": (
        "Manage the data source and filters used throughout the application."
    ),
    "Sumber data": "Data source",
    "Dataset Sintetis": "Synthetic Dataset",
    "Upload Dataset": "Upload Dataset",
    "Unggah CSV atau Excel": "Upload CSV or Excel",
    "Reset ke dataset sintetis": "Reset to synthetic dataset",
    "Download Template Dataset (.csv)": "Download Dataset Template (.csv)",
    "Format tidak didukung. Gunakan file CSV atau Excel.": (
        "Unsupported format. Use a CSV or Excel file."
    ),
    "File tidak dapat dibaca: {error}": "Unable to read file: {error}",
    "Dataset belum tersedia atau tidak memiliki baris.": (
        "The dataset is unavailable or contains no rows."
    ),
    "Jumlah baris": "Number of rows",
    "Jumlah kolom": "Number of columns",
    "Baris duplikat": "Duplicate rows",
    "Nama dan tipe kolom": "Column names and data types",
    "Kolom": "Column",
    "Tipe Data": "Data Type",
    "Filter Analisis": "Analysis Filters",
    "Litologi": "Lithology",
    "Jenis akuifer": "Aquifer type",
    "ID sumur": "Well ID",
    "Reset filter": "Reset filters",
    "Dataset tidak dapat diproses. Periksa kelengkapan kolom wajib.": (
        "The dataset could not be processed. Check that all required columns are present."
    ),
    "Pratinjau Dataset": "Dataset Preview",
    "Cleaning Data & Validasi": "Data Cleaning & Validation",
    "Data awal": "Initial records",
    "Duplikat": "Duplicates",
    "Missing awal": "Initial missing values",
    "Data tidak valid": "Invalid records",
    "Data ditangani": "Records handled",
    "Data akhir": "Final records",
    (
        "Duplikat dihapus, missing numerik diisi median, missing kategorikal diisi modus. "
        "Koordinat dan parameter penting di luar rentang ditandai dan koordinat tidak valid dibuang."
    ): (
        "Duplicates were removed, missing numeric values were filled with the median, "
        "and missing categorical values with the mode. Out-of-range coordinates and "
        "key parameters were flagged, and invalid coordinates were excluded."
    ),
    "Dataset mentah": "Raw dataset",
    "Dataset bersih": "Cleaned dataset",
    "Statistical Analysis": "Statistical Analysis",
    "Tidak ada hasil untuk filter saat ini.": (
        "No results match the current filters."
    ),
    "Statistik deskriptif": "Descriptive Statistics",
    "Variabel X": "X variable",
    "Variabel Y": "Y variable",
    "Spatial Visualization": "Spatial Visualization",
    "Pengaturan Peta": "Map Settings",
    "Sistem koordinat grid": "Map coordinate system",
    "Zona UTM": "UTM zone",
    "CRS sumber koordinat": "Coordinate source CRS",
    "Ukuran simbol titik": "Observation marker size",
    "Tampilkan label ID sumur": "Show well ID labels",
    "Resolusi interpolasi": "Interpolation resolution",
    "Jumlah kelas kontur": "Number of contour levels",
    (
        "Tidak ada pasangan latitude/longitude geografis yang valid untuk peta. "
        "Periksa kolom koordinat dan CRS sumber pada pengaturan peta."
    ): (
        "No valid geographic latitude/longitude pairs are available for mapping. "
        "Check the coordinate columns and source CRS in Map Settings."
    ),
    "Transformasi koordinat gagal: {error}": "Coordinate transformation failed: {error}",
    "Jenis peta": "Map type",
    "Parameter kualitas air": "Water quality parameter",
    "Parameter interpolasi": "Interpolation parameter",
    "Parameter karakteristik": "Aquifer parameter",
    (
        "Nearest Neighbor menggunakan jarak pada CRS terproyeksi. "
        "Sebaran kategori adalah estimasi indikatif, bukan batas "
        "geologi/akuifer yang telah diverifikasi."
    ): (
        "Nearest Neighbor uses distances in a projected CRS. Category distributions "
        "are indicative estimates, not verified geological or aquifer boundaries."
    ),
    "Unduhan peta": "Map Downloads",
    "Grafik Hubungan Hidrogeologi": "Hydrogeological Relationship Charts",
    "Pilih grafik": "Select a chart",
    "Kedalaman MAT terhadap TDS": "Groundwater Depth vs TDS",
    "TDS terhadap EC": "TDS vs EC",
    "Ketebalan terhadap Konduktivitas": "Aquifer Thickness vs Hydraulic Conductivity",
    "pH berdasarkan Litologi": "pH by Lithology",
    "Hydrogeological Interpretation": "Hydrogeological Interpretation",
    "Ekspor data dan laporan": "Export Data and Reports",
    "Download Dataset Hasil Cleaning (.csv)": "Download Cleaned Dataset (.csv)",
    "Download Laporan Statistik (.txt)": "Download Statistical Report (.txt)",
    "Download Hasil Interpretasi (.txt)": "Download Interpretation (.txt)",
    "Download Laporan Gabungan (.txt)": "Download Combined Report (.txt)",
    "Produk bantuan": "Helpful Tools",
    (
        "**Ekspor peta:** Gunakan tombol di Spatial Visualization untuk menghasilkan "
        "PNG 300 DPI, JPG 300 DPI, atau PDF. Pengaturan UTM/DMS aktif tetap dipertahankan."
    ): (
        "**Map export:** Use the buttons in Spatial Visualization to export PNG at "
        "300 DPI, JPG at 300 DPI, or PDF. The active UTM/DMS settings are preserved."
    ),
    (
        "**Mengubah sistem koordinat:** Pilih UTM untuk Easting/Northing dan zona "
        "48S/49S/50S, atau pilih DMS untuk derajat-menit-detik WGS84."
    ): (
        "**Changing the coordinate system:** Choose UTM for Easting/Northing in zones "
        "48S/49S/50S, or DMS to display WGS84 coordinates in degrees, minutes, and seconds."
    ),
    "Reference Database": "Reference Database",
    (
        "Jelajahi konsep geologi dan hidrogeologi, metode, rumus, klasifikasi, "
        "serta sumber yang dapat ditelusuri. Ringkasan ini bersifat edukatif dan "
        "tidak menggantikan pemetaan, pengujian lapangan, atau standar yang berlaku."
    ): (
        "Explore traceable geological and hydrogeological concepts, methods, equations, "
        "classifications, and sources. This educational material does not replace mapping, "
        "field testing, or applicable standards."
    ),
    "Mineralogi, petrologi, stratigrafi, struktur, geomorfologi, geologi teknik, vulkanologi, dan geologi ekonomi.": (
        "Mineralogy, petrology, stratigraphy, structure, geomorphology, engineering geology, volcanology, and economic geology."
    ),
    "Sistem akuifer, parameter hidraulik, aliran, kualitas air, imbuhan, kontaminasi, pemetaan, dan pengelolaan.": (
        "Aquifer systems, hydraulic properties, flow, water quality, recharge, contamination, mapping, and management."
    ),
    "Topik tersedia": "Available topics",
    "Rekomendasi berdasarkan kolom dataset aktif": (
        "Recommendations based on active dataset columns"
    ),
    (
        "Saran hanya dipicu oleh kolom berisi data pada dataset terfilter; "
        "ini bukan interpretasi otomatis atau verifikasi geologi."
    ): (
        "Suggestions are based only on populated columns in the filtered dataset; "
        "they are not automated interpretations or geological verification."
    ),
    "Semua kategori": "All categories",
    "Semua subkategori": "All subcategories",
    "Kategori utama": "Main category",
    "Subkategori": "Subcategory",
    "Cari topik, istilah, metode, aplikasi, atau penulis sumber": (
        "Search topics, terms, methods, applications, or source authors"
    ),
    "Filter kata kunci": "Filter keywords",
    "Contoh: groundwater flow, Darcy, Earle": (
        "Example: groundwater flow, Darcy, Earle"
    ),
    "{count} topik sesuai filter.": "{count} topics match the filters.",
    "Tidak ada topik yang cocok. Ubah kata pencarian atau filter.": (
        "No matching topics. Change the search term or filters."
    ),
    "Jelajahi topik": "Browse Topics",
    "Buka detail topik": "Open topic details",
    "Definisi / ringkasan": "Definition / Summary",
    "Penjelasan": "Explanation",
    "Signifikansi dan hubungan hidrogeologi": (
        "Significance and Hydrogeological Relationships"
    ),
    "Persamaan": "Equation",
    "Klasifikasi / konsep terkait": "Classification / Related Concepts",
    "Aplikasi": "Applications",
    "Topik terkait": "Related Topics",
    "Batas interpretasi": "Interpretation limits",
    "Referensi dan sumber": "References and Sources",
    "Buka sumber asli": "Open original source",
    "Acuan ringkas yang sudah ada di AquaSense": (
        "Existing AquaSense Quick Reference"
    ),
    (
        "Nilai berikut diwarisi dari logika aplikasi yang sudah ada. "
        "Anggap sebagai acuan internal awal, bukan batas universal, "
        "rekomendasi kesehatan, atau pengganti standar resmi terkini."
    ): (
        "The following values are inherited from existing application logic. Treat them "
        "as preliminary internal references, not universal limits, health advice, or a "
        "replacement for current official standards."
    ),
    "Acuan internal": "Internal reference",
    "Nilai / interpretasi": "Value / interpretation",
    (
        "Ringkasan topik ditulis ulang untuk pembelajaran. Sumber umum atau regional "
        "tidak membuktikan formasi, litologi, umur, struktur, maupun kondisi akuifer "
        "pada lokasi dataset tanpa data geologi yang sesuai."
    ): (
        "Topic summaries are rewritten for learning. General or regional sources do not "
        "establish the formation, lithology, age, structure, or aquifer conditions at a "
        "dataset location without appropriate geological data."
    ),
    "Sumur pengamatan": "Observation wells",
    "Titik pengamatan": "Observation points",
    "Titik pengamatan valid": "Valid observation points",
    "Batas convex hull": "Convex hull boundary",
    "IDW pangkat 2": "IDW power 2",
    "Area di luar convex hull ditampilkan sebagai No Data.": (
        "Areas outside the convex hull are shown as No Data."
    ),
    "Easting (m)": "Easting (m)",
    "Northing (m)": "Northing (m)",
    "Longitude": "Longitude",
    "Latitude": "Latitude",
    "Elevasi MAT (m)": "Groundwater head elevation (m)",
    "Kedalaman MAT (m)": "Groundwater depth (m)",
    "Ketebalan Akuifer (m)": "Aquifer thickness (m)",
    "Konduktivitas Hidraulik (m/hari)": "Hydraulic Conductivity (m/day)",
    "Sebaran satuan geologi dan titik pengamatan": (
        "Geological units and observation points"
    ),
    "Peta Kualitas Air": "Groundwater Quality Map",
    "Peta Kontur Elevasi MAT": "Groundwater Head Contour Map",
    "Peta Interpolasi IDW": "IDW Interpolation Map",
    "Peta Karakteristik Akuifer": "Aquifer Characteristics Map",
    "Peta Persebaran Litologi (Nearest Neighbor)": (
        "Lithology Distribution (Nearest Neighbor)"
    ),
    "Peta Persebaran Jenis Akuifer (Nearest Neighbor)": (
        "Aquifer Type Distribution (Nearest Neighbor)"
    ),
    "Peta Interpolasi": "Interpolation Map",
    "Peta Persebaran": "Distribution Map",
    "Kualitas Air": "Water Quality",
    "Karakteristik Akuifer": "Aquifer Characteristics",
    "Elevasi Muka Air Tanah": "Groundwater Head Elevation",
    "Peta Interpolasi dan Kontur Elevasi Muka Air Tanah": (
        "Groundwater Head Elevation Interpolation and Contours"
    ),
    "Peta Interpolasi Kualitas Air - {parameter}": (
        "Groundwater Quality Interpolation Map - {parameter}"
    ),
    "Peta Interpolasi IDW - {parameter}": "IDW Interpolation Map - {parameter}",
    "Peta Interpolasi Karakteristik Akuifer - {parameter}": (
        "Aquifer Characteristics Interpolation Map - {parameter}"
    ),
    "Peta Interpolasi {parameter}": "Interpolation Map - {parameter}",
    "Peta Persebaran {parameter} - Nearest Neighbor": (
        "{parameter} Distribution - Nearest Neighbor"
    ),
    "Nearest Neighbor": "Nearest Neighbor",
    "Groundwater analytics platform": "Platform analitik air tanah",
    "Understand Your Groundwater, Through Data.": (
        "Pahami Air Tanah Anda, Melalui Data."
    ),
    "Groundwater quality analysis, spatial visualization, and geological integration in one research-focused platform.": (
        "Analisis kualitas air tanah, visualisasi spasial, dan integrasi geologi dalam satu platform untuk riset."
    ),
    "Groundwater analytics": "Analitik air tanah",
    "Groundwater Analytics": "Analitik Air Tanah",
    "Explore AquaSense": "Jelajahi AquaSense",
    "Discover Features": "Jelajahi Fitur",
    "About AquaSense": "Tentang AquaSense",
    "From field data to clearer understanding": (
        "Dari data lapangan menuju pemahaman yang lebih jelas"
    ),
    "A platform for groundwater research": "Platform untuk riset air tanah",
    "Measurements": "Pengukuran",
    "Analysis": "Analisis",
    "Insights": "Wawasan",
    "One connected workspace": "Satu ruang kerja terpadu",
    "Core Features": "Fitur Utama",
    "Tools to move from measured groundwater data to interpretable maps and research outputs.": (
        "Perangkat untuk mengolah data air tanah menjadi peta yang dapat ditafsirkan dan keluaran riset."
    ),
    "A clear, repeatable process": "Proses yang jelas dan dapat diulang",
    "How It Works": "Cara Kerja",
    "A guided workflow keeps data preparation, analysis, and reporting in one place.": (
        "Alur terpandu menyatukan persiapan data, analisis, dan pelaporan."
    ),
    "Explore supported measurements": "Kenali parameter yang didukung",
    "Supported Parameters": "Parameter yang Didukung",
    "Available fields depend on the active dataset and its valid measurements.": (
        "Kolom yang tersedia bergantung pada dataset aktif dan pengukuran yang valid."
    ),
    "Groundwater Quality": "Kualitas Air Tanah",
    "Aquifer Characteristics": "Karakteristik Akuifer",
    "Transmissivity (T), when provided": "Transmisivitas (T), jika tersedia",
    "Groundwater Level / MAT": "Muka Air Tanah / MAT",
    "Aquifer Thickness": "Ketebalan Akuifer",
    "Other recognized numeric aquifer fields": (
        "Parameter akuifer numerik lain yang dikenali"
    ),
    "Additional numeric aquifer properties are available when present in the dataset and recognized by the application.": (
        "Parameter akuifer numerik tambahan dapat digunakan jika tersedia dalam dataset dan dikenali aplikasi."
    ),
    "Built for practical analysis": "Dirancang untuk analisis terapan",
    "Why AquaSense?": "Mengapa AquaSense?",
    "Ready to Explore Your Groundwater Data?": (
        "Siap Menjelajahi Data Air Tanah Anda?"
    ),
    "Start transforming groundwater measurements into meaningful hydrogeological insights with AquaSense.": (
        "Mulai ubah pengukuran air tanah menjadi wawasan hidrogeologi yang bermakna dengan AquaSense."
    ),
    "Get Started": "Mulai",
    "Data Cleaning": "Pembersihan Data",
    "Import, validate, and manage groundwater data.": (
        "Impor, validasi, dan kelola data air tanah."
    ),
    "Prepare datasets by handling gaps and invalid values.": (
        "Siapkan dataset dengan menangani nilai kosong dan tidak valid."
    ),
    "Statistical Analysis": "Analisis Statistik",
    "Explore parameters with statistics and charts.": (
        "Jelajahi parameter melalui statistik dan grafik."
    ),
    "Spatial Visualization": "Visualisasi Spasial",
    "Map parameters and interpolate spatial surfaces.": (
        "Petakan parameter dan interpolasikan permukaan spasial."
    ),
    "Hydrogeological Interpretation": "Interpretasi Hidrogeologi",
    "Interpret groundwater characteristics and conditions.": (
        "Tafsirkan karakteristik dan kondisi air tanah."
    ),
    "Connect geology and groundwater for regional context.": (
        "Padukan geologi dan air tanah untuk konteks regional."
    ),
    "Browse scientific references and supporting guidance.": (
        "Telusuri referensi ilmiah dan panduan pendukung."
    ),
    "Data Export": "Ekspor Data",
    "Download maps, charts, and results for reporting.": (
        "Unduh peta, grafik, dan hasil untuk pelaporan."
    ),
    "Upload Data": "Unggah Data",
    "Import groundwater measurement data into AquaSense.": (
        "Impor data pengukuran air tanah ke AquaSense."
    ),
    "Data Preparation": "Persiapan Data",
    "Clean, validate, and organize the dataset.": (
        "Bersihkan, validasi, dan susun dataset."
    ),
    "Data Analysis": "Analisis Data",
    "Perform statistical and hydrogeological analysis.": (
        "Lakukan analisis statistik dan hidrogeologi."
    ),
    "Generate spatial maps and interpolated distributions.": (
        "Buat peta spasial dan distribusi hasil interpolasi."
    ),
    "Export Results": "Ekspor Hasil",
    "Download maps, graphs, and analytical outputs.": (
        "Unduh peta, grafik, dan keluaran analisis."
    ),
    "Integrated Workflow": "Alur Kerja Terpadu",
    "Combines data management, statistical analysis, and spatial visualization in one platform.": (
        "Menggabungkan pengelolaan data, analisis statistik, dan visualisasi spasial dalam satu platform."
    ),
    "Spatial Understanding": "Pemahaman Spasial",
    "Explore parameter distributions through spatial mapping.": (
        "Pahami distribusi parameter melalui pemetaan spasial."
    ),
    "Data-Driven Interpretation": "Interpretasi Berbasis Data",
    "Ground hydrogeological interpretation in actual measurement data.": (
        "Dasarkan interpretasi hidrogeologi pada data pengukuran aktual."
    ),
    "Research Support": "Dukungan Riset",
    "Download visualizations and analytical outputs for academic work.": (
        "Unduh visualisasi dan keluaran analisis untuk keperluan akademik."
    ),
    "Language / Bahasa": "Language / Bahasa",
    "Recharge area": "Area imbuhan",
    "Water table": "Muka air tanah",
    "Confined aquifer": "Akuifer tertekan",
    "Permeable sediments": "Sedimen permeabel",
    "Low-permeability layer": "Lapisan berpermeabilitas rendah",
    "Koordinat konflik (dikecualikan)": "Conflicting coordinates (excluded)",
    "Batas convex hull": "Convex hull boundary",
    "Titik pengamatan": "Observation points",
    "Sumur pengamatan": "Observation wells",
    "Hydrogeology cross-section showing groundwater flow through layered aquifers": (
        "Penampang hidrogeologi yang menunjukkan aliran air tanah melalui lapisan akuifer"
    ),
}

_ENGLISH_TO_INDONESIAN = {
    english: indonesian
    for indonesian, english in _INDONESIAN_TO_ENGLISH.items()
}
_ENGLISH_TO_INDONESIAN.update({
    "Data & Navigation": "Data & Navigasi",
    "Data Cleaning": "Pembersihan Data",
    "Statistical Analysis": "Analisis Statistik",
    "Spatial Visualization": "Visualisasi Spasial",
    "Hydrogeological Interpretation": "Interpretasi Hidrogeologi",
    "Reference Database": "Basis Data Referensi",
    "Geological Reference": "Referensi Geologi",
    "Hydrogeological Reference": "Referensi Hidrogeologi",
    "General Geology": "Geologi Umum",
    "Mineralogy and Petrology": "Mineralogi dan Petrologi",
    "Stratigraphy and Sedimentology": "Stratigrafi dan Sedimentologi",
    "Structural Geology": "Geologi Struktur",
    "Geomorphology": "Geomorfologi",
    "Volcanology and Geothermal Geology": "Vulkanologi dan Geologi Panas Bumi",
    "Engineering Geology and Geotechnics": "Geologi Teknik dan Geoteknik",
    "Economic Geology": "Geologi Ekonomi",
    "Hydrogeology Fundamentals": "Dasar-Dasar Hidrogeologi",
    "Aquifer Systems": "Sistem Akuifer",
    "Aquifer Properties": "Sifat Akuifer",
    "Groundwater Hydraulics": "Hidraulika Air Tanah",
    "Groundwater Exploration and Testing": "Eksplorasi dan Pengujian Air Tanah",
    "Groundwater Quality and Hydrogeochemistry": "Kualitas Air Tanah dan Hidrogeokimia",
    "Recharge and Discharge": "Imbuhan dan Luahan",
    "Groundwater Contamination": "Pencemaran Air Tanah",
    "Hydrogeological Mapping and Models": "Pemetaan dan Pemodelan Hidrogeologi",
    "Groundwater Management": "Pengelolaan Air Tanah",
    "All categories": "Semua kategori",
    "All subcategories": "Semua subkategori",
    "Groundwater Analytics": "Analitik Air Tanah",
    "Groundwater analytics platform": "Platform analitik air tanah",
    "Understand Your Groundwater, Through Data.": (
        "Pahami Air Tanah Anda, Melalui Data."
    ),
    "Groundwater quality analysis, statistical analysis, and spatial visualization in one research-focused platform.": (
        "Analisis kualitas air tanah, statistik, dan visualisasi spasial dalam satu platform untuk riset."
    ),
    "Explore AquaSense": "Jelajahi AquaSense",
    "Discover Features": "Jelajahi Fitur",
    "About AquaSense": "Tentang AquaSense",
    "From field data to clearer understanding": (
        "Dari data lapangan menuju pemahaman yang lebih jelas"
    ),
    "A platform for groundwater research": "Platform untuk riset air tanah",
    "Measurements": "Pengukuran",
    "Analysis": "Analisis",
    "Insights": "Wawasan",
    "One connected workspace": "Satu ruang kerja terpadu",
    "Core Features": "Fitur Utama",
    "Tools to move from measured groundwater data to interpretable maps and research outputs.": (
        "Perangkat untuk mengolah data air tanah menjadi peta yang dapat ditafsirkan dan keluaran riset."
    ),
    "A clear, repeatable process": "Proses yang jelas dan dapat diulang",
    "How It Works": "Cara Kerja",
    "A guided workflow keeps data preparation, analysis, and reporting in one place.": (
        "Alur terpandu menyatukan persiapan data, analisis, dan pelaporan."
    ),
    "Explore supported measurements": "Kenali parameter yang didukung",
    "Supported Parameters": "Parameter yang Didukung",
    "Available fields depend on the active dataset and its valid measurements.": (
        "Kolom yang tersedia bergantung pada dataset aktif dan pengukuran yang valid."
    ),
    "Groundwater Quality": "Kualitas Air Tanah",
    "Geology": "Geologi",
    "Stratigraphy & Lithology": "Stratigrafi & Litologi",
    "Hydrogeology": "Hidrogeologi",
    "Aquifer Characterization": "Karakterisasi Akuifer",
    "Groundwater Resources": "Sumber Daya Air Tanah",
    "Topic": "Topik",
    "Location evidence": "Bukti lokasi",
    "Publication coordinates are within 10 km of dataset observations": (
        "Koordinat publikasi berada dalam 10 km dari titik dataset"
    ),
    "Publication coordinates support regional proximity": (
        "Koordinat publikasi mendukung kedekatan regional"
    ),
    "Study location is not verified within or near the dataset area": (
        "Lokasi penelitian tidak terverifikasi di dalam atau dekat wilayah dataset"
    ),
    "No specific study location is asserted in the title or abstract": (
        "Judul atau abstrak tidak menyebutkan lokasi penelitian tertentu"
    ),
    "Aquifer Characteristics": "Karakteristik Akuifer",
    "Transmissivity (T), when provided": "Transmisivitas (T), jika tersedia",
    "Groundwater Level / MAT": "Muka Air Tanah / MAT",
    "Aquifer Thickness": "Ketebalan Akuifer",
    "Other recognized numeric aquifer fields": (
        "Parameter akuifer numerik lain yang dikenali"
    ),
    "Additional numeric aquifer properties are available when present in the dataset and recognized by the application.": (
        "Parameter akuifer numerik tambahan dapat digunakan jika tersedia dalam dataset dan dikenali aplikasi."
    ),
    "Built for practical analysis": "Dirancang untuk analisis terapan",
    "Why AquaSense?": "Mengapa AquaSense?",
    "Ready to Explore Your Groundwater Data?": (
        "Siap Menjelajahi Data Air Tanah Anda?"
    ),
    "Start transforming groundwater measurements into meaningful hydrogeological insights with AquaSense.": (
        "Mulai ubah pengukuran air tanah menjadi wawasan hidrogeologi yang bermakna dengan AquaSense."
    ),
    "Get Started": "Mulai",
    "Data Management": "Manajemen Data",
    "Import, validate, and manage groundwater data.": (
        "Impor, validasi, dan kelola data air tanah."
    ),
    "Prepare datasets by handling gaps and invalid values.": (
        "Siapkan dataset dengan menangani nilai kosong dan tidak valid."
    ),
    "Explore parameters with statistics and charts.": (
        "Jelajahi parameter melalui statistik dan grafik."
    ),
    "Map parameters and interpolate spatial surfaces.": (
        "Petakan parameter dan interpolasikan permukaan spasial."
    ),
    "Interpret groundwater characteristics and conditions.": (
        "Tafsirkan karakteristik dan kondisi air tanah."
    ),
    "Browse scientific references and supporting guidance.": (
        "Telusuri referensi ilmiah dan panduan pendukung."
    ),
    "Data Export": "Ekspor Data",
    "Download maps, charts, and results for reporting.": (
        "Unduh peta, grafik, dan hasil untuk pelaporan."
    ),
    "Upload Data": "Unggah Data",
    "Import groundwater measurement data into AquaSense.": (
        "Impor data pengukuran air tanah ke AquaSense."
    ),
    "Data Preparation": "Persiapan Data",
    "Clean, validate, and organize the dataset.": (
        "Bersihkan, validasi, dan susun dataset."
    ),
    "Data Analysis": "Analisis Data",
    "Perform statistical and hydrogeological analysis.": (
        "Lakukan analisis statistik dan hidrogeologi."
    ),
    "Generate spatial maps and interpolated distributions.": (
        "Buat peta spasial dan distribusi hasil interpolasi."
    ),
    "Combine geological and hydrogeological information.": (
        "Gabungkan informasi geologi dan hidrogeologi."
    ),
    "Export Results": "Ekspor Hasil",
    "Download maps, graphs, and analytical outputs.": (
        "Unduh peta, grafik, dan keluaran analisis."
    ),
    "Integrated Workflow": "Alur Kerja Terpadu",
    "Combines data management, statistical analysis, and spatial visualization in one platform.": (
        "Menggabungkan pengelolaan data, analisis statistik, dan visualisasi spasial dalam satu platform."
    ),
    "Spatial Understanding": "Pemahaman Spasial",
    "Explore parameter distributions through spatial mapping.": (
        "Pahami distribusi parameter melalui pemetaan spasial."
    ),
    "Data-Driven Interpretation": "Interpretasi Berbasis Data",
    "Ground hydrogeological interpretation in actual measurement data.": (
        "Dasarkan interpretasi hidrogeologi pada data pengukuran aktual."
    ),
    "Research Support": "Dukungan Riset",
    "Download visualizations and analytical outputs for academic work.": (
        "Unduh visualisasi dan keluaran analisis untuk keperluan akademik."
    ),
    "Peta Kualitas Air": "Groundwater Quality Map",
    "Peta Kontur Elevasi MAT": "Groundwater Head Contour Map",
    "Peta Interpolasi IDW": "IDW Interpolation Map",
    "Peta Karakteristik Akuifer": "Aquifer Characteristics Map",
    "Peta Persebaran Litologi (Nearest Neighbor)": (
        "Lithology Distribution (Nearest Neighbor)"
    ),
    "Peta Persebaran Jenis Akuifer (Nearest Neighbor)": (
        "Aquifer Type Distribution (Nearest Neighbor)"
    ),
    "Recharge area": "Area imbuhan",
    "Water table": "Muka air tanah",
    "Confined aquifer": "Akuifer tertekan",
    "Permeable sediments": "Sedimen permeabel",
    "Low-permeability layer": "Lapisan berpermeabilitas rendah",
    "Hydrogeology cross-section showing groundwater flow through layered aquifers": (
        "Penampang hidrogeologi yang menunjukkan aliran air tanah melalui lapisan akuifer"
    ),
    "🏠 Dashboard": "🏠 Beranda",
    "📁 Data Management": "📁 Manajemen Data",
    "🧹 Data Cleaning": "🧹 Pembersihan Data",
    "📊 Statistical Analysis": "📊 Analisis Statistik",
    "🗺️ Spatial Visualization": "🗺️ Visualisasi Spasial",
    "💧 Hydrogeological Interpretation": "💧 Interpretasi Hidrogeologi",
    "📚 Reference Database": "📚 Basis Data Referensi",
})

_ENGLISH_SOURCE_KEYS = {
    "Data & Navigation", "Data Cleaning", "Statistical Analysis",
    "Spatial Visualization", "Hydrogeological Interpretation",
    "Reference Database",
    "Geological Reference", "Hydrogeological Reference", "General Geology",
    "Mineralogy and Petrology", "Stratigraphy and Sedimentology",
    "Structural Geology", "Geomorphology", "Volcanology and Geothermal Geology",
    "Engineering Geology and Geotechnics", "Economic Geology",
    "Hydrogeology Fundamentals", "Aquifer Systems", "Aquifer Properties",
    "Groundwater Hydraulics", "Groundwater Exploration and Testing",
    "Groundwater Quality and Hydrogeochemistry", "Recharge and Discharge",
    "Groundwater Contamination", "Hydrogeological Mapping and Models",
    "Groundwater Management", "All categories", "All subcategories",
    "Groundwater Analytics", "Groundwater analytics platform",
    "Understand Your Groundwater, Through Data.",
    "Groundwater quality analysis, statistical analysis, and spatial visualization in one research-focused platform.",
    "Explore AquaSense", "Discover Features", "About AquaSense",
    "From field data to clearer understanding", "A platform for groundwater research",
    "Measurements", "Analysis", "Insights", "One connected workspace",
    "Core Features",
    "Tools to move from measured groundwater data to interpretable maps and research outputs.",
    "A clear, repeatable process", "How It Works",
    "A guided workflow keeps data preparation, analysis, and reporting in one place.",
    "Explore supported measurements", "Supported Parameters",
    "Available fields depend on the active dataset and its valid measurements.",
    "Groundwater Quality", "Aquifer Characteristics",
    "Transmissivity (T), when provided", "Groundwater Level / MAT",
    "Aquifer Thickness", "Other recognized numeric aquifer fields",
    "Additional numeric aquifer properties are available when present in the dataset and recognized by the application.",
    "Built for practical analysis", "Why AquaSense?",
    "Ready to Explore Your Groundwater Data?",
    "Start transforming groundwater measurements into meaningful hydrogeological insights with AquaSense.",
    "Get Started", "Data Management",
    "Import, validate, and manage groundwater data.",
    "Prepare datasets by handling gaps and invalid values.",
    "Explore parameters with statistics and charts.",
    "Map parameters and interpolate spatial surfaces.",
    "Interpret groundwater characteristics and conditions.",
    "Connect geology and groundwater for regional context.",
    "Browse scientific references and supporting guidance.", "Data Export",
    "Download maps, charts, and results for reporting.", "Upload Data",
    "Import groundwater measurement data into AquaSense.", "Data Preparation",
    "Clean, validate, and organize the dataset.", "Data Analysis",
    "Perform statistical and hydrogeological analysis.",
    "Generate spatial maps and interpolated distributions.",
    "Export Results",
    "Download maps, graphs, and analytical outputs.", "Integrated Workflow",
    "Combines data management, statistical analysis, and spatial visualization in one platform.",
    "Spatial Understanding",
    "Explore parameter distributions through spatial mapping.",
    "Data-Driven Interpretation",
    "Ground hydrogeological interpretation in actual measurement data.",
    "Research Support",
    "Download visualizations and analytical outputs for academic work.",
    "Language / Bahasa", "Recharge area", "Water table", "Confined aquifer",
    "Permeable sediments", "Low-permeability layer",
    "Hydrogeology cross-section showing groundwater flow through layered aquifers",
    "Geology", "Stratigraphy & Lithology", "Hydrogeology",
    "Aquifer Characterization", "Groundwater Resources", "Topic",
    "🏠 Dashboard", "📁 Data Management", "🧹 Data Cleaning",
    "📊 Statistical Analysis", "🗺️ Spatial Visualization",
    "💧 Hydrogeological Interpretation",
    "📚 Reference Database",
}

_ENGLISH_DISPLAY_TRANSLATIONS = {
    key: _ENGLISH_TO_INDONESIAN[key]
    for key in _ENGLISH_SOURCE_KEYS
    if key in _ENGLISH_TO_INDONESIAN
}
for _english, _indonesian in _ENGLISH_DISPLAY_TRANSLATIONS.items():
    if _indonesian != _english:
        _INDONESIAN_TO_ENGLISH.setdefault(_indonesian, _english)

_INDONESIAN_TO_ENGLISH.update({
    "#### Filter Analisis": "#### Analysis Filters",
    "#### Pratinjau Dataset": "#### Dataset Preview",
    "**Nama dan tipe kolom**": "**Column names and data types**",
    "#### Dataset mentah": "#### Raw Dataset",
    "#### Dataset bersih": "#### Cleaned Dataset",
    "#### Statistik deskriptif": "#### Descriptive Statistics",
    "#### Pengaturan Peta": "#### Map Settings",
    "#### Unduhan peta": "#### Map Downloads",
    "#### Grafik Hubungan Hidrogeologi": "#### Hydrogeological Relationship Charts",
    "#### Ekspor data dan laporan": "#### Export Data and Reports",
    "#### Produk bantuan": "#### Helpful Tools",
    "#### Jelajahi topik": "#### Browse Topics",
    "#### Definisi / ringkasan": "#### Definition / Summary",
    "#### Signifikansi dan hubungan hidrogeologi": (
        "#### Significance and Hydrogeological Relationships"
    ),
    "#### Klasifikasi / konsep terkait": "#### Classification / Related Concepts",
    "#### Referensi dan sumber": "#### References and Sources",
    "#### Statistik deskriptif": "#### Descriptive Statistics",
    "Missing value": "Missing values",
    "Colormap": "Colormap",
    "TDS (mg/L)": "TDS (mg/L)",
    "EC (µS/cm)": "EC (µS/cm)",
    "Longitude (WGS 84)": "Longitude (WGS 84)",
    "Latitude (WGS 84)": "Latitude (WGS 84)",
    "#### Penjelasan": "#### Explanation",
    "#### Persamaan": "#### Equation",
    "#### Aplikasi": "#### Applications",
    "#### Topik terkait": "#### Related Topics",
    "Data tidak cukup untuk interpretasi. Silakan sesuaikan filter atau unggah dataset.": (
        "Insufficient data for interpretation. Adjust the filters or upload a dataset."
    ),
    "AquaSense - Laporan Statistik": "AquaSense - Statistical Report",
    "Jumlah sumur": "Number of wells",
    "Standar Deviasi": "Standard Deviation",
    "Mean": "Mean",
    "Median": "Median",
    "Minimum": "Minimum",
    "Maksimum": "Maximum",
    "Air tawar": "Freshwater",
    "Mineralisasi sedang/payau": "Moderate mineralization/brackish",
    "Mineralisasi tinggi": "High mineralization",
    "Mineralisasi relatif rendah": "Relatively low mineralization",
    "Mineralisasi sedang": "Moderate mineralization",
    "Tidak tersedia": "Not available",
    "Karakteristik litologi tidak tersedia dalam basis data sekunder.": (
        "Lithology characteristics are not available in the secondary database."
    ),
    "Porositas dan permeabilitas umumnya relatif tinggi; berpotensi menjadi akuifer bebas.": (
        "Porosity and permeability are generally relatively high; the unit may host an unconfined aquifer."
    ),
    "Memiliki porositas primer; dapat menjadi akuifer bebas, semi-tertekan, atau tertekan.": (
        "Primary porosity may support unconfined, semi-confined, or confined aquifers."
    ),
    "Memiliki porositas sekunder akibat pelarutan dan rekahan; TDS/EC dapat tinggi.": (
        "Secondary porosity from dissolution and fractures may be present; TDS/EC can be high."
    ),
    "Karakteristik bervariasi menurut material, pelapukan, rekahan, dan kompaksi.": (
        "Properties vary with material, weathering, fractures, and compaction."
    ),
    "Data tidak cukup": "Insufficient data",
    "Dataset kosong.": "The dataset is empty.",
    "Kolom wajib tidak ditemukan: {columns}": "Required columns not found: {columns}",
    "Diperlukan minimal 3 titik dengan nilai valid.": (
        "At least 3 points with valid values are required."
    ),
    "Diperlukan minimal 3 koordinat unik untuk interpolasi.": (
        "At least 3 unique coordinates are required for interpolation."
    ),
    "Sebaran titik kolinear atau tidak cukup untuk membentuk area.": (
        "The points are collinear or insufficient to define an area."
    ),
    "Grid interpolasi terlalu jarang berada di dalam convex hull.": (
        "Too few interpolation grid cells fall inside the convex hull."
    ),
    "Interpolasi tidak dapat dibentuk dari data ini.": (
        "An interpolation surface cannot be created from these data."
    ),
    "Interpolasi elevasi MAT tidak dapat dibentuk.": (
        "A groundwater head elevation surface cannot be created."
    ),
    "{count} baris dengan koordinat/kategori kosong atau tidak valid diabaikan.": (
        "{count} rows with missing or invalid coordinates/categories were excluded."
    ),
    "Tidak ada titik dengan koordinat dan kategori valid.": (
        "No points have both valid coordinates and a valid category."
    ),
    (
        "{count} koordinat memiliki kategori berbeda; seluruh titik konflik dikeluarkan "
        "dari interpolasi dan ditandai X."
    ): (
        "{count} coordinates have conflicting categories; all conflicting points were "
        "excluded from interpolation and marked with an X."
    ),
    "Sebaran titik kategori tidak membentuk area; hanya titik pengamatan ditampilkan.": (
        "Categorical points do not define an area; only observation points are shown."
    ),
    "Diperlukan minimal 3 koordinat unik berkategori untuk memetakan area.": (
        "At least 3 unique categorized coordinates are required to map an area."
    ),
    "Resolusi grid terlalu rendah untuk mengisi area convex hull.": (
        "Grid resolution is too low to fill the convex hull."
    ),
    (
        "Nearest Neighbor kategorikal; area di luar convex hull adalah No Data. "
        "Batas hasil estimasi, bukan batas geologi/akuifer terverifikasi."
    ): (
        "Categorical Nearest Neighbor; areas outside the convex hull are No Data. "
        "This estimated boundary is not a verified geological or aquifer boundary."
    ),
        "Sumber: {source} | Datum/grid: {crs}": (
            "Source: {source} | Datum/grid: {crs}"
        ),
        "Dataset aktif AquaSense": "Active AquaSense dataset",
        "Kategori dataset aktif; Nearest Neighbor pada {crs}": (
            "Active dataset categories; Nearest Neighbor in {crs}"
        ),
        (
            "IDW pangkat 2; rentang nilai pengamatan {minimum}–{maximum} {unit}. "
            "Area di luar convex hull ditampilkan sebagai No Data."
        ): (
            "IDW power 2; observed value range {minimum}–{maximum} {unit}. "
            "Areas outside the convex hull are shown as No Data."
        ),
        (
            "IDW pangkat 2; rentang elevasi MAT {minimum}–{maximum} m. "
            "Area di luar convex hull ditampilkan sebagai No Data."
        ): (
            "IDW power 2; groundwater head elevation range {minimum}–{maximum} m. "
            "Areas outside the convex hull are shown as No Data."
        ),
        "Area di luar convex hull ditampilkan sebagai No Data.": (
            "Areas outside the convex hull are shown as No Data."
        ),
})
_ENGLISH_DISPLAY_TRANSLATIONS.update({
    "Upload Dataset": "Unggah Dataset",
    "Data Cleaning & Validation": "Pembersihan Data & Validasi",
    "Missing value": "Nilai kosong",
    "Colormap": "Palet warna",
    "Number of wells": "Jumlah sumur",
    "Missing values": "Nilai kosong",
    "Standard Deviation": "Simpangan Baku",
    "Mean": "Rata-rata",
    "Median": "Median",
    "Minimum": "Minimum",
    "Maximum": "Maksimum",
})
_ENGLISH_SOURCE_KEYS.update(_ENGLISH_DISPLAY_TRANSLATIONS)


def translate(value: Any, language: str = "en") -> Any:
    """Translate a known interface string; preserve unknown and non-string values."""
    if not isinstance(value, str):
        return value
    language = resolve_language(language)
    if language == "id":
        return _ENGLISH_DISPLAY_TRANSLATIONS.get(value, value)
    if value in _ENGLISH_SOURCE_KEYS:
        return value
    translations = _INDONESIAN_TO_ENGLISH
    exact = translations.get(value)
    if exact is not None:
        return exact
    for template, translated in translations.items():
        if "{" not in template:
            continue
        pattern = re.escape(template)
        pattern = re.sub(r"\\\{[^{}]+\\\}", "(.*?)", pattern)
        match = re.fullmatch(pattern, value, flags=re.DOTALL)
        if match:
            for placeholder, captured in zip(
                re.findall(r"\{[^{}]+\}", translated), match.groups()
            ):
                translated = translated.replace(placeholder, captured, 1)
            return translated
    return value


def translate_markup(value: str, language: str = "en") -> str:
    """Translate known copy inside trusted presentation markup."""
    language = resolve_language(language)
    if language != "id":
        return value
    for source in sorted(_ENGLISH_DISPLAY_TRANSLATIONS, key=len, reverse=True):
        if source:
            value = value.replace(
                source, _ENGLISH_DISPLAY_TRANSLATIONS[source]
            )
    return value


def resolve_language(value: Any) -> str:
    """Normalize supported language values, defaulting to English."""
    return value if value in ("en", "id") else "en"


def translate_dataframe(dataframe, language: str):
    """Return a display-only copy with localized column labels."""
    result = dataframe.copy()
    result.columns = [translate(str(column), language) for column in result.columns]
    return result
