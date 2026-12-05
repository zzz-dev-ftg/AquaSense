"""Curated, source-traceable geology and hydrogeology reference topics."""

import re

REFERENCE_SOURCES = {
    "earle_2019": {
        "citation": (
            "Earle, S. (2019). Physical Geology – 2nd Edition. BCcampus Open "
            "Education. Licensed under CC BY 4.0."
        ),
        "url": "https://opentextbc.ca/physicalgeology2ed/",
        "coverage": "Buku ajar geologi umum, mineral, batuan, struktur, dan bentang alam.",
    },
    "freeze_cherry_1979": {
        "citation": (
            "Freeze, R. A., & Cherry, J. A. (1979). Groundwater. Prentice-Hall. "
            "Edisi daring klasik oleh The Groundwater Project."
        ),
        "url": "https://fc79.gw-project.org/",
        "coverage": "Hidrologi air tanah, aliran, akuifer, pengujian, dan kontaminan.",
    },
    "usgs_ground_water_atlas": {
        "citation": (
            "U.S. Geological Survey. Ground Water Atlas of the United States "
            "(Hydrologic Atlas 730). Bab regional terbit 1990–1999; edisi buku 2000."
        ),
        "url": "https://pubs.usgs.gov/ha/ha730/gwa.html",
        "coverage": (
            "Atlas hidrogeologi regional Amerika Serikat; contoh pemetaan regional, "
            "bukan data yang mewakili lokasi pengguna di luar cakupannya."
        ),
    },
    "ics_chart": {
        "citation": (
            "International Commission on Stratigraphy. International "
            "Chronostratigraphic Chart (bagan daring; versi diperbarui berkala)."
        ),
        "url": "https://stratigraphy.org/chart/",
        "coverage": "Nomenklatur dan skala waktu kronostratigrafi resmi.",
    },
    "usgs_mineral_resources": {
        "citation": "U.S. Geological Survey. Mineral Resources Program.",
        "url": "https://www.usgs.gov/programs/mineral-resources-program",
        "coverage": "Data dan penelitian sumber daya mineral serta pemetaan terkait.",
    },
    "usgs_landslide_hazards": {
        "citation": "U.S. Geological Survey. Landslide Hazards Program.",
        "url": "https://www.usgs.gov/programs/landslide-hazards",
        "coverage": "Informasi penyebab gerakan massa dan pengurangan bahaya longsor.",
    },
    "doe_geothermal": {
        "citation": "U.S. Department of Energy. Geothermal Basics.",
        "url": "https://www.energy.gov/hgeo/geothermal/geothermal-basics",
        "coverage": "Gambaran sumber panas bumi, fluida, permeabilitas, dan penggunaan energi panas bumi.",
    },
    "phreeqc_2013": {
        "citation": (
            "Parkhurst, D. L., & Appelo, C. A. J. (2013). Description of input "
            "and examples for PHREEQC version 3. U.S. Geological Survey "
            "Techniques and Methods, 6-A43."
        ),
        "url": "https://doi.org/10.3133/tm6A43",
        "coverage": "Dokumentasi model spesiasi, reaksi, dan transport geokimia PHREEQC.",
    },
    "usgs_modflow": {
        "citation": (
            "U.S. Geological Survey, Water Resources Mission Area. (2022, March 3). "
            "MODFLOW and Related Programs."
        ),
        "url": "https://www.usgs.gov/mission-areas/water-resources/science/modflow-and-related-programs",
        "coverage": "Dokumentasi program pemodelan aliran air tanah USGS.",
    },
    "who_2022": {
        "citation": (
            "World Health Organization. (2022). Guidelines for drinking-water "
            "quality: fourth edition incorporating the first and second addenda."
        ),
        "url": "https://www.who.int/publications/i/item/9789240045064",
        "coverage": (
            "Pedoman kesehatan air minum; bukan sumber peta geologi atau "
            "interpretasi hidrogeologi suatu lokasi."
        ),
    },
}


GEOLOGICAL_SUBCATEGORIES = {
    "General Geology",
    "Mineralogy and Petrology",
    "Stratigraphy and Sedimentology",
    "Structural Geology",
    "Geomorphology",
    "Volcanology and Geothermal Geology",
    "Engineering Geology and Geotechnics",
    "Economic Geology",
}

HYDROGEOLOGICAL_SUBCATEGORIES = {
    "Hydrogeology Fundamentals",
    "Aquifer Systems",
    "Aquifer Properties",
    "Groundwater Hydraulics",
    "Groundwater Exploration and Testing",
    "Groundwater Quality and Hydrogeochemistry",
    "Recharge and Discharge",
    "Groundwater Contamination",
    "Hydrogeological Mapping and Models",
    "Groundwater Management",
}


def _topic(
    subcategory,
    title,
    keywords,
    summary,
    explanation,
    significance,
    applications,
    sources,
    classifications=(),
    equation="",
    variables="",
    related=(),
    limitations="",
):
    if subcategory in GEOLOGICAL_SUBCATEGORIES:
        domain = "Geological Reference"
    elif subcategory in HYDROGEOLOGICAL_SUBCATEGORIES:
        domain = "Hydrogeological Reference"
    else:
        raise ValueError(f"Unknown reference subcategory: {subcategory}")

    return {
        "domain": domain,
        "subcategory": subcategory,
        "title": title,
        "keywords": tuple(keywords),
        "summary": summary,
        "explanation": explanation,
        "significance": significance,
        "applications": tuple(applications),
        "sources": tuple(sources),
        "classifications": tuple(classifications),
        "equation": equation,
        "variables": variables,
        "related": tuple(related),
        "limitations": limitations,
    }


REFERENCE_ENTRIES = [
    _topic(
        "General Geology",
        "Bahan Bumi dan Siklus Batuan",
        ["geologi umum", "mineral", "batuan", "siklus batuan", "earth materials"],
        "Geologi mempelajari bahan penyusun Bumi, proses yang membentuknya, serta sejarahnya.",
        "Batuan adalah agregat mineral atau material geologi. Pembentukan, pengangkatan, pelapukan, erosi, pengendapan, pemadatan, dan metamorfisme menghubungkan kelompok batuan dalam siklus yang berlangsung pada skala waktu geologi.",
        "Jenis batuan dan tingkat pelapukan dapat memengaruhi porositas, rekahan, dan jalur aliran air tanah, tetapi sifat akuifer tetap perlu dibuktikan dengan data setempat.",
        ["Menyusun konteks geologi regional.", "Menghubungkan satuan batuan dengan hipotesis hidrogeologi yang dapat diuji."],
        ["earle_2019"],
        classifications=[
            ("Batuan beku", "Pembekuan magma atau lava."),
            ("Batuan sedimen", "Pengendapan, pemadatan, atau sementasi sedimen."),
            ("Batuan metamorf", "Perubahan batuan sebelumnya akibat kondisi fisik-kimia."),
        ],
        related=["Identifikasi mineral dan petrologi", "Stratigrafi dan korelasi satuan"],
        limitations="Siklus batuan adalah model konseptual; tidak menyatakan urutan yang sama untuk setiap lokasi.",
    ),
    _topic(
        "General Geology",
        "Proses Geologi dan Pelapukan",
        ["pelapukan", "erosi", "transport", "sedimentasi", "diagenesis", "proses geologi"],
        "Proses geologi mengubah batuan dan bentang alam melalui proses internal maupun permukaan.",
        "Pelapukan fisik memecah batuan, sedangkan pelapukan kimia mengubah mineral. Erosi dan transport memindahkan material; pengendapan dan diagenesis membentuk endapan serta batuan sedimen. Proses tektonik dan magmatik membangun atau mengubah kerak.",
        "Regolit dan endapan pelapukan dapat menyimpan air, sementara sementasi atau lempung dapat mengurangi aliran. Pengaruhnya bergantung pada tekstur, struktur, ketebalan, dan kejenuhan.",
        ["Interpretasi akuifer dangkal dan zona pelapukan.", "Menyusun hipotesis hubungan litologi dengan kualitas air."],
        ["earle_2019", "freeze_cherry_1979"],
        classifications=[
            ("Pelapukan fisik", "Fragmentasi tanpa perubahan komposisi mineral utama."),
            ("Pelapukan kimia", "Perubahan mineral melalui reaksi dengan air, gas, atau larutan."),
        ],
        related=["Geomorfologi dan bentang alam", "Porositas dan konduktivitas hidraulik"],
    ),
    _topic(
        "General Geology",
        "Waktu Geologi dan Korelasi",
        ["waktu geologi", "umur geologi", "kronostratigrafi", "relative dating", "ICS"],
        "Skala waktu geologi mengatur sejarah Bumi ke dalam satuan waktu dan batuan yang berurutan.",
        "Prinsip superposisi, hubungan potong-memotong, dan inklusi membantu menyusun umur relatif. Umur numerik memerlukan metode geokronologi yang sesuai. Bagan kronostratigrafi ICS menjadi rujukan nomenklatur dan batas satuan yang diperbarui.",
        "Umur satuan membantu membandingkan peta dan literatur regional, tetapi umur tidak dapat diturunkan hanya dari nama litologi atau koordinat.",
        ["Membaca legenda peta geologi.", "Mencatat umur hanya ketika tersedia dalam sumber pemetaan atau publikasi."],
        ["earle_2019", "ics_chart"],
        classifications=[
            ("Eon, era, periode, kala, umur", "Satuan waktu geologi."),
            ("Eonotema, eratema, sistem, seri, tahap", "Satuan kronostratigrafi yang berpadanan dengan satuan waktu."),
        ],
        related=["Stratigrafi dan satuan batuan", "Pemetaan geologi dan legenda"],
        limitations="Umur lokal perlu merujuk pada pemetaan atau penanggalan yang benar-benar mencakup area tersebut.",
    ),
    _topic(
        "General Geology",
        "Pemetaan Geologi dan Peta Regional",
        ["pemetaan geologi", "peta geologi", "GIS", "formasi", "batas satuan", "legenda"],
        "Peta geologi menyajikan sebaran satuan batuan dan fitur geologi pada skala tertentu.",
        "Peta umumnya memuat poligon atau batas satuan, simbol struktur, penampang, legenda, skala, sistem koordinat, sumber, dan tahun. Peta geologi regional membantu menafsirkan pola tetapi rincian batas dapat lebih kasar daripada skala studi.",
        "Overlay poligon geologi dengan batas studi dapat mengidentifikasi satuan yang beririsan dan menghitung luas jika geometri, CRS, skala, serta atribut memadai.",
        ["Memeriksa satuan yang memotong area studi.", "Mencatat sumber, skala, tahun, dan keterbatasan peta."],
        ["earle_2019", "usgs_ground_water_atlas"],
        classifications=[
            ("Peta litologi / satuan batuan", "Menampilkan unit yang dibedakan oleh komposisi atau karakter batuannya."),
            ("Peta struktur", "Menampilkan fitur seperti sesar, lipatan, atau orientasi bidang."),
        ],
        related=["Stratigrafi dan korelasi satuan", "Pemetaan hidrogeologi berbasis GIS"],
        limitations="Peta regional tidak membuktikan kondisi bawah permukaan pada setiap titik dan skala sumber harus dipertimbangkan.",
    ),
    _topic(
        "Mineralogy and Petrology",
        "Identifikasi Mineral",
        ["mineralogi", "identifikasi mineral", "kekerasan", "belahan", "kilap", "mineral"],
        "Mineral didefinisikan melalui komposisi dan struktur kristal, dan dapat dikenali memakai sifat diagnostik.",
        "Warna, kilap, gores, kekerasan, belahan, pecahan, berat jenis, dan bentuk kristal digunakan bersama. Satu sifat seperti warna jarang cukup untuk identifikasi karena variasi dan pelapukan dapat mengubah penampakan.",
        "Komposisi mineral batuan dapat mengontrol pelarutan dan reaksi air-batuan, tetapi konsentrasi air juga dipengaruhi waktu kontak, aliran, dan sumber lain.",
        ["Mendeskripsikan mineral penyusun sampel.", "Membentuk hipotesis mineralogi untuk diuji dengan analisis laboratorium."],
        ["earle_2019", "phreeqc_2013"],
        classifications=[
            ("Silikat", "Kelompok mineral dengan struktur silikat; mencakup banyak mineral pembentuk batuan."),
            ("Nonsilikat", "Kelompok lain seperti karbonat, oksida, sulfida, halida, dan sulfat."),
        ],
        related=["Batuan beku", "Batuan sedimen dan diagenesis", "Interaksi air-batuan dan pemodelan geokimia"],
        limitations="Komposisi air tidak mengidentifikasi mineral secara unik; analisis mineralogi batuan memerlukan sampel atau sumber geologi.",
    ),
    _topic(
        "Mineralogy and Petrology",
        "Petrologi Batuan Beku",
        ["petrologi", "batuan beku", "magma", "lava", "intrusif", "ekstrusif"],
        "Petrologi batuan beku mengkaji komposisi, tekstur, dan proses pembentukan batuan dari magma.",
        "Pendinginan intrusif yang relatif lambat dapat menghasilkan kristal lebih besar, sedangkan lava yang mendingin cepat sering bertekstur halus atau gelas. Komposisi dan tekstur mencerminkan proses magmatik, tetapi alterasi berikutnya dapat mengubah batuan.",
        "Batuan beku yang kompak dapat memiliki porositas primer rendah; rekahan, vesikel, pelapukan, dan endapan antarbutir dapat mengubah perilaku aliran.",
        ["Membandingkan batuan vulkanik dan intrusif pada peta atau deskripsi sampel.", "Menyusun hipotesis mengenai jalur rekahan."],
        ["earle_2019", "freeze_cherry_1979"],
        classifications=[
            ("Intrusif", "Magma membeku di bawah permukaan."),
            ("Ekstrusif", "Lava atau material vulkanik membeku di atau dekat permukaan."),
        ],
        related=["Vulkanologi dan endapan vulkanik", "Akuifer pada batuan rekahan"],
    ),
    _topic(
        "Mineralogy and Petrology",
        "Petrologi Batuan Sedimen",
        ["batuan sedimen", "sedimen", "tekstur", "ukuran butir", "sementasi", "porositas"],
        "Batuan sedimen terbentuk dari sedimen klastik, presipitasi kimia, atau material biogenik.",
        "Ukuran dan sortasi butir, matriks, sementasi, komposisi, serta struktur sedimen merekam transportasi dan pengendapan. Diagenesis dapat mengubah pori melalui kompaksi, sementasi, dan pelarutan.",
        "Ruang pori antarbutir dapat menyimpan dan menghantarkan air, namun hubungan pori dan permeabilitas dipengaruhi ukuran leher pori, matriks, dan sementasi.",
        ["Mendeskripsikan batupasir, konglomerat, batu lempung, dan batuan karbonat.", "Menguji hubungan litologi dengan nilai K atau T."],
        ["earle_2019", "freeze_cherry_1979"],
        classifications=[
            ("Klastik", "Fragmen hasil pelapukan dan transport."),
            ("Kimiawi / biokimiawi", "Mineral mengendap dari larutan atau terbentuk dengan kontribusi organisme."),
        ],
        related=["Sedimentologi dan fasies", "Porositas dan konduktivitas hidraulik"],
    ),
    _topic(
        "Mineralogy and Petrology",
        "Petrologi Batuan Metamorf",
        ["batuan metamorf", "metamorfisme", "foliasi", "tekanan", "temperatur", "alterasi"],
        "Metamorfisme mengubah mineralogi atau tekstur batuan dalam keadaan padat akibat perubahan kondisi.",
        "Temperatur, tekanan, fluida, komposisi awal, dan waktu berperan dalam reaksi metamorf. Foliasi dapat berkembang ketika mineral pipih atau memanjang tersusun sejajar; tidak semua batuan metamorf berfoliasi.",
        "Foliasi dan rekahan dapat menghasilkan anisotropi, sehingga konduktivitas hidraulik mungkin berbeda menurut arah. Hal ini perlu diuji melalui data struktur atau uji hidraulik.",
        ["Mendeskripsikan hubungan struktur metamorf dengan jalur aliran potensial.", "Menafsirkan anomali K secara hati-hati."],
        ["earle_2019", "freeze_cherry_1979"],
        classifications=[
            ("Berfoliasi", "Memiliki orientasi mineral atau pita yang teratur."),
            ("Nonfoliasi", "Tidak memperlihatkan foliasi yang jelas."),
        ],
        related=["Struktur geologi dan deformasi", "Akuifer rekahan dan anisotropi"],
    ),
    _topic(
        "Stratigraphy and Sedimentology",
        "Stratigrafi dan Korelasi Satuan",
        ["stratigrafi", "litostratigrafi", "korelasi", "formasi", "kontak", "kolom stratigrafi"],
        "Stratigrafi mengkaji urutan, hubungan, sebaran, dan korelasi lapisan batuan.",
        "Litostratigrafi membagi batuan menurut karakter litologi; kronostratigrafi dan biostratigrafi memakai dasar waktu atau fosil. Nama formasi harus mengikuti sumber pemetaan yang relevan dan tidak dapat disimpulkan dari koordinat saja.",
        "Urutan satuan membantu memahami geometri lapisan pembawa air, lapisan pembatas, dan perubahan lateral, jika data bawah permukaan tersedia.",
        ["Membaca kolom stratigrafi dan legenda peta.", "Mengaitkan unit terpetakan dengan sumur atau singkapan yang benar-benar terlokasi."],
        ["earle_2019", "ics_chart", "usgs_ground_water_atlas"],
        classifications=[
            ("Litostratigrafi", "Pengelompokan berdasarkan karakter litologi."),
            ("Kronostratigrafi", "Pengelompokan batuan berdasarkan interval waktu."),
            ("Biostratigrafi", "Korelasi berdasarkan kandungan fosil."),
        ],
        related=["Pemetaan geologi dan peta regional", "Akuifer berlapis dan sistem akuifer"],
        limitations="Batas formasi pada peta merupakan interpretasi berskala; tidak selalu setara dengan batas hidraulik.",
    ),
    _topic(
        "Stratigraphy and Sedimentology",
        "Sedimentologi, Fasies, dan Lingkungan Pengendapan",
        ["sedimentologi", "fasies", "lingkungan pengendapan", "struktur sedimen", "fluvial", "delta"],
        "Fasies merangkum ciri batuan yang merekam kondisi pembentukan dan lingkungan pengendapan.",
        "Ukuran butir, sortasi, komposisi, struktur sedimen, geometri lapisan, dan hubungan antarfasies dipakai bersama. Lingkungan fluvial, delta, danau, pantai, atau laut menghasilkan susunan yang beragam dan dapat berubah lateral.",
        "Variasi fasies dapat menyebabkan perubahan lateral porositas dan K serta konektivitas lapisan; pengelompokan fasies tidak langsung memberi nilai hidraulik.",
        ["Menyusun model konseptual akuifer sedimen.", "Menafsirkan heterogenitas antarsumur."],
        ["earle_2019", "freeze_cherry_1979"],
        classifications=[
            ("Klastik", "Ciri utama berasal dari fragmen mineral atau batuan."),
            ("Karbonat / kimiawi", "Ciri utama terbentuk melalui presipitasi atau proses biogenik."),
        ],
        related=["Petrologi batuan sedimen", "Heterogenitas akuifer"],
    ),
    _topic(
        "Structural Geology",
        "Lipatan, Sesar, dan Deformasi",
        ["struktur geologi", "lipatan", "sesar", "tegasan", "deformasi", "strike", "dip"],
        "Struktur geologi merekam deformasi batuan seperti lipatan, sesar, dan bidang perlapisan.",
        "Lipatan membengkokkan lapisan tanpa harus memutusnya; sesar merupakan perpindahan sepanjang bidang patahan. Kinematika dan orientasi struktur perlu berasal dari pengukuran lapangan atau peta, bukan diasumsikan dari data kualitas air.",
        "Sesar dapat menjadi jalur aliran atau penghalang bergantung pada rekahan, material sesar, konektivitas, dan kondisi tegasan; efeknya tidak universal.",
        ["Membaca simbol dan orientasi struktur pada peta.", "Menguji kemungkinan kontrol struktur terhadap MAT dan kualitas air dengan data tambahan."],
        ["earle_2019", "freeze_cherry_1979"],
        classifications=[
            ("Sesar normal", "Komponen gerak dominan menunjukkan pemanjangan relatif."),
            ("Sesar naik / sungkup", "Komponen gerak dominan menunjukkan pemendekan relatif."),
            ("Sesar mendatar", "Komponen gerak dominan sejajar jurus bidang sesar."),
        ],
        related=["Akuifer rekahan dan anisotropi", "Pemetaan geologi dan peta regional"],
        limitations="Keberadaan dan peran hidraulik struktur harus diverifikasi pada peta atau pengukuran lapangan.",
    ),
    _topic(
        "Structural Geology",
        "Kekar, Rekahan, dan Aliran pada Batuan",
        ["kekar", "rekahan", "fracture", "batuan rekahan", "anisotropi", "permeabilitas"],
        "Kekar dan rekahan menciptakan porositas sekunder dan jalur aliran pada batuan yang matriksnya kurang permeabel.",
        "Aliran bergantung pada bukaan rekahan, kerapatan, orientasi, konektivitas, isian mineral, dan skala jaringan. Sebagian rekahan tertutup atau terisi sehingga tidak menjadi jalur yang efektif.",
        "Pola K, MAT, dan kimia air dapat memberi petunjuk untuk diuji, tetapi tidak membuktikan rekahan atau sesar tanpa bukti geologi.",
        ["Menyusun model konseptual akuifer batuan dasar.", "Memilih kebutuhan pemetaan struktur dan uji sumur."],
        ["earle_2019", "freeze_cherry_1979"],
        classifications=[
            ("Porositas primer", "Ruang antarbutir atau vesikel yang terbentuk bersama batuan."),
            ("Porositas sekunder", "Ruang akibat rekahan, pelarutan, atau perubahan setelah pembentukan batuan."),
        ],
        related=["Konduktivitas hidraulik dan porositas", "Pengujian akuifer dan sumur"],
        limitations="Peta kategori nearest-neighbor atau sebaran titik tidak boleh ditafsirkan sebagai batas rekahan terverifikasi.",
    ),
    _topic(
        "Geomorphology",
        "Geomorfologi dan Bentang Alam",
        ["geomorfologi", "bentang alam", "relief", "denudasi", "erosi", "morfologi"],
        "Geomorfologi mengkaji bentuk permukaan Bumi, proses pembentuknya, dan evolusi bentang alam.",
        "Bentuk lahan mencerminkan kombinasi litologi, struktur, iklim, air, gravitasi, dan waktu. Relief serta pola drainase dapat membantu membangun hipotesis daerah imbuhan dan pelepasan.",
        "Interpretasi geomorfologi memberi konteks untuk lokasi sumber air dan aliran permukaan, tetapi bukan pengganti pengukuran MAT atau penentuan batas akuifer.",
        ["Menilai hubungan topografi dengan MAT.", "Membandingkan lokasi pengamatan dengan bentuk lahan dan pola sungai."],
        ["earle_2019", "usgs_ground_water_atlas"],
        classifications=[
            ("Fluvial", "Dibentuk terutama oleh aliran sungai."),
            ("Karst", "Dibentuk oleh pelarutan batuan yang mudah larut."),
            ("Vulkanik", "Dibentuk oleh proses dan material gunung api."),
            ("Struktural", "Dikontrol kuat oleh struktur geologi."),
        ],
        related=["Pengisian dan pelepasan air tanah", "Pemetaan geologi dan peta regional"],
        limitations="Korelasi topografi dan MAT hanya indikatif tanpa data elevasi dan waktu pengukuran yang sebanding.",
    ),
    _topic(
        "Volcanology and Geothermal Geology",
        "Vulkanologi dan Endapan Vulkanik",
        ["vulkanologi", "gunung api", "lava", "piroklastik", "tuf", "breksi vulkanik"],
        "Vulkanologi mengkaji gunung api, produk erupsi, struktur, dan proses magmatik.",
        "Aliran lava, endapan piroklastik, lahar, dan material terubah dapat tersusun heterogen. Ukuran butir, sortasi, tingkat pengelasan, pelapukan, dan rekahan menyebabkan sifat hidraulik sangat bervariasi.",
        "Endapan vulkanik dapat berperan sebagai akuifer, akuitar, atau penghalang; nama umum batuan saja tidak cukup untuk menyimpulkan produktivitas sumur.",
        ["Mengkaji litologi vulkanik bersama data sumur dan geologi regional.", "Membandingkan K dan kualitas air antarsatuan jika tersedia."],
        ["earle_2019", "freeze_cherry_1979"],
        classifications=[
            ("Lava", "Material cair yang mengalir di permukaan dan membeku."),
            ("Piroklastik", "Fragmen material erupsi yang terendapkan."),
            ("Endapan sekunder", "Material vulkanik yang dirombak atau dipindahkan kembali."),
        ],
        related=["Akuifer pada batuan rekahan", "Petrologi batuan beku"],
        limitations="Peran hidrogeologi endapan harus didukung deskripsi fasies, data sumur, atau uji hidraulik setempat.",
    ),
    _topic(
        "Volcanology and Geothermal Geology",
        "Geologi Panas Bumi dan Alterasi Hidrotermal",
        ["geotermal", "panas bumi", "hidrotermal", "alterasi", "fluida panas"],
        "Sistem panas bumi melibatkan sumber panas, fluida, jalur aliran, serta kondisi geologi yang mengontrol sirkulasi.",
        "Alterasi hidrotermal terjadi saat fluida bereaksi dengan batuan dan dapat mengubah mineralogi serta sifat pori. Manifestasi permukaan atau anomali geokimia perlu dibaca bersama struktur, temperatur, dan data geofisika.",
        "Reaksi air-batuan dapat memengaruhi pH dan kandungan terlarut; pola kimia saja tidak cukup untuk membuktikan sistem panas bumi.",
        ["Mengidentifikasi konteks geotermal hanya bila ada sumber geologi atau pengukuran pendukung.", "Mengkaji perubahan kimia air bersama temperatur dan data lapangan."],
        ["earle_2019", "phreeqc_2013", "doe_geothermal"],
        classifications=[
            ("Alterasi hidrotermal", "Perubahan mineral dan batuan akibat interaksi dengan fluida."),
            ("Manifestasi", "Gejala permukaan yang dapat mencakup mata air panas atau keluaran gas; perlu verifikasi."),
        ],
        related=["Interaksi air-batuan dan pemodelan geokimia", "Kualitas air dan kimia hidrogeologi"],
        limitations="Basis referensi ini tidak mengidentifikasi prospek panas bumi pada lokasi dataset.",
    ),
    _topic(
        "Engineering Geology and Geotechnics",
        "Sifat Tanah, Batuan, dan Rekayasa Geologi",
        ["geoteknik", "rekayasa geologi", "tanah", "batuan", "kekuatan", "kompresibilitas"],
        "Rekayasa geologi menggunakan karakter tanah dan batuan untuk memahami respons terhadap beban dan perubahan lingkungan.",
        "Deskripsi material dapat meliputi ukuran butir, plastisitas, kepadatan, tingkat pelapukan, diskontinuitas, kekuatan, dan kompresibilitas. Nilai desain memerlukan pengujian yang sesuai dan prosedur standar.",
        "Sifat rekayasa seperti kompresibilitas dan permeabilitas penting bagi sumur, galian, bendungan, dan risiko penurunan tanah, namun tidak boleh ditaksir dari label litologi saja.",
        ["Menyusun daftar data geoteknik yang dibutuhkan.", "Membedakan interpretasi konseptual dari hasil uji laboratorium."],
        ["earle_2019", "freeze_cherry_1979"],
        classifications=[
            ("Tanah", "Dikarakterisasi antara lain melalui ukuran butir, plastisitas, dan keadaan pemadatan."),
            ("Massa batuan", "Dikarakterisasi bersama diskontinuitas, pelapukan, dan kondisi material utuh."),
        ],
        related=["Kekar, rekahan, dan aliran pada batuan", "Porositas dan konduktivitas hidraulik"],
        limitations="Klasifikasi desain seperti USCS atau nilai kekuatan memerlukan data uji dan standar yang ditetapkan.",
    ),
    _topic(
        "Engineering Geology and Geotechnics",
        "Longsor dan Bahaya Geologi",
        ["longsor", "gerakan massa", "bahaya geologi", "lereng", "kestabilan"],
        "Gerakan massa adalah perpindahan material lereng oleh gravitasi, dengan pemicu dan mekanisme yang beragam.",
        "Geometri lereng, litologi, struktur, pelapukan, air pori, dan perubahan penggunaan lahan dapat memengaruhi kestabilan. Kejadian harus dipetakan atau diverifikasi menggunakan inventaris bahaya dan observasi.",
        "Tekanan air pori dapat mengubah kestabilan lereng; peta kualitas air atau interpolasi MAT sendiri tidak menentukan kerawanan longsor.",
        ["Menandai kebutuhan analisis lereng terpisah.", "Menggabungkan data hujan, topografi, geologi, dan pemantauan bila tersedia."],
        ["earle_2019", "usgs_landslide_hazards"],
        classifications=[
            ("Jatuhan", "Material lepas dari lereng curam."),
            ("Longsoran", "Pergerakan pada bidang atau zona gelincir."),
            ("Aliran", "Material bergerak dengan perilaku menyerupai fluida."),
        ],
        related=["Geomorfologi dan bentang alam", "Pengisian dan pelepasan air tanah"],
        limitations="Klasifikasi ini bukan asesmen bahaya spesifik lokasi dan tidak menggantikan pemetaan lapangan.",
    ),
    _topic(
        "Economic Geology",
        "Endapan Mineral dan Model Pembentukannya",
        ["geologi ekonomi", "endapan mineral", "bijih", "mineralisasi", "sumber daya mineral"],
        "Geologi ekonomi mengkaji konsentrasi mineral yang dapat memiliki kepentingan sumber daya.",
        "Endapan dapat terbentuk melalui proses magmatik, hidrotermal, sedimenter, metamorfik, atau pelapukan. Model endapan menggabungkan batuan induk, sumber fluida, struktur, alterasi, dan proses pengayaan; model tersebut adalah kerangka eksplorasi, bukan bukti keberadaan bijih.",
        "Fluida hidrotermal menghubungkan reaksi air-batuan dan mineralisasi, tetapi nilai pH, EC, atau TDS air tanah tidak cukup untuk menyimpulkan adanya endapan ekonomis.",
        ["Menelusuri data resmi pemetaan dan sumber daya mineral.", "Membedakan indikasi geokimia dari estimasi sumber daya."],
        ["usgs_mineral_resources", "earle_2019"],
        classifications=[
            ("Model magmatik / hidrotermal", "Berhubungan dengan magma dan sirkulasi fluida."),
            ("Model sedimenter / pelapukan", "Berhubungan dengan pengendapan atau pengayaan dekat permukaan."),
        ],
        related=["Geologi panas bumi dan alterasi hidrotermal", "Interaksi air-batuan dan pemodelan geokimia"],
        limitations="Tidak ada penilaian sumber daya mineral atau eksplorasi ekonomi yang dilakukan oleh AquaSense.",
    ),
    _topic(
        "Economic Geology",
        "Pemetaan dan Eksplorasi Sumber Daya Mineral",
        ["eksplorasi", "pemetaan mineral", "geokimia", "geofisika", "USGS", "Earth MRI"],
        "Eksplorasi mineral menggabungkan peta geologi, penginderaan jauh, geokimia, geofisika, dan verifikasi lapangan.",
        "Data harus ditafsirkan dalam konteks skala, metode pengambilan sampel, batas deteksi, dan latar belakang geokimia. Program resmi seperti USGS Mineral Resources Program menyediakan riset dan informasi sumber daya.",
        "Data air tanah dapat menjadi satu jalur pengamatan geokimia, tetapi memerlukan rancangan sampling dan interpretasi yang sesuai untuk tujuan eksplorasi.",
        ["Mencari sumber data geologi resmi dan metadata.", "Mencatat metode, skala, dan cakupan sebelum menggabungkan layer."],
        ["usgs_mineral_resources"],
        related=["Pemetaan geologi dan peta regional", "Pengambilan sampel dan kendali mutu air"],
        limitations="Informasi USGS pada tautan ini berfokus pada Amerika Serikat dan tidak menyediakan peta global yang seragam.",
    ),
    _topic(
        "Hydrogeology Fundamentals",
        "Siklus Hidrologi dan Air Tanah",
        ["hidrologi", "siklus hidrologi", "air tanah", "infiltrasi", "evapotranspirasi"],
        "Air tanah adalah air di bawah permukaan yang mengisi pori dan rekahan pada zona jenuh.",
        "Presipitasi dapat menjadi limpasan, evapotranspirasi, perubahan simpanan, atau imbuhan setelah infiltrasi dan perkolasi. Air tanah bergerak mengikuti gradien energi hidraulik dan dapat keluar melalui mata air, sungai, sumur, atau evapotranspirasi.",
        "Neraca air membantu memeriksa apakah perubahan simpanan dan aliran masuk-keluar masuk akal pada batas waktu dan ruang yang didefinisikan.",
        ["Menyusun model konseptual imbuhan dan pelepasan.", "Membedakan pengukuran sesaat dari dinamika musiman."],
        ["freeze_cherry_1979", "usgs_ground_water_atlas"],
        equation=r"\Delta S = P + Q_{\mathrm{in}} - ET - Q_{\mathrm{out}} - W",
        variables="ΔS: perubahan simpanan; P: presipitasi; Q: aliran masuk/keluar; ET: evapotranspirasi; W: ekstraksi. Semua komponen harus memakai batas ruang, periode, dan satuan konsisten.",
        related=["Pengisian dan pelepasan air tanah", "Interaksi air permukaan dan air tanah"],
    ),
    _topic(
        "Aquifer Systems",
        "Klasifikasi Akuifer dan Lapisan Pembatas",
        ["akuifer", "akuitar", "akuiklud", "akuifug", "bebas", "tertekan", "semi-tertekan"],
        "Akuifer adalah unit jenuh yang dapat menyimpan dan menghantarkan air dalam jumlah yang bermakna pada konteks penggunaannya.",
        "Akuifer bebas memiliki muka air yang berhubungan dengan tekanan atmosfer; akuifer tertekan dibatasi lapisan berpermeabilitas lebih rendah dan memiliki permukaan piezometrik. Sistem semi-tertekan mengalami kebocoran melalui lapisan pembatas yang tidak sepenuhnya kedap.",
        "Jenis akuifer membentuk kerangka interpretasi respons sumur dan MAT; penetapan memerlukan konstruksi sumur, litologi bawah permukaan, serta kondisi hidraulik.",
        ["Menafsirkan kolom sumur dan data MAT.", "Membedakan klasifikasi input dataset dari identifikasi geologi terverifikasi."],
        ["freeze_cherry_1979", "usgs_ground_water_atlas"],
        classifications=[
            ("Akuifer bebas", "Batas atas zona jenuh adalah muka air tanah."),
            ("Akuifer tertekan", "Dibatasi unit pembatas; air berada di bawah tekanan."),
            ("Akuifer semi-tertekan", "Terjadi kebocoran melalui lapisan pembatas."),
        ],
        related=["Sistem akuifer berlapis dan keterjadian air tanah", "Kapasitas simpanan akuifer"],
        limitations="Kategori dari kolom pengguna dipertahankan apa adanya dan bukan verifikasi tipe akuifer.",
    ),
    _topic(
        "Aquifer Systems",
        "Keterjadian Air Tanah dan Sistem Akuifer Berlapis",
        ["sistem akuifer", "akuifer berlapis", "akuitar", "keterjadian air tanah", "lapisan pembatas"],
        "Sistem akuifer adalah susunan tiga dimensi unit pembawa air dan lapisan pembatasnya.",
        "Stratigrafi, struktur, perubahan fasies, dan topografi membentuk geometri serta konektivitas. Lapisan yang tampak menerus di satu sumur belum tentu menerus lateral; data sumur, geofisika, dan peta geologi digunakan bersama.",
        "Sistem berlapis mengontrol jalur aliran, waktu tempuh, serta kemungkinan hubungan antarakuifer dan permukaan.",
        ["Menyusun penampang konseptual dari data sumur.", "Menguji korelasi lapisan dengan data geologi yang mempunyai sumber dan skala jelas."],
        ["freeze_cherry_1979", "usgs_ground_water_atlas"],
        related=["Stratigrafi dan korelasi satuan", "Klasifikasi akuifer dan lapisan pembatas"],
    ),
    _topic(
        "Aquifer Properties",
        "Porositas, Porositas Efektif, dan Simpanan",
        ["porositas", "porositas efektif", "specific yield", "specific retention", "volume pori"],
        "Porositas adalah fraksi volume ruang kosong terhadap volume total material.",
        "Porositas total mencakup seluruh ruang pori; porositas efektif hanya mencakup ruang yang saling terhubung untuk aliran. Hasil drainase gravitasi pada akuifer bebas sering dijelaskan dengan specific yield, sedangkan sebagian air tertahan oleh gaya kapiler.",
        "Porositas menyatakan potensi ruang simpan, tetapi tidak sendirian menentukan laju aliran atau produktivitas sumur.",
        ["Membedakan kapasitas simpan dari kemampuan menghantarkan air.", "Menafsirkan hasil uji batuan atau akuifer dengan konteks jenis material."],
        ["freeze_cherry_1979"],
        equation=r"n = \frac{V_v}{V_t}",
        variables="n: porositas total; Vᵥ: volume rongga; Vₜ: volume total sampel. Nilai lapangan memerlukan metode pengukuran yang sesuai.",
        classifications=[
            ("Porositas total", "Seluruh volume rongga."),
            ("Porositas efektif", "Rongga terhubung yang berkontribusi pada aliran."),
        ],
        related=["Konduktivitas hidraulik dan permeabilitas", "Transmisivitas dan simpanan akuifer"],
    ),
    _topic(
        "Aquifer Properties",
        "Konduktivitas Hidraulik dan Permeabilitas",
        ["konduktivitas hidraulik", "K", "permeabilitas", "intrinsic permeability", "viskositas"],
        "Konduktivitas hidraulik K mengukur kemampuan medium jenuh menghantarkan fluida pada kondisi tertentu.",
        "K dipengaruhi karakter pori dan sifat fluida seperti densitas serta viskositas. Permeabilitas intrinsik merupakan sifat medium; keduanya berkaitan tetapi tidak identik. Nilai K dari uji dan skala berbeda dapat berbeda.",
        "Nilai K membantu menginterpretasikan laju aliran dan karakter akuifer, namun perlu dicatat satuan, metode, kedalaman, dan kondisi uji.",
        ["Meringkas distribusi K terukur.", "Membandingkan litologi hanya jika metode dan satuannya sebanding."],
        ["freeze_cherry_1979"],
        equation=r"\mathbf{q} = -K \nabla h",
        variables="q: debit spesifik (fluks per luas); K: konduktivitas hidraulik; h: tinggi hidraulik. Dalam medium anisotropik, K dapat berupa tensor.",
        related=["Hukum Darcy dan gradien hidraulik", "Transmisivitas dan simpanan akuifer"],
        limitations="Interpolasi nilai K hanya memperkirakan pola di antara titik; tidak mengukur sifat di area tanpa data.",
    ),
    _topic(
        "Aquifer Properties",
        "Transmisivitas dan Simpanan Akuifer",
        ["transmisivitas", "T", "specific storage", "storativity", "specific yield", "ketebalan akuifer"],
        "Transmisivitas T menyatakan kemampuan keseluruhan ketebalan jenuh menghantarkan air.",
        "Untuk lapisan homogen dengan K vertikal seragam, T = K dikalikan ketebalan jenuh b. Koefisien simpanan S menyatakan volume air yang dilepas atau diterima per luas akuifer per perubahan tinggi hidraulik; parameter dan interpretasinya berbeda pada akuifer tertekan dan bebas.",
        "T dan S berperan dalam analisis uji pemompaan serta respons sistem; keduanya harus ditafsirkan bersama kondisi batas dan desain uji.",
        ["Memeriksa konsistensi unit K, b, dan T.", "Membandingkan hasil uji hanya pada kondisi yang sebanding."],
        ["freeze_cherry_1979"],
        equation=r"T = \int_0^b K(z)\,dz \quad \text{(homogen: } T = Kb\text{)}",
        variables="T: transmisivitas (L²/T); K: konduktivitas hidraulik (L/T); b: ketebalan jenuh (L).",
        classifications=[
            ("Akuifer tertekan", "S mencakup pelepasan akibat kompresibilitas air dan kerangka."),
            ("Akuifer bebas", "Perubahan simpanan didominasi drainase gravitasional; specific yield sering relevan."),
        ],
        related=["Porositas, porositas efektif, dan simpanan", "Uji akuifer dan interpretasi pemompaan"],
    ),
    _topic(
        "Groundwater Hydraulics",
        "Hukum Darcy dan Gradien Hidraulik",
        ["hukum Darcy", "Darcy", "gradien hidraulik", "gradient", "head", "debit spesifik", "aliran air tanah"],
        "Hukum Darcy menggambarkan aliran laminar melalui medium berpori pada skala kontinu.",
        "Aliran bergerak dari tinggi hidraulik lebih besar ke lebih kecil. Tinggi hidraulik mencakup elevasi dan tekanan; gradien harus dihitung dari pengukuran dengan datum dan satuan yang konsisten.",
        "Arah dan besaran gradien membantu menginterpretasikan aliran, tetapi vektor aliran aktual bergantung pada konduktivitas dan anisotropi.",
        ["Menghitung gradien dari piezometer yang tersurvei.", "Membandingkan pola MAT hanya jika waktu pengukuran sebanding."],
        ["freeze_cherry_1979", "usgs_ground_water_atlas"],
        equation=r"Q = -K A \frac{\Delta h}{\Delta l}",
        variables="Q: debit; K: konduktivitas hidraulik; A: luas penampang; Δh/Δl: gradien tinggi hidraulik. Tanda negatif menunjukkan aliran menurun terhadap head.",
        related=["Konduktivitas hidraulik dan permeabilitas", "Permukaan air tanah dan potensiometrik"],
    ),
    _topic(
        "Groundwater Hydraulics",
        "Permukaan Air Tanah dan Potensiometrik",
        ["muka air tanah", "MAT", "potensiometrik", "kontur", "arah aliran", "water table"],
        "Permukaan air tanah menggambarkan elevasi head pada akuifer bebas; permukaan potensiometrik menggambarkan head pada akuifer tertentu.",
        "Peta kontur dibuat dari pengukuran yang merujuk datum elevasi sama. Aliran idealnya tegak lurus kontur head pada medium isotropik; anisotropi, batas, dan sumur pompa dapat mengubah pola.",
        "Peta MAT membantu memvisualisasikan gradien, namun pembacaan arah aliran perlu mempertimbangkan waktu, akuifer yang disadap, dan kondisi pemompaan.",
        ["Membuat peta dari pengukuran tersurvei.", "Menampilkan ketidakpastian dan titik pengamatan bersama kontur."],
        ["freeze_cherry_1979", "usgs_ground_water_atlas"],
        related=["Hukum Darcy dan gradien hidraulik", "Pemetaan hidrogeologi berbasis GIS"],
        limitations="Permukaan interpolasi bukan pengukuran kontinu; batas convex hull dan jarak antar titik membatasi cakupan.",
    ),
    _topic(
        "Groundwater Hydraulics",
        "Aliran Air Tanah dan Sistem Aliran",
        ["sistem aliran", "flow net", "recharge", "discharge", "aliran regional", "batas hidraulik"],
        "Sistem aliran air tanah tersusun dari daerah imbuhan, lintasan aliran, dan daerah pelepasan.",
        "Pola ditentukan oleh topografi, heterogenitas, batas hidraulik, struktur, serta kedalaman sistem. Flow net merupakan representasi konseptual yang menghubungkan garis alir dan kontur head pada asumsi tertentu.",
        "Model sistem aliran membantu menghubungkan variasi MAT dan kimia air, tetapi pola lokal tidak membuktikan jalur regional tanpa data head dan geologi yang cukup.",
        ["Membuat hipotesis lintasan aliran.", "Membandingkan kualitas air menurut posisi hidrologis."],
        ["freeze_cherry_1979", "usgs_ground_water_atlas"],
        classifications=[
            ("Lokal", "Lintasan relatif pendek dan dangkal."),
            ("Menengah", "Lintasan melibatkan bagian sistem yang lebih luas."),
            ("Regional", "Lintasan panjang dan dapat mencapai kedalaman lebih besar."),
        ],
        related=["Pengisian dan pelepasan air tanah", "Interaksi air permukaan dan air tanah"],
    ),
    _topic(
        "Groundwater Exploration and Testing",
        "Eksplorasi Air Tanah dan Geofisika",
        ["eksplorasi air tanah", "geofisika", "resistivitas", "survei", "sumur", "borehole"],
        "Eksplorasi air tanah menggabungkan geologi, data sumur, geofisika, dan verifikasi lapangan.",
        "Metode resistivitas atau geofisika lain mengukur respons fisik yang tidak unik terhadap litologi dan kejenuhan. Interpretasi perlu kalibrasi terhadap singkapan, log sumur, atau pengeboran.",
        "Data geofisika dapat membantu memilih lokasi investigasi, tetapi tidak otomatis mengidentifikasi akuifer atau kualitas air.",
        ["Merencanakan kombinasi pengukuran dan verifikasi.", "Mencatat metode, konfigurasi, dan asumsi interpretasi."],
        ["freeze_cherry_1979", "usgs_ground_water_atlas"],
        classifications=[
            ("Data langsung", "Contoh: litologi cutting, core, dan log sumur."),
            ("Data tidak langsung", "Contoh: respons geofisika yang memerlukan interpretasi."),
        ],
        related=["Pemetaan geologi dan peta regional", "Uji akuifer dan interpretasi pemompaan"],
        limitations="Nilai resistivitas sendiri tidak menentukan jenis air atau litologi secara unik.",
    ),
    _topic(
        "Groundwater Exploration and Testing",
        "Konstruksi Sumur dan Data Hidrogeologi",
        ["sumur", "screen", "casing", "log sumur", "kedalaman", "konstruksi sumur"],
        "Catatan konstruksi sumur menjelaskan interval saringan, casing, kedalaman, dan unit yang disadap.",
        "Pengukuran MAT pada sumur harus ditautkan pada akuifer yang disadap serta kondisi sumur. Sumur dengan saringan panjang dapat mengintegrasikan beberapa lapisan dan menyamarkan gradien vertikal.",
        "Informasi konstruksi penting untuk menafsirkan uji pemompaan, kualitas sampel, dan perbandingan antar sumur.",
        ["Memeriksa interval saringan dan kedalaman sebelum analisis.", "Mencatat apakah sampel berasal dari satu atau beberapa unit."],
        ["freeze_cherry_1979"],
        related=["Klasifikasi akuifer dan lapisan pembatas", "Pengambilan sampel dan kendali mutu air"],
        limitations="Jika metadata konstruksi tidak tersedia, interpretasi kedalaman dan akuifer perlu diberi batasan.",
    ),
    _topic(
        "Groundwater Exploration and Testing",
        "Uji Akuifer dan Interpretasi Pemompaan",
        ["uji akuifer", "uji pemompaan", "Theis", "Cooper-Jacob", "drawdown", "well test"],
        "Uji pemompaan mengukur respons head terhadap ekstraksi untuk menaksir parameter hidraulik.",
        "Analisis transien seperti Theis menggunakan asumsi ideal akuifer dan sumur; pendekatan garis lurus Cooper–Jacob merupakan pendekatan waktu lanjut pada kondisi tertentu. Kebocoran, batas, penyimpanan sumur, dan penetrasi parsial dapat memengaruhi hasil.",
        "Interpretasi harus memeriksa data laju pompa, waktu, jarak, recovery, konstruksi sumur, serta satuan sebelum melaporkan K, T, atau S.",
        ["Mengevaluasi hasil uji sumur.", "Membandingkan parameter uji yang memiliki asumsi dan prosedur sebanding."],
        ["freeze_cherry_1979"],
        equation=r"s = \frac{Q}{4\pi T}W(u), \qquad u = \frac{r^2 S}{4Tt}",
        variables="s: penurunan head; Q: debit pompa; T: transmisivitas; W(u): fungsi sumur Theis; r: jarak; S: koefisien simpanan; t: waktu.",
        related=["Transmisivitas dan simpanan akuifer", "Konstruksi sumur dan data hidrogeologi"],
        limitations="Rumus Theis memerlukan asumsi model; hasilnya bukan nilai universal tanpa uji dan evaluasi kondisi batas.",
    ),
    _topic(
        "Groundwater Quality and Hydrogeochemistry",
        "Kualitas Air dan Kimia Hidrogeologi",
        ["hidrogeokimia", "kualitas air", "parameter kimia", "sampling", "air tanah"],
        "Kimia air tanah mencerminkan sumber imbuhan, reaksi air-batuan, pencampuran, waktu tinggal, dan pengaruh antropogenik.",
        "Interpretasi memerlukan parameter lapangan dan laboratorium, satuan konsisten, batas deteksi, serta prosedur sampling. Pola kimia bersifat bukti untuk diuji bersama kondisi geologi dan hidrologi.",
        "Data kualitas air dapat menunjukkan variasi spasial dan temporal, tetapi tidak secara tunggal menentukan sumber atau keamanan konsumsi.",
        ["Meringkas pH, EC, TDS, ion mayor, dan parameter lain sesuai data.", "Membandingkan dengan pedoman yang berlaku dan penggunaan air yang dimaksud."],
        ["freeze_cherry_1979", "who_2022"],
        related=["pH, alkalinitas, dan sistem karbonat", "EC, TDS, dan mineralisasi", "Interaksi air-batuan dan pemodelan geokimia"],
        limitations="AquaSense tidak melakukan penilaian kelayakan air minum secara menyeluruh hanya dari parameter terbatas.",
    ),
    _topic(
        "Groundwater Quality and Hydrogeochemistry",
        "pH, Alkalinitas, dan Sistem Karbonat",
        ["pH", "alkalinitas", "karbonat", "bikarbonat", "keasaman", "buffer"],
        "pH mengukur aktivitas ion hidrogen secara logaritmik, sedangkan alkalinitas menggambarkan kapasitas penetralan asam.",
        "Sistem karbonat menghubungkan CO₂ terlarut, bikarbonat, karbonat, dan pH. Nilai pH dipengaruhi temperatur, tekanan parsial CO₂, reaksi mineral, dan cara pengukuran; alkalinitas perlu dianalisis terpisah.",
        "pH membantu memahami spesiasi kimia dan potensi reaksi, namun tidak merangkum seluruh kualitas atau keamanan air.",
        ["Membaca pH bersama alkalinitas dan ion mayor.", "Mencatat metode pengukuran lapangan dan temperatur."],
        ["freeze_cherry_1979", "phreeqc_2013", "who_2022"],
        equation=r"\mathrm{pH} = -\log_{10} a_{\mathrm{H}^+}",
        variables="aH+: aktivitas ion hidrogen, bukan sekadar konsentrasi tanpa koreksi aktivitas. Untuk air alami, komposisi ion dan kekuatan ion memengaruhi interpretasi.",
        related=["Interaksi air-batuan dan pemodelan geokimia", "Pengambilan sampel dan kendali mutu air"],
        limitations="Pedoman kesehatan dan operasional dapat berbeda tujuan; jangan memperlakukan satu rentang pH sebagai klasifikasi universal.",
    ),
    _topic(
        "Groundwater Quality and Hydrogeochemistry",
        "EC, TDS, dan Mineralisasi Air",
        ["EC", "electrical conductivity", "TDS", "salinitas", "mineralisasi", "konduktivitas listrik"],
        "EC mengukur kemampuan air menghantarkan arus; TDS menyatakan jumlah zat terlarut menurut metode penetapan.",
        "EC dipengaruhi konsentrasi dan mobilitas ion serta temperatur. TDS dapat diukur secara gravimetri atau diperkirakan dari EC dengan faktor empiris yang bergantung pada komposisi; kedua besaran tidak identik.",
        "Pola EC/TDS dapat membantu mengidentifikasi variasi mineralisasi, tetapi tidak mengenali sumber terlarut secara unik.",
        ["Memetakan distribusi tiap parameter dengan rentang skala datanya sendiri.", "Memeriksa unit, kalibrasi temperatur, dan metode laboratorium."],
        ["freeze_cherry_1979", "who_2022"],
        related=["Kualitas air dan kimia hidrogeologi", "Diagram fasies dan ion mayor"],
        limitations="Nilai EC atau TDS saja tidak membuktikan kontaminasi, intrusi air laut, atau kelayakan konsumsi.",
    ),
    _topic(
        "Groundwater Quality and Hydrogeochemistry",
        "Ion Mayor, Fasies Air, dan Diagram Hidrokimia",
        ["ion mayor", "fasies air", "Piper", "Stiff", "Schoeller", "geokimia"],
        "Fasies hidrokimia merangkum komposisi relatif ion terlarut untuk membandingkan sampel air.",
        "Diagram seperti Piper memerlukan data kation dan anion mayor dalam satuan ekuivalen yang konsisten. Diagram Stiff atau Schoeller menampilkan pola komposisi dengan bentuk berbeda; tidak ada satu diagram yang menetapkan sumber secara pasti.",
        "Perubahan fasies dapat menjadi petunjuk evolusi air, pencampuran, atau reaksi, yang harus diuji terhadap geologi dan proses aliran.",
        ["Membandingkan sampel yang memiliki analisis ion lengkap.", "Memeriksa neraca muatan sebelum klasifikasi."],
        ["freeze_cherry_1979", "phreeqc_2013"],
        classifications=[
            ("Tipe kation / anion dominan", "Ditetapkan dari proporsi ekuivalen ion mayor yang terukur."),
            ("Facies", "Ringkasan komposisi relatif; bukan nama sumber atau asal air yang otomatis terverifikasi."),
        ],
        related=["Kualitas air dan kimia hidrogeologi", "Pemeriksaan keseimbangan ion dan kendali mutu"],
        limitations="AquaSense tidak boleh mengarang fasies jika dataset tidak memuat ion mayor yang diperlukan.",
    ),
    _topic(
        "Groundwater Quality and Hydrogeochemistry",
        "Pengambilan Sampel dan Kendali Mutu Air",
        ["sampling", "kendali mutu", "QA QC", "blank", "duplikat", "keseimbangan ion"],
        "Kualitas interpretasi kimia bergantung pada sampling, preservasi, kalibrasi, dan kendali mutu analisis.",
        "Catatan perlu mencakup lokasi, waktu, metode, wadah, filtrasi, preservasi, temperatur, batas deteksi, dan hasil blank/duplikat bila tersedia. Uji keseimbangan ion membantu mengevaluasi konsistensi analisis ion mayor.",
        "Kendali mutu membedakan variasi lingkungan dari artefak sampling atau laboratorium dan penting sebelum membandingkan antar lokasi.",
        ["Menandai parameter tanpa metadata metode.", "Menyimpan sumber, unit, waktu, dan batas deteksi bersama hasil."],
        ["freeze_cherry_1979", "phreeqc_2013", "who_2022"],
        equation=r"\mathrm{CBE}(\%) = 100\,\frac{\sum C-\sum A}{\sum C+\sum A}",
        variables="CBE: kesalahan keseimbangan kation-anion; ΣC dan ΣA: jumlah ekuivalen kation dan anion dalam meq/L. Batas penerimaan harus mengikuti metode atau laboratorium yang digunakan.",
        related=["Ion mayor, fasies air, dan diagram hidrokimia", "pH, alkalinitas, dan sistem karbonat"],
        limitations="Rumus hanya berlaku bila ion utama dan satuannya memadai; tidak menggantikan QA/QC laboratorium.",
    ),
    _topic(
        "Groundwater Quality and Hydrogeochemistry",
        "Interaksi Air-Batuan dan Pemodelan Geokimia",
        ["air-batuan", "pelarutan", "presipitasi", "spesiasi", "PHREEQC", "reaksi geokimia"],
        "Interaksi air-batuan meliputi pelarutan, presipitasi, pertukaran ion, oksidasi-reduksi, dan reaksi permukaan.",
        "PHREEQC dapat menghitung spesiasi dan indeks kejenuhan serta mendukung model reaksi tertentu. Hasil bergantung pada komposisi awal, kondisi batas, termodinamika, dan model yang dipilih; keluaran simulasi bukan pengukuran lapangan.",
        "Model membantu menguji apakah reaksi yang diusulkan konsisten dengan komposisi air dan mineral yang didukung data.",
        ["Menguji hipotesis geokimia dengan input terukur.", "Melaporkan asumsi, basis data termodinamika, dan ketidakpastian."],
        ["phreeqc_2013", "freeze_cherry_1979"],
        related=["Identifikasi mineral", "pH, alkalinitas, dan sistem karbonat"],
        limitations="AquaSense tidak menjalankan PHREEQC atau mengklaim hasil model reaksi dari parameter yang tidak tersedia.",
    ),
    _topic(
        "Recharge and Discharge",
        "Pengisian dan Pelepasan Air Tanah",
        ["imbuhan", "recharge", "pelepasan", "discharge", "infiltrasi", "muka air tanah"],
        "Imbuhan adalah aliran yang menambah air pada zona jenuh; pelepasan mengurangi simpanan atau mengalirkannya keluar.",
        "Imbuhan dapat berasal dari presipitasi yang meresap, kebocoran sungai, atau perpindahan antarakuifer. Pelepasan dapat terjadi ke sungai, mata air, sumur, laut, atau evapotranspirasi. Besaran dan musimnya memerlukan data hidrologi.",
        "Pola imbuhan dan pelepasan menjelaskan perubahan MAT serta kerentanan terhadap pemompaan dan kontaminasi.",
        ["Membandingkan MAT musiman dengan curah hujan dan penggunaan sumur.", "Mencari data debit atau mata air untuk menguji model konseptual."],
        ["freeze_cherry_1979", "usgs_ground_water_atlas"],
        related=["Siklus hidrologi dan air tanah", "Aliran air tanah dan sistem aliran"],
    ),
    _topic(
        "Recharge and Discharge",
        "Interaksi Air Permukaan dan Air Tanah",
        ["sungai", "baseflow", "interaksi sungai akuifer", "mata air", "surface water", "groundwater"],
        "Sungai dapat menerima aliran dasar dari akuifer atau kehilangan air ke akuifer bergantung pada gradien dan konektivitas.",
        "Hubungan dapat berubah menurut musim, posisi sepanjang saluran, pemompaan, dan kondisi banjir. Head sungai dan akuifer, debit, serta geometri dasar sungai membantu menguji arah pertukaran.",
        "Keterhubungan menghubungkan kualitas dan kuantitas air permukaan dengan kondisi akuifer.",
        ["Menyusun kebutuhan data pasangan sungai-piezometer.", "Menafsirkan mata air sebagai titik keluaran hanya bila lokasinya terverifikasi."],
        ["freeze_cherry_1979", "usgs_ground_water_atlas"],
        classifications=[
            ("Sungai gaining", "Menerima kontribusi aliran air tanah pada kondisi yang diamati."),
            ("Sungai losing", "Kehilangan air ke akuifer pada kondisi yang diamati."),
        ],
        related=["Pengisian dan pelepasan air tanah", "Aliran air tanah dan sistem aliran"],
        limitations="Klasifikasi dapat berubah waktu; jangan mengasumsikan arah interaksi tanpa data head atau debit.",
    ),
    _topic(
        "Groundwater Contamination",
        "Kontaminan dan Transport Zat Terlarut",
        ["kontaminasi", "adveksi", "dispersi", "difusi", "sorpsi", "degradasi"],
        "Kontaminan dapat bergerak melalui adveksi, dispersi, difusi, dan reaksi dengan medium atau air.",
        "Kecepatan transport berbeda dari kecepatan aliran air karena porositas efektif dan retardasi. Sorpsi, transformasi, peluruhan, dan sumber yang berubah waktu dapat mengubah konsentrasi. Model perlu data properti medium dan sifat zat.",
        "Satu pola konsentrasi tidak menentukan sumber atau lintasan kontaminan secara unik.",
        ["Membedakan pengamatan konsentrasi dari atribusi sumber.", "Merencanakan jaringan sampling dan parameter transport yang relevan."],
        ["freeze_cherry_1979", "usgs_modflow"],
        equation=r"\frac{\partial C}{\partial t} = \nabla\!\cdot(D\nabla C) - \mathbf{v}\!\cdot\nabla C - \lambda C",
        variables="C: konsentrasi; D: tensor dispersi/difusi; v: kecepatan aliran pori; λ: konstanta peluruhan orde satu pada model sederhana.",
        related=["Kerentanan dan perlindungan akuifer", "Pengambilan sampel dan kendali mutu air"],
        limitations="Persamaan adalah bentuk konseptual sederhana; model aktual memerlukan kondisi batas dan parameter terukur.",
    ),
    _topic(
        "Groundwater Contamination",
        "Kerentanan dan Perlindungan Akuifer",
        ["kerentanan akuifer", "perlindungan", "sumber pencemar", "zona imbuhan", "risk"],
        "Kerentanan menggambarkan kecenderungan sistem air tanah menerima beban dari permukaan atau sumber tertentu.",
        "Indeks kerentanan dapat menggabungkan kedalaman MAT, imbuhan, media akuifer, tanah, topografi, zona tak jenuh, dan konduktivitas. Risiko juga memerlukan informasi bahaya sumber pencemar dan paparan.",
        "Peta kerentanan adalah alat penyaringan; kelasnya bukan pengukuran kontaminasi atau hasil uji kualitas air.",
        ["Menentukan prioritas pemantauan.", "Memisahkan kerentanan intrinsik dari risiko aktual."],
        ["freeze_cherry_1979"],
        classifications=[
            ("Kerentanan intrinsik", "Didasarkan terutama pada sifat alami sistem."),
            ("Risiko spesifik", "Menggabungkan bahaya, jalur, dan konsekuensi/paparan."),
        ],
        related=["Kontaminan dan transport zat terlarut", "Pengisian dan pelepasan air tanah"],
        limitations="Dataset kualitas air pengguna tidak otomatis menyediakan komponen untuk menghitung indeks kerentanan.",
    ),
    _topic(
        "Groundwater Contamination",
        "Intrusi Air Laut dan Salinisasi",
        ["intrusi air laut", "salinisasi", "air payau", "klorida", "pesisir", "sea water intrusion"],
        "Intrusi air laut adalah pergerakan air asin ke dalam akuifer air tawar pada kondisi hidraulik tertentu.",
        "Pemompaan, perubahan imbuhan, elevasi muka laut, stratigrafi, dan konektivitas akuifer dapat memengaruhi antarmuka. EC/TDS tinggi tidak spesifik terhadap intrusi; ion klorida, rasio ion, data isotop, dan konteks lokasi dapat membantu menguji hipotesis.",
        "Salinisasi memengaruhi ketersediaan air dan perlu dipantau melalui jaringan spasial serta temporal.",
        ["Mengkaji tren EC/TDS bersama ion mayor dan jarak pantai.", "Memverifikasi geologi dan data elevasi head."],
        ["freeze_cherry_1979", "usgs_ground_water_atlas", "who_2022"],
        related=["EC, TDS, dan mineralisasi air", "Ion mayor, fasies air, dan diagram hidrokimia"],
        limitations="Tidak dapat disimpulkan dari EC atau TDS saja, dan tidak ada batas universal jarak intrusi.",
    ),
    _topic(
        "Hydrogeological Mapping and Models",
        "Pemetaan Hidrogeologi Berbasis GIS",
        ["peta hidrogeologi", "GIS", "spasial", "lapisan peta", "koordinat", "CRS"],
        "Pemetaan hidrogeologi menggabungkan lokasi pengukuran dengan geologi, relief, hidrologi, dan metadata.",
        "Data harus memakai CRS yang tepat, satuan yang konsisten, skala yang sesuai, dan atribut sumber yang jelas. Peta titik menunjukkan pengamatan; poligon satuan perlu berasal dari peta geologi atau pemetaan yang dapat ditelusuri.",
        "GIS membantu membandingkan pola antarparameter dan geologi, tetapi overlay bukan bukti sebab-akibat.",
        ["Mengintegrasikan koordinat sumur dan layer geologi.", "Mencatat skala, sumber, tahun, serta cakupan layer."],
        ["earle_2019", "usgs_ground_water_atlas"],
        related=["Pemetaan geologi dan peta regional", "Permukaan air tanah dan potensiometrik"],
        limitations="Reverse geocoding atau nama administratif bukan sumber peta geologi.",
    ),
    _topic(
        "Hydrogeological Mapping and Models",
        "Interpolasi Spasial dan Batas Interpretasi",
        ["interpolasi", "IDW", "nearest neighbor", "convex hull", "ketidakpastian", "peta kontur"],
        "Interpolasi memperkirakan nilai di lokasi tanpa pengukuran berdasarkan nilai dan posisi sampel.",
        "IDW memberi bobot berdasar jarak untuk variabel numerik; nearest neighbor mewarisi kategori titik terdekat untuk data kategorikal. Hasil bergantung pada distribusi titik, parameter metode, CRS, batas mask, dan jarak antar titik.",
        "Permukaan interpolasi adalah estimasi, bukan pengukuran. Extrapolasi di luar dukungan data dan klasifikasi kategorikal tidak boleh ditafsirkan sebagai batas geologi terverifikasi.",
        ["Menampilkan titik asli di atas permukaan.", "Membatasi mask pada cakupan studi dan memberi tanda No Data."],
        ["freeze_cherry_1979"],
        classifications=[
            ("Numerik", "Dapat diestimasi dengan metode numerik seperti IDW jika data dan dukungan memadai."),
            ("Kategorikal", "Perlu metode kategori seperti nearest neighbor; tidak diolah sebagai angka."),
        ],
        related=["Pemetaan hidrogeologi berbasis GIS", "Peta MAT dan potensiometrik"],
        limitations="Interpolasi tidak memperhitungkan struktur geologi kecuali metode dan data memasukkan kendala tersebut.",
    ),
    _topic(
        "Hydrogeological Mapping and Models",
        "Pemodelan Aliran Air Tanah dengan MODFLOW",
        ["MODFLOW", "model numerik", "finite difference", "model air tanah", "kalibrasi"],
        "MODFLOW adalah keluarga kode USGS untuk memodelkan aliran air tanah menggunakan diskretisasi numerik.",
        "Model memerlukan grid, lapisan, parameter hidraulik, imbuhan, pemompaan, kondisi batas, dan kondisi awal. Kalibrasi terhadap head atau debit harus diikuti evaluasi sensitivitas dan ketidakpastian.",
        "Model menguji skenario berdasarkan asumsi; kecocokan model bukan bukti tunggal bahwa konseptualisasi geologi benar.",
        ["Mempelajari kebutuhan data sebelum membangun model.", "Mendokumentasikan versi kode, input, kalibrasi, dan batas model."],
        ["usgs_modflow", "freeze_cherry_1979"],
        related=["Uji akuifer dan interpretasi pemompaan", "Aliran air tanah dan sistem aliran"],
        limitations="AquaSense tidak menjalankan MODFLOW; halaman ini merangkum sumber dan konsep saja.",
    ),
    _topic(
        "Groundwater Management",
        "Pengelolaan dan Keberlanjutan Sumber Daya Air Tanah",
        ["pengelolaan air tanah", "keberlanjutan", "pemompaan", "neraca air", "deplesi"],
        "Pengelolaan berkelanjutan menimbang pengambilan, pengisian, kualitas, kebutuhan pengguna, dan dampak ekosistem.",
        "Estimasi imbuhan tidak otomatis sama dengan volume aman untuk diekstraksi. Ambang pengelolaan perlu mempertimbangkan koneksi sungai, penurunan head, intrusi, subsidensi, kualitas, dan tujuan lokal.",
        "Keputusan perlu didukung pemantauan jangka panjang, skenario, serta tata kelola yang sesuai dengan wilayah dan peraturan.",
        ["Membandingkan tren MAT dan kualitas air.", "Menggunakan neraca air sebagai salah satu, bukan satu-satunya, masukan keputusan."],
        ["freeze_cherry_1979", "usgs_ground_water_atlas", "who_2022"],
        related=["Pengisian dan pelepasan air tanah", "Pemantauan air tanah dan perubahan temporal"],
        limitations="Tidak ada ambang ekstraksi universal yang dapat diturunkan dari dataset observasi terbatas.",
    ),
    _topic(
        "Groundwater Management",
        "Pemantauan Air Tanah dan Perubahan Temporal",
        ["pemantauan", "monitoring", "tren", "time series", "iklim", "muka air"],
        "Pemantauan berulang mengukur perubahan head, debit, kualitas, dan kondisi sumur dari waktu ke waktu.",
        "Rancangan jaringan perlu memperhatikan tujuan, frekuensi, datum, konsistensi metode, dan keterwakilan musim. Tren jangka panjang memerlukan pemisahan variasi musiman, pemompaan, dan perubahan iklim atau penggunaan lahan.",
        "Data sesaat dari satu kampanye tidak mewakili dinamika musiman atau tren tahunan.",
        ["Menyimpan tanggal dan metode pada setiap pengukuran.", "Membandingkan sumur yang menyadap unit dan interval yang sebanding."],
        ["freeze_cherry_1979", "usgs_ground_water_atlas"],
        related=["Kualitas air dan kimia hidrogeologi", "Pengisian dan pelepasan air tanah"],
        limitations="Interpretasi tren memerlukan deret waktu; urutan titik spasial bukan pengganti data temporal.",
    ),
]


def filter_reference_entries(query="", domain="", subcategory="", keywords=()):
    """Return entries matching text, category, subcategory, and selected tags."""
    search_text = str(query).casefold().strip()
    search_terms = re.findall(r"\w+", search_text, flags=re.UNICODE)
    chosen_keywords = {str(keyword).casefold() for keyword in keywords}
    matches = []

    for entry in REFERENCE_ENTRIES:
        if domain and entry["domain"] != domain:
            continue
        if subcategory and entry["subcategory"] != subcategory:
            continue
        entry_keywords = {keyword.casefold() for keyword in entry["keywords"]}
        if chosen_keywords and not chosen_keywords.issubset(entry_keywords):
            continue
        if search_text:
            source_text = " ".join(
                REFERENCE_SOURCES[source_id]["citation"]
                for source_id in entry["sources"]
            )
            searchable = " ".join(
                [
                    entry["title"],
                    entry["domain"],
                    entry["subcategory"],
                    entry["summary"],
                    entry["explanation"],
                    entry["significance"],
                    entry["variables"],
                    " ".join(entry["keywords"]),
                    " ".join(entry["applications"]),
                    " ".join(entry["related"]),
                    " ".join(source_text.split()),
                ]
            ).casefold()
            if not all(term in searchable for term in search_terms):
                continue
        matches.append(entry)
    return matches


def recommend_reference_topics(dataframe):
    """Suggest existing topics only when matching nonempty dataset columns exist."""
    if dataframe is None or dataframe.empty:
        return []

    available = {}
    for column in dataframe.columns:
        normalized = str(column).casefold().replace(" ", "").replace("_", "")
        available[normalized] = column

    recommendations = []

    def has_values(aliases):
        for alias in aliases:
            column = available.get(alias.casefold().replace(" ", "").replace("_", ""))
            if column is not None and dataframe[column].notna().any():
                return True
        return False

    mapping = [
        (["litologi"], "Bahan Bumi dan Siklus Batuan"),
        (["litologi"], "Pemetaan Geologi dan Peta Regional"),
        (["jenis_akuifer", "akuifertipe", "aquifer_type"], "Klasifikasi Akuifer dan Lapisan Pembatas"),
        (["ph"], "pH, Alkalinitas, dan Sistem Karbonat"),
        (["ec_uscm", "electricalconductivity", "ec"], "EC, TDS, dan Mineralisasi Air"),
        (["tds_mgl", "tds", "totaldissolvedsolids"], "EC, TDS, dan Mineralisasi Air"),
        (
            ["konduktivitas_hidraulik_m_hari", "hydraulicconductivity", "k"],
            "Konduktivitas Hidraulik dan Permeabilitas",
        ),
        (["transmisivitas", "transmissivity", "t"], "Transmisivitas dan Simpanan Akuifer"),
        (
            ["elevasi_mat_m", "kedalaman_mat_m", "waterlevel", "groundwaterlevel"],
            "Permukaan Air Tanah dan Potensiometrik",
        ),
    ]

    topic_by_title = {entry["title"]: entry for entry in REFERENCE_ENTRIES}
    for aliases, title in mapping:
        if has_values(aliases) and title in topic_by_title and title not in recommendations:
            recommendations.append(title)
    has_coordinates = has_values(["latitude", "lat", "y"]) and has_values(
        ["longitude", "lon", "long", "x"]
    )
    if has_coordinates:
        for title in (
            "Pemetaan Hidrogeologi Berbasis GIS",
            "Interpolasi Spasial dan Batas Interpretasi",
        ):
            if title in topic_by_title and title not in recommendations:
                recommendations.append(title)
    return recommendations
