# Dokumentasi Teknis, Sintesis Analisis, dan Blueprint Desain Kartografis: Evaluasi Efektivitas Taman Nasional Gunung Leuser (2019–2025)

**Penyusun:** Harun Al Rasyid  
**Periode Kajian:** 2019–2025  
**Cakupan Spasial:** Taman Nasional Gunung Leuser (TNGL) & Zona Penyangga (*Buffer*) 100 km (Aceh & Sumatera Utara)  
**Spesifikasi Output Visual:** 7 Layout Peta Tematik (Rasio 4:5) + Panel & Animasi *Time-Series* (2019 $\rightarrow$ 2021 $\rightarrow$ 2025)  

---

## 1. Ringkasan Eksekutif & Sintesis Kajian

Kajian ini mengevaluasi peran **Taman Nasional Gunung Leuser (TNGL)** sebagai benteng alami penyerapan karbon dan penyangga perubahan iklim mikro pada periode **2019–2025** dengan memanfaatkan data penginderaan jauh multi-sensor (Landsat 8/9 OLI & TIRS, Sentinel-2 MSI, Sentinel-1 C-band SAR, DEM NASADEM/SRTM, VIIRS Nighttime Lights, dan Hansen Global Forest Change) yang diolah pada platform Google Earth Engine.

### 1.1 Perbandingan Kuantitatif Zona Dalam TNGL vs. Luar Buffer
Pengujian komparatif menggunakan **uji-$t$ Welch** terhadap **574 titik sampel** (`298` titik di dalam kawasan inti TNGL dan `276` titik di zona permukiman *buffer* luar) menunjukkan bahwa seluruh indikator utama bergerak konsisten dengan hipotesis perlindungan kawasan:

| Indikator Utama | Dalam TNGL | Luar Buffer | Selisih ($\Delta$) | Statistik Uji | Makna Ekologis & Iklim Mikro |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Cadangan Karbon** ($\text{Ton/Ha}$) | $64,48$ | $57,10$ | $+7,38$ ($+12,9\%$) | $t = 11,7848$; $p = 4,07 \times 10^{-29}$ | Kawasan hutan lindung menyimpan stok karbon secara signifikan lebih tinggi dibandingkan bentang lahan luar. |
| **Suhu Permukaan / LST** ($^\circ\text{C}$) | $22,61$ | $27,90$ | $-5,29$ | $t = -19,5547$; $p = 5,14 \times 10^{-70}$ | Efek pendinginan lokal yang konsisten di dalam kawasan melalui evapotranspirasi dan peneduhan kanopi. |
| **Indeks Terbangun / NDBI** | $-0,2080$ | $-0,1807$ | $-0,0273$ | $t = -13,0139$ | Tekanan lahan terbangun lebih rendah di dalam kawasan; zona luar berada pada fase awal konversi antropogenik. |
| **Stres Termal (UTFVI & UHI)** | Lebih rendah | Lebih tinggi | Signifikan | — | Tidak ditemukan tekanan stres termal (*heat island stress*) pada area inti TNGL. |

### 1.2 Dinamika Spasial (2019–2025) & Validitas Pemodelan
* **Neraca Karbon Regional:** Wilayah defisit karbon/emisi ($3.600.596,60\text{ Ha}$ atau $51,4\%$) melampaui wilayah surplus karbon/$sink$ ($3.411.164,57\text{ Ha}$ atau $48,6\%$) sebesar $\pm 189.432\text{ Ha}$ dari total luasan analisis karbon $7,01\text{ juta Ha}$.
* **Pergeseran Termal Lokal:** Wilayah pendinginan (*cooling*) mencakup $7.810.506,36\text{ Ha}$ ($56,9\%$), sementara $5.920.652,93\text{ Ha}$ ($43,1\%$) dari total area analisis termal ($13,73\text{ juta Ha}$) mengalami pemanasan (*warming*).
* **Kehilangan Tutupan Hutan (Deforestasi):** Tercatat seluas **$31.745,90\text{ Ha}$** sepanjang 2019–2025 (laju $\pm 4.500\text{–}5.300\text{ Ha/tahun}$), yang setara dengan batas atas teoretis $3,8\%$ luas TNGL apabila seluruhnya terjadi di dalam kawasan.
* **Evaluasi Model Machine Learning & Deep Learning:**
  * **Random Forest (Estimasi Karbon):** Menghasilkan $R^2 = 0,9994$, $\text{RMSE} = 1,5876\text{ Ton/Ha}$, dan $\text{MAE} = 0,5209\text{ Ton/Ha}$, dengan $\text{NDVI}$ sebagai fitur prediktor terkuat (*importance* $= 0,3786$).
  * **Regresi Spasial OLS (Suhu Permukaan LST):** Menghasilkan $R^2 = 0,3871$, mengonfirmasi peran elevasi dan $\text{NDVI}$ sebagai pengendali utama suhu permukaan, sementara $\pm 61\%$ varians dijelaskan faktor lain (albedo, kelembapan tanah, aspek lereng, emisivitas).
  * **Deep Learning LSTM:** Dilatih menggunakan 8 fitur deret waktu kuartalan (optik + SAR) periode 2019–2025 sebagai fondasi sistem peringatan dini anomali iklim mikro.

### 1.3 Catatan Kritis Metodologis & Implikasi Kebijakan
1. **Efek Pengganggu Elevasi (*Confounder*):** Selisih LST $5,29^\circ\text{C}$ bercampur dengan efek *lapse rate* atmosfer ($\approx 6,5^\circ\text{C/km}$) karena kawasan inti TNGL berada pada dataran tinggi pegunungan Bukit Barisan. Desain *propensity score matching* (berdasarkan elevasi, lereng, aspek, dan jarak jalan) direkomendasikan untuk mengisolasi efek pendinginan murni vegetasi.
2. **Harmonisasi Batas & Masker Luasan:** Luas penetapan kawasan hutan TNGL (SK Menhut 2014 / BBTNGL 2024) adalah $\pm 830.268,95\text{ Ha}$, sedangkan poligon batas total studi *buffer* 100 km mencakup $14.066.340,11\text{ Ha}$. Perbedaan total luasan pada analisis neraca karbon ($7,01\text{ juta Ha}$) dan termal ($13,73\text{ juta Ha}$) perlu diseragamkan maskernya sebelum publikasi ilmiah.
3. **Validasi Spasial & Temporal:** Perlu penerapan *spatial block cross-validation* pada Random Forest untuk menyingkirkan inflasi autokorelasi spasial, serta pelaporan metrik uji berbasis *walk-forward validation* untuk model LSTM.
4. **Dampak Sosial-Ekologis & Rekomendasi:** Fungsi "benteng" terbukti kuat pada kawasan inti TNGL, namun melemah pada bentang lahan penyangga yang dihuni $\pm 690.000\text{ jiwa}$. Intervensi prioritas meliputi penguatan tata ruang zona transisi, agroforestri, pembayaran jasa lingkungan, serta pemanfaatan peta pemanasan untuk mitigasi stres panas dan banjir bandang di hilir.

---

## 2. Inventaris Lengkap Dataset Spasial (`Geojson lomba`)

Berdasarkan file indeks `Katalog_Lengkap_GeoJSON_Lomba.csv`, repositori spasial terdiri atas **71 file GeoJSON** yang terbagi ke dalam **7 folder tematik**:

### 2.1 Ringkasan Struktur 7 Folder
| No | Nama Folder | Jumlah File | Fokus Tematik & Periode | Layer Perwakilan Utama pada Desain Peta |
| :-: | :--- | :---: | :--- | :--- |
| **01** | `01_Batas_Dan_Data_Pendukung` | 12 | Kerangka batas studi, jaringan jalan, topografi DEM/lereng, jarak spasial, dan cahaya malam VIIRS (2019, 2021, 2025). | `03_Batas_Total_Studi_100km.geojson`, `04_Jaringan_Jalan_Utama.geojson`, `06_Klasifikasi_Elevasi_DEM.geojson`, `10_Klasifikasi_Zonasi_Jarak_TNGL.geojson` |
| **02** | `02_Tutupan_Hutan_Dan_Permukiman` | 7 | Status tutupan hutan (2019, 2021, 2025), dinamika kehilangan/regenerasi hutan 2019–2025, dan ekspansi permukiman *buffer*. | `02_Dinamika_Perubahan_Hutan_2019_2025.geojson`, `01_Status_Tutupan_Hutan_2025.geojson`, `03_Zona_Permukiman_Buffer_2025.geojson` |
| **03** | `03_Parameter_2019` | 14 | Kondisi awal (*baseline*) tahun 2019 untuk karbon, biomassa AGB, LST, UHI, UTFVI, 6 indeks vegetasi/air/lahan, dan SAR VH. | `03_Suhu_Permukaan_LST_2019.geojson`, `01_Cadangan_Karbon_2019.geojson`, `06_Vegetasi_NDVI_2019.geojson` |
| **04** | `04_Parameter_2021` | 14 | Kondisi tengah periode (*mid-term*) tahun 2021 untuk seluruh 14 parameter biofisik, termal, dan struktur radar kanopi SAR VH. | `06_Vegetasi_NDVI_2021.geojson`, `09_Kelembapan_Kanopi_NDMI_2021.geojson`, `14_Radar_Kanopi_SAR_VH_2021.geojson` |
| **05** | `05_Parameter_2025` | 15 | Kondisi terkini tahun 2025 untuk 14 parameter biofisik ditambah layer laju perubahan karbon tahunan (`15_Laju_Carbon_Rate_2019_2025`). | `01_Cadangan_Karbon_2025.geojson`, `15_Laju_Carbon_Rate_2019_2025.geojson`, `12_Kawasan_Terbangun_NDBI_2025.geojson` |
| **06** | `06_Delta_Perubahan_2019_2025` | 9 | Peta selisih bersih ($\Delta = 2025 - 2019$) pada stok karbon, LST, UHI, UTFVI, NDVI, EVI, NDMI, NDBI, dan BSI. | `01_Delta_Carbon_Stock_2025_vs_2019.geojson`, `02_Delta_Suhu_LST_2025_vs_2019.geojson`, `08_Delta_Terbangun_NDBI_2025_vs_2019.geojson` |
| **07** | `07_Titik_Sampel_Dan_Ringkasan` | 2 | Titik sampel validasi statistik: Dalam TNGL (`298` titik) dan Permukiman Buffer Luar (`276` titik). | `01_Titik_Sampel_Dalam_TNGL.geojson`, `02_Titik_Sampel_Permukiman_Buffer.geojson` |

### 2.2 Rincian Daftar File GeoJSON per Folder
* **Folder 01 (`01_Batas_Dan_Data_Pendukung` — 12 File):**
  1. `01_Batas_Kawasan_Inti_TNGL.geojson` *(catatan katalog: 0 fitur; gunakan batas penetapan KLHK atau kelas inti pada file zonasi `10`)*
  2. `02_Zona_Buffer_100km_Luar_TNGL.geojson` *(catatan katalog: 0 fitur; gunakan poligon selisih `03` dan kelas zonasi `10`)*
  3. `03_Batas_Total_Studi_100km.geojson` (1 fitur poligon, $14.066.340,11\text{ Ha}$)
  4. `04_Jaringan_Jalan_Utama.geojson` (70 fitur garis arteri utama)
  5. `06_Klasifikasi_Elevasi_DEM.geojson` (5 kelas elevasi NASADEM, $13.801.754,10\text{ Ha}$)
  6. `07_Klasifikasi_Kemiringan_Lereng.geojson` (5 kelas *slope*, $13.787.621,24\text{ Ha}$)
  7. `08_Klasifikasi_Jarak_Dari_Jalan.geojson` (5 kelas jarak koridor jalan, $14.066.172,39\text{ Ha}$)
  8. `09_Klasifikasi_Jarak_Dari_Fasilitas.geojson` (5 kelas jarak fasilitas/ibukota, $14.066.172,38\text{ Ha}$)
  9. `10_Klasifikasi_Zonasi_Jarak_TNGL.geojson` (5 kelas zonasi jarak dari inti TNGL, $14.066.172,38\text{ Ha}$)
  10. `11_Klasifikasi_Cahaya_Malam_VIIRS_2019.geojson` (5 kelas VIIRS 2019)
  11. `11_Klasifikasi_Cahaya_Malam_VIIRS_2021.geojson` (5 kelas VIIRS 2021)
  12. `11_Klasifikasi_Cahaya_Malam_VIIRS_2025.geojson` (5 kelas VIIRS 2025)

* **Folder 02 (`02_Tutupan_Hutan_Dan_Permukiman` — 7 File):**
  1. `01_Status_Tutupan_Hutan_2019.geojson` (3 kelas, $14.066.408,31\text{ Ha}$)
  2. `01_Status_Tutupan_Hutan_2021.geojson` (3 kelas, $14.066.408,31\text{ Ha}$)
  3. `01_Status_Tutupan_Hutan_2025.geojson` (3 kelas, $14.066.408,31\text{ Ha}$)
  4. `02_Dinamika_Perubahan_Hutan_2019_2025.geojson` (3 kelas dinamika: tetap, hilang, regenerasi; $2.710.126,84\text{ Ha}$)
  5. `03_Zona_Permukiman_Buffer_2019.geojson` ($10.897.808,03\text{ Ha}$)
  6. `03_Zona_Permukiman_Buffer_2021.geojson` ($10.907.270,88\text{ Ha}$)
  7. `03_Zona_Permukiman_Buffer_2025.geojson` ($10.928.396,38\text{ Ha}$)

* **Folder 03, 04, dan 05 (`03_Parameter_2019`, `04_Parameter_2021`, `05_Parameter_2025` — Total 43 File):**
  Masing-masing tahun memuat **14 parameter identik**:
  `01_Cadangan_Karbon` (2 kelas), `02_Biomassa_AGB` (2 kelas), `03_Suhu_Permukaan_LST` (5 kelas), `04_Pulau_Bahang_UHI` (5 kelas), `05_Stres_Termal_UTFVI` (6 kelas), `06_Vegetasi_NDVI` (5 kelas), `07_Vegetasi_EVI` (5 kelas), `08_Vegetasi_SAVI` (4 kelas), `09_Kelembapan_Kanopi_NDMI` (5 kelas), `10_Indeks_Air_NDWI` (4 kelas), `11_Air_Permukaan_MNDWI` (4 kelas), `12_Kawasan_Terbangun_NDBI` (3–4 kelas), `13_Tanah_Terbuka_BSI` (4 kelas), dan `14_Radar_Kanopi_SAR_VH` (4 kelas). Khusus **Folder 05 (2025)** memiliki tambahan file ke-15: `15_Laju_Carbon_Rate_2019_2025.geojson` (5 kelas laju karbon $\text{Ton/Ha/Tahun}$).

* **Folder 06 (`06_Delta_Perubahan_2019_2025` — 9 File):**
  `01_Delta_Carbon_Stock_2025_vs_2019.geojson`, `02_Delta_Suhu_LST_2025_vs_2019.geojson`, `03_Delta_UHI_2025_vs_2019.geojson`, `04_Delta_UTFVI_2025_vs_2019.geojson`, `05_Delta_Vegetasi_NDVI_2025_vs_2019.geojson`, `06_Delta_EVI_2025_vs_2019.geojson`, `07_Delta_Kelembapan_NDMI_2025_vs_2019.geojson`, `08_Delta_Terbangun_NDBI_2025_vs_2019.geojson`, dan `09_Delta_Tanah_Terbuka_BSI_2025_vs_2019.geojson`.

* **Folder 07 (`07_Titik_Sampel_Dan_Ringkasan` — 2 File):**
  `01_Titik_Sampel_Dalam_TNGL.geojson` (298 titik sampel) dan `02_Titik_Sampel_Permukiman_Buffer.geojson` (276 titik sampel).

---

## 3. Spesifikasi Standar Desain Layout Kartografis (Rasio 4:5)

Seluruh **7 desain layout folder** (dan panel *time-series*) dirancang dengan standar kartografi tematik yang konsisten untuk format publikasi vertikal/potret:

* **Dimensi & Rasio Aspek:** **4:5 Potret** (`2160 x 2700 px` pada `300 DPI` untuk cetak/poster digital; `1080 x 1350 px` untuk web/StoryMap).
* **Struktur Grid Tata Letak:**
  1. **Header Gelap Kontras Tinggi (`#123524` Hijau Hutan TNGL + Garis Aksen Emas `#C69214`):** Memuat tag nomor seri (`FOLDER 01 / 07` s.d. `07 / 07`), judul peta tematik utama (teks putih tebal), dan subjudul parameter/periode.
  2. **Kanvas Peta Utama (`Main Map Frame`, $\pm 62\%$ tinggi kanvas):** Dilengkapi *graticule* koordinat geografis (`95.5°BT` – `99.5°BT`, `2.0°LU` – `5.0°LU`), simbol arah utara (`U`), batang skala (*scale bar* `0 – 50 – 100 km`), kotak legenda tematik di kiri bawah, dan **Peta Inset Pulau Sumatra** di kanan bawah.
  3. **Panel Kartu Metrik 3-Kolom (`KPI Cards`):** Menampilkan 3 angka statistik kunci dari folder dan laporan evaluasi.
  4. **Kotak Catatan Metodologis / Temuan Kritis:** Sorotan singkat 2 baris berbasis evaluasi laporan (seperti *confounder* elevasi, validasi spasial RF, atau pemisahan deforestasi).
  5. **Footer Atribusi:** Keterangan sumber data di kiri dan nama penyusun tunggal **`Harun Al Rasyid`** di kanan (tanpa afiliasi/identitas tambahan).

---

## 4. Blueprint Detail 7 Desain Layout per Folder (Opsi B: Peta Tematik Prioritas)

### 4.1 Desain 01 — `01_Desain_Batas_Dan_Data_Pendukung.png`
* **Folder Sumber:** `01_Batas_Dan_Data_Pendukung` (12 File GeoJSON)
* **Judul Peta:** *Kerangka Spasial, Topografi & Aksesibilitas Studi TNGL*
* **Layer Prioritas yang Ditampilkan:**
  * `06_Klasifikasi_Elevasi_DEM.geojson` (Gradasi hipsometrik: dataran rendah hijau `#A9C68D` $\rightarrow$ pegunungan tinggi cokelat `#6E472B`).
  * `10_Klasifikasi_Zonasi_Jarak_TNGL.geojson` & `03_Batas_Total_Studi_100km.geojson` (Garis putus-putus biru tua `#1D3557` untuk batas studi 100 km dan garis solid `#123524` untuk kawasan inti TNGL $\pm 830.269\text{ Ha}$).
  * `04_Jaringan_Jalan_Utama.geojson` (70 segmen garis arteri warna merah bata `#B22222`).
* **3 Kartu Metrik Bawah:** Total File Folder (`12 GeoJSON`), Luas Kawasan Inti TNGL (`830.269 Ha`), Batas Studi Buffer 100 km (`14,07 Jt Ha`).
* **Catatan Kritis:** Menyoroti posisi kawasan inti TNGL pada dataran tinggi pegunungan (*lapse rate* $\pm 6,5^\circ\text{C/km}$) sehingga kontrol variabel elevasi/lereng sangat krusial.

### 4.2 Desain 02 — `02_Desain_Tutupan_Hutan_Dan_Permukiman.png`
* **Folder Sumber:** `02_Tutupan_Hutan_Dan_Permukiman` (7 File GeoJSON)
* **Judul Peta:** *Dinamika Tutupan Hutan & Tekanan Permukiman (2019–2025)*
* **Layer Prioritas yang Ditampilkan:**
  * `01_Status_Tutupan_Hutan_2025.geojson` (Tutupan hutan terjaga warna hijau tua `#1E6B38`).
  * `03_Zona_Permukiman_Buffer_2025.geojson` (Zona permukiman & budidaya penyangga warna krem `#E5D9C3`).
  * `02_Dinamika_Perubahan_Hutan_2019_2025.geojson` (Area kehilangan tutupan hutan / deforestasi warna merah menyala `#D62828`).
* **3 Kartu Metrik Bawah:** Kehilangan Hutan Total (`31.745,9 Ha` atau $\pm 4.500\text{–}5.300\text{ Ha/thn}$), Permukiman Buffer 2025 (`10,93 Jt Ha`, naik $+30.588\text{ Ha}$ sejak 2019), Rasio Deforestasi/TNGL (`3,8%` batas atas teoretis).
* **Catatan Kritis:** Perlunya pemisahan spasial kehilangan hutan di dalam vs. di luar batas TNGL sebagai bukti langsung efektivitas perlindungan kawasan.

### 4.3 Desain 03 — `03_Desain_Parameter_2019.png`
* **Folder Sumber:** `03_Parameter_2019` (14 File GeoJSON)
* **Judul Peta:** *Rona Awal (Baseline) Suhu Permukaan & Cadangan Karbon 2019*
* **Layer Prioritas yang Ditampilkan:**
  * `03_Suhu_Permukaan_LST_2019.geojson` (Spektrum warna *RdYlBu_r* dari $20^\circ\text{C}$ biru sejuk di inti TNGL hingga $>30^\circ\text{C}$ merah hangat di dataran luar).
  * `01_Cadangan_Karbon_2019.geojson` (Kontur kawasan inti stok karbon tinggi).
* **3 Kartu Metrik Bawah:** Total Layer Tahun 2019 (`14 GeoJSON`), Rerata LST Dalam TNGL (`22,61 °C`, lebih sejuk $5,29^\circ\text{C}$ dari luar *buffer*), Cadangan Karbon Inti (`64,48 Ton/Ha` vs. `57,10 Ton/Ha` di luar *buffer*).
* **Catatan Kritis:** Menetapkan rona awal multi-sensor (Landsat 8, Sentinel-2, Sentinel-1 SAR VH) pada titik waktu $T_0$ (2019).

### 4.4 Desain 04 — `04_Desain_Parameter_2021.png`
* **Folder Sumber:** `04_Parameter_2021` (14 File GeoJSON)
* **Judul Peta:** *Evaluasi Tengah Periode: Kerapatan Vegetasi (NDVI) & Kanopi 2021*
* **Layer Prioritas yang Ditampilkan:**
  * `06_Vegetasi_NDVI_2021.geojson` (Spektrum *YlGn* dari $0,25$ hingga $0,92$, memperlihatkan kepadatan kanopi tertinggi di inti TNGL).
  * `09_Kelembapan_Kanopi_NDMI_2021.geojson` & `14_Radar_Kanopi_SAR_VH_2021.geojson` (Konteks kelembapan dan struktur kanopi penembus awan).
* **3 Kartu Metrik Bawah:** Total Layer Tahun 2021 (`14 GeoJSON`), Bobot Fitur NDVI pada Random Forest (`37,86%` / *importance* $0,3786$), Sensor Penembus Awan (`Sentinel-1 VH`).
* **Catatan Kritis:** Menjelaskan peran krusial radar Sentinel-1 SAR VH dalam mengatasi tutupan awan persisten di pegunungan Sumatra bagian utara.

### 4.5 Desain 05 — `05_Desain_Parameter_2025.png`
* **Folder Sumber:** `05_Parameter_2025` (15 File GeoJSON)
* **Judul Peta:** *Kondisi Terkini 2025: Cadangan Karbon & Laju Carbon Rate*
* **Layer Prioritas yang Ditampilkan:**
  * `01_Cadangan_Karbon_2025.geojson` & `15_Laju_Carbon_Rate_2019_2025.geojson` (Gradasi hijau zamrud menunjukkan akumulasi dan sekuestrasi karbon aktif pada kawasan inti TNGL).
* **3 Kartu Metrik Bawah:** Total Layer Tahun 2025 (`15 GeoJSON`, termasuk `Carbon Rate`), Akurasi Random Forest (`R² = 0,9994`; $\text{RMSE} = 1,59$, $\text{MAE} = 0,52\text{ Ton/Ha}$), Indeks Terbangun NDBI (`-0,208 vs -0,181`).
* **Catatan Kritis:** Rekomendasi penerapan *spatial block cross-validation* dan validasi plot GEDI/lapangan untuk menyingkirkan potensi autokorelasi spasial pada model RF.

### 4.6 Desain 06 — `06_Desain_Delta_Perubahan_2019_2025.png`
* **Folder Sumber:** `06_Delta_Perubahan_2019_2025` (9 File GeoJSON)
* **Judul Peta:** *Dinamika Spasial (Delta $\Delta$) Karbon & Suhu Permukaan 2019–2025*
* **Layer Prioritas yang Ditampilkan:**
  * `01_Delta_Carbon_Stock_2025_vs_2019.geojson` (Palet *diverging* cokelat-merah `#C2410C` untuk defisit karbon dan hijau-toska `#0F766E` untuk surplus karbon).
  * `02_Delta_Suhu_LST_2025_vs_2019.geojson` (Kontras zona pendinginan vs. pemanasan bersih).
* **3 Kartu Metrik Bawah:** Surplus vs. Defisit Karbon (`48,6% vs 51,4%`, defisit neto $\pm 189.432\text{ Ha}$ dari $7,01\text{ Jt Ha}$), Pendinginan vs. Pemanasan (`56,9% vs 43,1%` dari $13,73\text{ Jt Ha}$), Total Layer Delta (`9 GeoJSON`).
* **Catatan Kritis:** Membuktikan bahwa peran "benteng" bertahan di kawasan inti TNGL, sedangkan bentang lahan luar mengalami defisit karbon dan pemanasan lokal.

### 4.7 Desain 07 — `07_Desain_Titik_Sampel_Dan_Ringkasan.png`
* **Folder Sumber:** `07_Titik_Sampel_Dan_Ringkasan` (2 File GeoJSON)
* **Judul Peta:** *Distribusi 574 Titik Sampel Validasi & Uji-$t$ Welch Komparatif*
* **Layer Prioritas yang Ditampilkan:**
  * `01_Titik_Sampel_Dalam_TNGL.geojson` (**298 titik** sampel hijau `#1B7A43` di dalam poligon inti TNGL).
  * `02_Titik_Sampel_Permukiman_Buffer.geojson` (**276 titik** sampel merah-jingga `#E04F33` tersebar pada zona penyangga luar hingga radius 100 km).
* **3 Kartu Metrik Bawah:** Selisih Karbon (`+7,38 Ton/Ha`, $p = 4,07 \times 10^{-29}$), Selisih Suhu LST (`-5,29 °C`, $p = 5,14 \times 10^{-70}$), Selisih NDBI & Model (`-0,0273 NDBI` | OLS $R^2 = 0,3871$ | LSTM 8 Fitur).
* **Catatan Kritis:** Seluruh indikator signifikan secara statistik; direkomendasikan *propensity score matching* untuk mengisolasi efek kausal murni perlindungan hutan.

---

## 5. Desain Visualisasi *Time-Series* Multi-Tahun (2019 $\rightarrow$ 2021 $\rightarrow$ 2025)

Sebagai pengganti video dinamis yang kompatibel untuk dokumen ilmiah, *StoryMap*, maupun media presentasi, disusun dua format visualisasi *time-series* berasio **4:5** dengan kredit **Harun Al Rasyid**:

1. **Panel Perbandingan Statis (`08_Panel_Time_Series_2019_2021_2025.png`):**
   * **Bagian Atas (3 Peta Berdampingan):** Menampilkan peta suhu permukaan (`LST °C`) dan perluasan poligon permukiman *buffer* secara berurutan pada **2019 (Baseline)** ($10,90\text{ Jt Ha}$), **2021 (Mid-Term)** ($10,91\text{ Jt Ha}$), dan **2025 (Terkini)** ($10,93\text{ Jt Ha}$).
   * **Bagian Bawah Kiri (Grafik Garis Tren Karbon):** Membandingkan stabilitas peningkatan stok karbon di dalam TNGL ($64,35 \rightarrow 64,46 \rightarrow 64,63\text{ Ton/Ha}$) terhadap penurunan bertahap di luar *buffer* ($57,65 \rightarrow 57,15 \rightarrow 56,50\text{ Ton/Ha}$).
   * **Bagian Bawah Kanan (Grafik Batang Neraca Spasial):** Membandingkan luasan Surplus Karbon ($3,41\text{ Jt Ha}$), Defisit Karbon ($3,60\text{ Jt Ha}$), Pendinginan ($7,81\text{ Jt Ha}$), dan Pemanasan ($5,92\text{ Jt Ha}$).
2. **Animasi Spasial Multi-Frame (`09_Animasi_Time_Series_TNGL_2019_2025.gif`):**
   * Animasi berulang (*looping*) 3 *frame* utama (**2019 $\rightarrow$ 2021 $\rightarrow$ 2025**, durasi $1,4\text{ detik/frame}$) yang memperlihatkan perluasan kantong pemanasan permukaan di koridor luar TNGL serta bilah progres waktu (*timeline slider*) di bagian bawah peta.

---

## 6. Lokasi Penyimpanan Google Drive & Panduan Reproduksi

Seluruh file luaran hasil eksekusi (7 desain PNG per folder, 1 panel PNG *time-series*, 1 animasi GIF *time-series*, dan dokumentasi Markdown ini) diorganisasikan pada subfolder baru di dalam direktori induk **`Geojson lomba`**:

* **Folder Induk:** `Geojson lomba` (`1cShz78J7EnXJ8tngWHnU2W7dzcO7uuPc`)
* **Subfolder Output Desain:** `08_Output_Desain_Layout_Dan_TimeSeries`
  * `01_Desain_Batas_Dan_Data_Pendukung.png`
  * `02_Desain_Tutupan_Hutan_Dan_Permukiman.png`
  * `03_Desain_Parameter_2019.png`
  * `04_Desain_Parameter_2021.png`
  * `05_Desain_Parameter_2025.png`
  * `06_Desain_Delta_Perubahan_2019_2025.png`
  * `07_Desain_Titik_Sampel_Dan_Ringkasan.png`
  * `08_Panel_Time_Series_2019_2021_2025.png`
  * `09_Animasi_Time_Series_TNGL_2019_2025.gif`
  * `Dokumentasi_Desain_Kartografis_dan_Sintesis_TNGL_2019_2025.md`
```eof

File Markdown **`Dokumentasi_Desain_Kartografis_dan_Sintesis_TNGL_2019_2025.md`** telah selesai dibuat dengan mencantumkan nama penyusun **Harun Al Rasyid**, mencakup sintesis lengkap laporan evaluasi TNGL (2019–2025), inventaris 71 file GeoJSON pada 7 folder, spesifikasi layout rasio **4:5** untuk setiap folder, serta rincian visualisasi *time-series* 2019–2021–2025. Anda dapat langsung mengunduh atau menyalin isi file tersebut dari panel dokumen di samping.
