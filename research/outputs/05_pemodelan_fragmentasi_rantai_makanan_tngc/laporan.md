# Analisis Fragmentasi Rantai Makanan Berbasis Gilda Trofik, Penginderaan Jauh Multi-Waktu, dan Pemodelan Spasial di Taman Nasional Gunung Ciremai (TNGC) Periode 2015–2025

---

**Jenis Dokumen:** Naskah Akademik Lengkap (Laporan Ilmiah)  
**Wilayah Kajian:** Taman Nasional Gunung Ciremai (TNGC) beserta Zona Penyangga (*Buffer*) 5 km  
**Periode Pengamatan:** 2015–2025  
**Resolusi Spasial Kerja:** 30 m  
**Lingkungan Komputasi:** Google Earth Engine (GEE) & Google Colab (`/content/drive/MyDrive/TNGC_rantai`)

---

## Abstrak

Penelitian ini mengkaji potensi fragmentasi rantai makanan berbasis gilda trofik (*trophic guild*), dinamika tutupan lahan multi-waktu, variabilitas iklim empat musim, serta kesesuaian habitat spasial di Taman Nasional Gunung Ciremai (TNGC) selama periode 2015–2025 pada resolusi spasial 30 m dengan zona penyangga (*buffer*) 5 km. Integrasi dilakukan melalui alur kerja *cloud computing* Google Earth Engine (GEE) dan Google Colab menggunakan data batas zonasi Balai TNGC (kolom `layer`), jaringan hidrografi dan jalan dari Badan Informasi Geospasial (BIG, kolom `REMARK`), model elevasi digital nasional (DEMNAS), tutupan lahan tahunan *Dynamic World*, seri iklim empat musim (CHIRPS, ERA5-Land, dan indeks NDMI), serta data kehadiran satwa *Global Biodiversity Information Facility* (GBIF) untuk 15 spesies target (8 mangsa, 7 predator). Setelah penyaringan koordinat dan ketidakpastian lokasi (`uncertainty <= 1000 m`), seluruh data spesies mangsa primata dan mamalia terestrial tersisih, menyisakan 5 titik bersih mangsa (*Psilopogon javensis*) dan 40 titik bersih kumulatif lintas spesies predator raptor (31 titik gabungan bersih pada level gilda, 28 titik setelah *spatial thinning* 500 m, dan 27 titik valid ekstraksi pada validasi silang spasial). Uji multikolinearitas (*Variance Inflation Factor*, VIF < 10) meloloskan enam variabel prediktor (`slope`, `elevation`, `delta_ndmi`, `ndmi_kering`, `twi`, `aspect`), sedangkan tujuh variabel jarak fitur BIG menghasilkan VIF `NaN` dan dikecualikan. Tren Mann-Kendall *Dynamic World* menunjukkan peningkatan signifikan pada `Lahan_Terbangun` ($p = 0{,}0051$; Sen's Slope = 536,08 ha/thn; $\tau = 0{,}6727$) serta kecenderungan peningkatan marginal pada `Pohon_Hutan` ($p = 0{,}0617$; Sen's Slope = 691,58 ha/thn; $\tau = 0{,}4545$). Pada data iklim, hanya musim Hujan yang memperlihatkan variabilitas tren terukur (CHIRPS: -38,0975 mm/thn; $p = 0{,}0868$), sementara musim Peralihan 1, Kemarau, dan Peralihan 2 seluruhnya bernilai konstan ($p = 1{,}0000$; Sen's Slope = 0,0000) yang turut menyebabkan seluruh korelasi iklim kemarau terhadap luas hutan bernilai `NaN`. Validasi silang blok spasial (*Spatial Block Cross-Validation* 4 kuadran) untuk model predator menghasilkan daya pembeda rendah ($\text{AUC}_{\text{SpatialCV}} = 0{,}5368$; $\text{TSS}_{\text{SpatialCV}} = -0{,}0069$) dengan distribusi kontribusi prediktor yang relatif seragam (14,46%–18,45%). Tumpang susun relung spasial (Schoener's *D* dan Warren's *I*) tidak dapat dihitung (`nan`) akibat keterbatasan data dan pemodelan mangsa. Di dalam kawasan TNGC teridentifikasi *Dry-Season Refugia* seluas 7.377,07 ha, habitat utuh kode `111` (P+M+Pr) seluas 7.461,87 ha, area defisit predator kode `110` (P+M) seluas 5.180,85 ha, non-hutan kode `0` seluas 311,06 ha, serta nilai 0,00 ha untuk kode `101` (Defisit Mangsa) dan `100` (*Empty Forest*). Defisit predator melampaui habitat utuh hanya pada kelas elevasi terendah (0–500 m: 328,56 ha berbanding 139,99 ha). Hasil ini menegaskan pentingnya verifikasi lapangan mandiri (kamera jebak, transek primata, survei bioakustik), audit teknis pipeline ekstraksi variabel jarak dan iklim musiman, serta perlindungan terpadu terhadap *Dry-Season Refugia* dan koridor di elevasi rendah maupun zona penyangga.

**Kata kunci:** *fragmentasi trofik*, *Taman Nasional Gunung Ciremai*, *gilda trofik*, *Dry-Season Refugia*, *Dynamic World*, *Spatial Block CV*, *penginderaan jauh multi-waktu*, *GBIF*.

---

## 1. METODOLOGI

### 1.1 Desain Penelitian dan Lingkungan Komputasi Replikabel

Penelitian ini dirancang menggunakan arsitektur pemrosesan geospasial hibrida berbasis *cloud computing* dan analitik spasial lokal-awan yang dapat direplikasi secara penuh:

1. **Google Earth Engine (GEE):** digunakan untuk akuisisi, pemotongan spasial (*clipping*), komposit musiman, perhitungan indeks spektral kelembapan kanopi (*Normalized Difference Moisture Index*, NDMI), penyusunan kelas tutupan lahan tahunan dari *Dynamic World*, agregasi curah hujan CHIRPS dan suhu permukaan ERA5-Land, serta ekspor raster prediktor ke Google Drive pada resolusi seragam 30 m.
2. **Google Colab & Google Drive:** seluruh lapisan vektor, raster perantara, tabel statistik, keluaran model *Species Distribution Modeling* (SDM), dan ringkasan zonasi dikelola dalam direktori kerja terpusat `/content/drive/MyDrive/TNGC_rantai`. Komputasi tabular, penyaringan titik kehadiran GBIF, *spatial thinning*, uji multikolinearitas (VIF), uji tren non-parametrik (Mann-Kendall dan Sen's Slope), pemodelan SDM berbasis *Spatial Block Cross-Validation*, perhitungan metrik tumpang susun relung spasial, serta klasifikasi fragmentasi rantai makanan dijalankan secara terprogram pada lingkungan Python di Google Colab.

### 1.2 Area Studi (*Area of Interest*/AOI) dan Data Dasar Vektor

Area studi (*Area of Interest*, AOI) didefinisikan dari poligon resmi batas Taman Nasional Gunung Ciremai (TNGC) **tanpa penyederhanaan geometri** (tanpa *simplify*) untuk mempertahankan integritas topologi batas kawasan hutan dan tepian zona secara presisi. Selanjutnya, AOI diperluas dengan **penyangga (*buffer*) sejauh 5 km** dari batas TNGC guna menangkap tekanan antropogenik eksternal, ekspansi permukiman/lahan terbangun, serta konektivitas lanskap sekitar kawasan konservasi.

Data topografi DEMNAS (*Digital Elevation Model Nasional*) ikut dipotong pada cakupan AOI + *buffer* 5 km **tanpa penambahan *buffer* ekstra**, sehingga seluruh turunan geomorfometri (elevasi, kelerengan/`slope`, arah lereng/`aspect`, dan indeks kebasahan topografis/`twi`) memiliki jejak piksel dan batas tepi (*edge*) yang selaras pada resolusi kerja 30 m.

Data zonasi internal TNGC bersumber dari poligon Balai TNGC (BTNGC) dengan atribut pengenal zona pada kolom `layer`. Secara keseluruhan, kawasan zonasi BTNGC mencakup enam kategori dengan total luas terhitung sebesar 14.892,23 ha, yang dirinci pada Tabel 1.

**Tabel 1. Struktur dan Luas Zonasi Taman Nasional Gunung Ciremai (BTNGC)**

| Zona (kolom `layer`) | Luas (ha) | Persentase (%) |
|---|---:|---:|
| Zona Inti | 6.006,54 | 40,33 |
| Zona Rehabilitasi | 3.932,12 | 26,40 |
| Zona Rimba | 3.707,03 | 24,89 |
| Zona Pemanfaatan | 1.198,12 | 8,05 |
| Zona Khusus | 39,77 | 0,27 |
| Religi, Budaya dan Sejarah | 8,65 | 0,06 |
| **Total (hasil penjumlahan)** | **14.892,23** | **100,00** |

Data infrastruktur antropogenik dan jaringan hidrografi diperoleh dari peta dasar Badan Informasi Geospasial (BIG) dengan klasifikasi tipe fitur berdasarkan kolom atribut `REMARK`:

* **Sungai BIG (2 kelas `REMARK`, total 3.268 fitur):**
  * `Alur Sungai`: 2.800 fitur
  * `Sungai Satu Garis`: 468 fitur
* **Jalan BIG (5 kelas `REMARK`, total 7.878 fitur):**
  * `Jalan Arteri`: 103 fitur
  * `Jalan Kolektor`: 88 fitur
  * `Jalan Lokal`: 1.375 fitur
  * `Jalan Lain`: 5.936 fitur
  * `Jalan Setapak`: 376 fitur

Pemisahan berdasarkan kolom `REMARK` dirancang agar model mampu membedakan efek fragmentasi linier berintensitas tinggi (jalan arteri, kolektor, lokal, dan jalan lain) terhadap akses jalur ringan berlebar sempit (jalan setapak), serta membedakan fungsi ekologis alur drainase intermiten/kecil (`Alur Sungai`) terhadap koridor sungai utama/permanen (`Sungai Satu Garis`).

### 1.3 Segmentasi Temporal Empat Musim, Tutupan Lahan, dan Iklim (2015–2025)

Periode observasi mencakup 11 tahun kalender (2015–2025) yang dibagi ke dalam empat musim klimatologis standar Indonesia:

1. **Musim Hujan:** Desember–Januari–Februari (Des–Jan–Feb)
2. **Musim Peralihan 1:** Maret–April–Mei (Mar–Apr–Mei)
3. **Musim Kemarau:** Juni–Juli–Agustus (Jun–Jul–Agu)
4. **Musim Peralihan 2:** September–Oktober–November (Sep–Okt–Nov)

Variabel tutupan lahan dan iklim diekstraksi pada resolusi kerja 30 m melalui GEE:

* **Tutupan Lahan Tahunan (*Dynamic World*):** ekstraksi komposit tahunan 2015–2025 untuk lima kelas utama yang dikaji tren luasannya: `Pohon_Hutan`, `Semak_Belukar`, `Pertanian`, `Lahan_Terbangun`, dan `Lahan_Terbuka`.
* **Curah Hujan (CHIRPS):** seri presipitasi musiman (`CHIRPS_mm`) untuk mendeteksi anomali dan tren pasokan air atmosferik pada masing-masing musim.
* **Suhu Udara (ERA5-Land):** seri suhu musiman (`Suhu_C`) untuk menangkap dinamika stres termal pada kawasan pegunungan.
* **Kelembapan Kanopi (NDMI):** indeks perbedaan ternormalisasi kelembapan (*Normalized Difference Moisture Index*) yang dihitung musiman untuk merepresentasikan kadar air tajuk vegetasi dan menurunkan prediktor musiman kering (`ndmi_kering`) serta selisih kelembapan antar-musim (`delta_ndmi`).

### 1.4 Akuisisi Data Kehadiran Satwa (GBIF 2015–2025), Gilda Trofik, dan *Spatial Thinning*

Data kehadiran spesies (*occurrence records*) diunduh secara penuh (*full dataset*) dari *Global Biodiversity Information Facility* (GBIF) untuk rentang tahun 2015–2025 pada cakupan AOI. Sebanyak 15 spesies fauna indikator dikelompokkan ke dalam dua gilda trofik utama (`mangsa` dan `predator`) serta sub-gilda fungsional masing-masing:

* **Gilda Mangsa (8 spesies):**
  * `primata_arboreal`: *Presbytis comata*, *Trachypithecus auratus*
  * `primata_tepi`: *Macaca fascicularis*
  * `mamalia_terestrial`: *Muntiacus muntjak*
  * `mamalia_arboreal`: *Ratufa bicolor*
  * `mamalia_kecil`: *Tupaia javanica*
  * `burung_frugivora`: *Psilopogon javensis*, *Anthracoceros albirostris*
* **Gilda Predator (7 spesies):**
  * `karnivora_puncak`: *Panthera pardus melas*
  * `mesokarnivora`: *Prionailurus bengalensis*, *Paradoxurus hermaphroditus*
  * `raptor_hutan`: *Nisaetus bartelsi*
  * `raptor`: *Nisaetus cirrhatus*, *Spilornis cheela*, *Falco moluccensis*

Alur pembersihan dan penyiapan titik kehadiran mengikuti tahapan berurutan berikut:

1. **Penyaringan Kualitas Spasial:** seleksi rekaman dengan koordinat geografis valid di dalam AOI dan pembatasan galat ketidakpastian posisi (*coordinate uncertainty*) $\le 1.000\text{ m}$ guna menekan risiko salah ekstraksi piksel lingkungan.
2. **Penggabungan Level Gilda (*Guild Pooling*):** penggabungan titik bersih seluruh spesies dalam masing-masing gilda (`mangsa` maupun `predator`) dengan deduplikasi titik gabungan pada tingkat gilda agar setiap lokasi tidak terhitung ganda saat dua spesies berbeda teramati di koordinat yang sama.
3. ***Spatial Thinning* 500 m:** penjarangan spasial pada tingkat gilda dengan radius jarak minimum 500 m antar-titik kehadiran guna mereduksi autokorelasi spasial (*spatial autocorrelation*) dan bias usaha pengamatan (*sampling bias*) di sekitar jalur pendakian atau pos pengamatan populer.

### 1.5 Uji Multikolinearitas (VIF), Uji Tren Temporal, dan Korelasi Iklim Kemarau

Seleksi awal kandidat variabel prediktor lingkungan melibatkan 13 lapisan raster (6 variabel topografi/kelembapan kanopi dan 7 variabel jarak Euclidean terhadap fitur sungai dan jalan BIG). Evaluasi multikolinearitas dilakukan dengan menghitung *Variance Inflation Factor* (VIF):

$$\text{VIF}_j = \frac{1}{1 - R_j^2}$$

dengan $R_j^2$ merupakan koefisien determinasi dari regresi variabel prediktor ke-$j$ terhadap seluruh prediktor lainnya. Ambang batas toleransi ditetapkan pada **$\text{VIF} < 10$**. Seluruh variabel dengan nilai VIF $\ge 10$ atau gagal menghasilkan angka valid (`NaN`) dikeluarkan sebelum pemodelan.

Analisis tren deret waktu periode 2015–2025 untuk luas kelas *Dynamic World* tahunan dan tiga variabel iklim di empat musim dilakukan menggunakan uji non-parametrik **Mann-Kendall** (statistik asosiasi monotonic Kendall's $\tau$ dan nilai *p*) serta **Sen's Slope** untuk mengestimasi laju perubahan tahunan yang tahan terhadap pencilan (*outlier*):

$$\text{Sen's Slope} = \text{median}\left(\frac{x_j - x_i}{j - i}\right), \quad \forall\, i < j$$

Selain itu, hubungan antara variabel iklim musim kemarau (`CHIRPS_mm`, `Suhu_C`, `NDMI`) dan luas tutupan hutan diuji secara paralel menggunakan tiga koefisien korelasi, yakni **Pearson $r$** (hubungan linier parametrik), **Spearman $\rho$** (hubungan monotonik berbasis peringkat), dan **Kendall $\tau$** (konkordansi pasangan peringkat).

### 1.6 Pemodelan SDM per Gilda, Validasi Silang Blok Spasial, dan Tumpang Susun Relung

Pemodelan distribusi spesies tingkat gilda (*Species Distribution Modeling*, SDM) dijalankan menggunakan enam variabel prediktor yang lolos seleksi VIF (`slope`, `elevation`, `delta_ndmi`, `ndmi_kering`, `twi`, `aspect`). Untuk mencegah inflasi kinerja akibat autokorelasi spasial antara data latih dan data uji, evaluasi model menerapkan **Spatial Block Cross-Validation (4 kuadran)**, yakni membagi wilayah kajian secara geografis menjadi empat kuadran blok spasial dan menguji prediksi setiap blok menggunakan model yang dilatih pada tiga blok lainnya.

Metrik kinerja model dievaluasi melalui:

* **$\text{AUC}_{\text{SpatialCV}}$** (*Area Under the Receiver Operating Characteristic Curve* lintas blok spasial): mengukur kemampuan diskriminasi model (0,50 = kinerja acak; mendekati 1,00 = diskriminasi sempurna).
* **$\text{TSS}_{\text{SpatialCV}}$** (*True Skill Statistic* lintas blok spasial): didefinisikan sebagai $\text{TSS} = \text{Sensitivitas} + \text{Spesifisitas} - 1$ (rentang $-1$ hingga $+1$, di mana $\le 0$ menunjukkan kinerja tidak lebih baik dari tebakan acak).

Kontribusi relatif tiap prediktor diekstraksi dalam bentuk persentase *Feature Importance* (%). Peta probabilitas kontinu selanjutnya dikonversi menjadi peta kesesuaian biner menggunakan **ambang batas 0,5** ($\ge 0{,}5$ dianggap sesuai/hadir; $< 0{,}5$ dianggap tidak sesuai/absen). Tumpang susun relung spasial (*spatial niche overlap*) antara gilda predator dan mangsa dirancang untuk diukur melalui indeks **Schoener's *D*** dan **Warren's *I*** pada permukaan probabilitas kesesuaian kedua gilda.

### 1.7 Identifikasi *Dry-Season Refugia*, Kode *Spatial Mismatch* Trofik, dan Analisis Zonasi

Kawasan ***Dry-Season Refugia*** di dalam batas TNGC didefinisikan secara spasial berdasarkan persistensi kelembapan vegetasi dan stabilitas kondisi habitat selama musim kemarau sebagai area penyangga mikroklimat bagi satwa selama periode defisit curah hujan.

Integrasi spasial antara kondisi tutupan hutan/habitat fisik (**P** = *Patch*/Hutan), ketersediaan mangsa (**M**), dan kesesuaian predator (**Pr**) dilakukan menggunakan skema kode biner tiga digit (*spatial mismatch* rantai makanan):

* **Kode `111` (Utuh: P+M+Pr):** area berhutan yang secara spasial mendukung komponen habitat fisik, gilda mangsa, dan gilda predator secara simultan.
* **Kode `110` (Defisit Predator: P+M):** area berhutan yang memiliki dukungan fisik dan komponen mangsa, tetapi gagal memenuhi ambang biner keberadaan/kesesuaian predator.
* **Kode `101` (Defisit Mangsa: P+Pr):** area berhutan dengan dukungan kesesuaian predator, namun mengalami defisit komponen mangsa.
* **Kode `100` (*Empty Forest*: P saja):** area tutupan hutan fisik yang secara model tidak mendukung baik gilda mangsa maupun gilda predator.
* **Kode `0` (Non-Hutan):** piksel non-hutan di dalam kawasan studi yang berada di luar skema tutupan hutan fungsional.

Luas kode fragmentasi rantai makanan dihitung secara keseluruhan di dalam batas TNGC, kemudian dipilah lebih lanjut berdasarkan: (1) **kelas elevasi interval 250 mdpl** (dengan agregasi ujung bawah 0–500 m dan puncak 2.250–3.100 m; total 9 kelas), serta (2) **zonasi pengelolaan BTNGC** (kolom `layer`).

---

## 2. HASIL

### 2.1 Ringkasan Data Kehadiran Satwa (GBIF 2015–2025) dan Penjarangan Spasial

Pencarian penuh basis data GBIF periode 2015–2025 menghasilkan total 110 titik mentah yang terdistribusi pada 7 dari 15 spesies target (8 spesies lainnya memiliki 0 titik mentah). Setelah penyaringan kualitas koordinat dan batas ketidakpastian lokasi (`uncertainty <= 1000 m`), seluruh catatan dari tiga spesies primata (*Presbytis comata*, *Trachypithecus auratus*, dan *Macaca fascicularis*) tersaring hingga 0 titik bersih. Pada gilda mangsa, hanya burung frugivora *Psilopogon javensis* yang menyisakan rekaman bersih (5 titik). Sebaliknya, pada gilda predator, empat spesies burung pemangsa (raptor) berhasil mempertahankan rekaman bersih, sedangkan seluruh spesies mamalia karnivora (*Panthera pardus melas*, *Prionailurus bengalensis*, dan *Paradoxurus hermaphroditus*) memiliki 0 catatan baik mentah maupun bersih (Tabel 2).

**Tabel 2. Rekapitulasi Titik Kehadiran GBIF per Spesies (2015–2025): Mentah vs Bersih**

| Spesies | Guild | Sub-Guild | Titik Mentah | Titik Bersih |
|---|---|---|---:|---:|
| *Presbytis comata* | mangsa | `primata_arboreal` | 5 | 0 |
| *Trachypithecus auratus* | mangsa | `primata_arboreal` | 4 | 0 |
| *Macaca fascicularis* | mangsa | `primata_tepi` | 19 | 0 |
| *Muntiacus muntjak* | mangsa | `mamalia_terestrial` | 0 | 0 |
| *Ratufa bicolor* | mangsa | `mamalia_arboreal` | 0 | 0 |
| *Tupaia javanica* | mangsa | `mamalia_kecil` | 0 | 0 |
| *Psilopogon javensis* | mangsa | `burung_frugivora` | 10 | 5 |
| *Anthracoceros albirostris* | mangsa | `burung_frugivora` | 0 | 0 |
| *Panthera pardus melas* | predator | `karnivora_puncak` | 0 | 0 |
| *Prionailurus bengalensis* | predator | `mesokarnivora` | 0 | 0 |
| *Paradoxurus hermaphroditus* | predator | `mesokarnivora` | 0 | 0 |
| *Nisaetus bartelsi* | predator | `raptor_hutan` | 24 | 7 |
| *Nisaetus cirrhatus* | predator | `raptor` | 8 | 7 |
| *Spilornis cheela* | predator | `raptor` | 36 | 22 |
| *Falco moluccensis* | predator | `raptor` | 4 | 4 |
| **Total Mangsa (hasil penjumlahan)** | **mangsa** | — | **38** | **5** |
| **Total Predator (hasil penjumlahan)** | **predator** | — | **72** | **40** |

Pada tahap penggabungan tingkat gilda dan *spatial thinning* 500 m, jumlah titik bersih yang masuk ke analisis dirangkum pada Tabel 3. Perlu dicatat secara transparan bahwa penjumlahan titik bersih lintas spesies predator pada Tabel 2 sebesar **40 titik**, sedangkan nilai `Total_Gabungan_Bersih` gilda predator pada Tabel 3 tercatat **31 titik** (berkurang 9 titik, konsisten dengan potensi deduplikasi koordinat tumpang tindih antarspesies raptor pada lokasi pengamatan yang sama atau penyaringan ulang batas piksel raster). Setelah *spatial thinning* 500 m, tersisa **28 titik** predator dan **5 titik** mangsa.

**Tabel 3. Ringkasan Titik Kehadiran Gabungan Gilda Trofik dan Pasca-*Spatial Thinning* 500 m**

| Guild | Total Gabungan Bersih | Setelah *Thinning* 500 m |
|---|---:|---:|
| `mangsa` | 5 | 5 |
| `predator` | 31 | 28 |

### 2.2 Uji Multikolinearitas (VIF) dan Korelasi Iklim Kemarau vs Luas Hutan

Pengujian VIF terhadap 13 kandidat variabel lingkungan memisahkan secara tegas antara kelompok prediktor topografi–kelembapan kanopi dan kelompok variabel jarak fitur BIG (Tabel 4). Enam variabel lolos ambang batas VIF < 10 dengan rentang sangat rendah (1,01 hingga 1,84), sedangkan ketujuh variabel jarak sungai dan jalan BIG seluruhnya menghasilkan nilai `NaN` sehingga diberi status `MULTIKOLINEARITAS (>=10)` oleh algoritma filter otomatis dan dikeluarkan dari pemodelan.

**Tabel 4. Hasil Uji Multikolinearitas (*Variance Inflation Factor*, VIF) Kandidat Variabel Prediktor**

| Variabel | VIF | Status |
|---|---:|---|
| `slope` | 1,84 | AMAN (<10) |
| `elevation` | 1,52 | AMAN (<10) |
| `delta_ndmi` | 1,47 | AMAN (<10) |
| `ndmi_kering` | 1,44 | AMAN (<10) |
| `twi` | 1,33 | AMAN (<10) |
| `aspect` | 1,01 | AMAN (<10) |
| `dist_alur_sungai` | `NaN` | MULTIKOLINEARITAS (>=10) |
| `dist_jalan_arteri` | `NaN` | MULTIKOLINEARITAS (>=10) |
| `dist_jalan_kolektor` | `NaN` | MULTIKOLINEARITAS (>=10) |
| `dist_jalan_lain` | `NaN` | MULTIKOLINEARITAS (>=10) |
| `dist_jalan_setapak` | `NaN` | MULTIKOLINEARITAS (>=10) |
| `dist_sungai_satu_garis` | `NaN` | MULTIKOLINEARITAS (>=10) |
| `dist_jalan_lokal` | `NaN` | MULTIKOLINEARITAS (>=10) |

Pada analisis korelasi antara iklim musim kemarau (`CHIRPS_mm`, `Suhu_C`, dan `NDMI`) dengan luas hutan tahunan, seluruh koefisien statistik dan nilai probabilitasnya bernilai `NaN` (Tabel 5).

**Tabel 5. Korelasi Variabel Iklim Musim Kemarau terhadap Luas Hutan**

| Variabel | Pearson *r* | *p* (Pearson) | Spearman $\rho$ | *p* (Spearman) | Kendall $\tau$ | *p* (Kendall) |
|---|---:|---:|---:|---:|---:|---:|
| `CHIRPS_mm` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` |
| `Suhu_C` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` |
| `NDMI` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` | `NaN` |

### 2.3 Tren Temporal Tutupan Lahan (*Dynamic World*) dan Iklim Empat Musim (2015–2025)

Uji Mann-Kendall dan Sen's Slope pada deret waktu tahunan *Dynamic World* (2015–2025) menunjukkan hanya satu kelas yang mengalami tren signifikan secara statistik pada $\alpha = 0{,}05$, yakni **`Lahan_Terbangun`** yang meningkat tajam ($p = 0{,}0051$; Sen's Slope = 536,08 ha/thn; $\tau = 0{,}6727$). Kelas **`Pohon_Hutan`** memperlihatkan kecenderungan naik yang cukup besar secara besaran laju (691,58 ha/thn; $\tau = 0{,}4545$), namun tidak signifikan pada taraf $\alpha = 0{,}05$ ($p = 0{,}0617$, marginal pada $\alpha = 0{,}10$). Tiga kelas lainnya (`Semak_Belukar`, `Pertanian`, dan `Lahan_Terbuka`) tidak menunjukkan tren yang berarti (Tabel 6). Perlu diperhatikan bahwa besarnya angka laju tahunan ratusan hektar per tahun mencerminkan dinamika pada keseluruhan cakupan AOI yang meliputi **TNGC beserta *buffer* 5 km**, bukan semata di dalam batas kawasan konservasi.

**Tabel 6. Uji Tren Mann-Kendall dan Sen's Slope Kelas *Dynamic World* Tahunan (2015–2025)**

| Kelas Tutupan Lahan | Trend | *p*-value | Sen's Slope (ha/thn) | Kendall's $\tau$ |
|---|---|---:|---:|---:|
| `Pohon_Hutan` | `no trend` | 0,0617 | 691,58 | 0,4545 |
| `Semak_Belukar` | `no trend` | 1,0000 | -1,47 | -0,0182 |
| `Pertanian` | `no trend` | 1,0000 | -8,98 | -0,0182 |
| `Lahan_Terbangun` | `increasing` | 0,0051 | 536,08 | 0,6727 |
| `Lahan_Terbuka` | `no trend` | 0,5334 | 2,06 | 0,1636 |

Pada analisis iklim empat musim (Tabel 7), **tidak ada satu pun** kombinasi musim dan variabel yang menunjukkan tren signifikan pada $\alpha = 0{,}05$. Hanya **musim Hujan** yang memperlihatkan laju perubahan non-nol (`CHIRPS_mm`: -38,0975 mm/thn, $p = 0{,}0868$; `Suhu_C`: -0,0040 °C/thn, $p = 0{,}8763$; `NDMI`: -0,0011/thn, $p = 1{,}0000$). Sebaliknya, seluruh sembilan baris pada musim `Peralihan_1`, `Kemarau`, dan `Peralihan_2` mencatat nilai identik: `Trend = no trend`, `p_value = 1,0000`, dan `Sens_Slope_thn = 0,0000`.

**Tabel 7. Uji Tren Mann-Kendall dan Sen's Slope Iklim Empat Musim (CHIRPS, ERA5-Land, NDMI)**

| Musim | Variabel | Trend | *p*-value | Sen's Slope (/thn) |
|---|---|---|---:|---:|
| `Hujan` | `CHIRPS_mm` | `no trend` | 0,0868 | -38,0975 |
| `Hujan` | `Suhu_C` | `no trend` | 0,8763 | -0,0040 |
| `Hujan` | `NDMI` | `no trend` | 1,0000 | -0,0011 |
| `Peralihan_1` | `CHIRPS_mm` | `no trend` | 1,0000 | 0,0000 |
| `Peralihan_1` | `Suhu_C` | `no trend` | 1,0000 | 0,0000 |
| `Peralihan_1` | `NDMI` | `no trend` | 1,0000 | 0,0000 |
| `Kemarau` | `CHIRPS_mm` | `no trend` | 1,0000 | 0,0000 |
| `Kemarau` | `Suhu_C` | `no trend` | 1,0000 | 0,0000 |
| `Kemarau` | `NDMI` | `no trend` | 1,0000 | 0,0000 |
| `Peralihan_2` | `CHIRPS_mm` | `no trend` | 1,0000 | 0,0000 |
| `Peralihan_2` | `Suhu_C` | `no trend` | 1,0000 | 0,0000 |
| `Peralihan_2` | `NDMI` | `no trend` | 1,0000 | 0,0000 |

### 2.4 Hasil Pemodelan SDM per Gilda, Kontribusi Variabel, dan *Niche Overlap*

Hanya gilda **`predator`** yang berhasil melalui tahapan *Spatial Block Cross-Validation* 4 kuadran dengan **27 titik kehadiran efektif (`N_Presence`)** — berkurang 1 titik dibanding 28 titik pasca-*thinning* 500 m (Tabel 3), kemungkinan akibat nilai piksel kosong (*NoData*) pada salah satu lapisan raster prediktor. Gilda **`mangsa`** tidak menghasilkan baris validasi silang akibat keterbatasan ekstrem ukuran sampel ($n = 5$ titik hanya dari *Psilopogon javensis*).

Model predator mencatat kinerja prediksi spasial yang sangat lemah, dengan **$\text{AUC}_{\text{SpatialCV}} = 0{,}5368$** (sedikit di atas kinerja acak 0,50) dan **$\text{TSS}_{\text{SpatialCV}} = -0{,}0069$** (di bawah nol, mengindikasikan kegagalan klasifikasi biner pada validasi lintas blok spasial). Seluruh metrik validasi silang dan kontribusi variabel dirinci pada Tabel 8 dan Tabel 9.

**Tabel 8. Hasil Validasi Silang Blok Spasial (*Spatial Block CV* 4 Kuadran)**

| Guild | `N_Presence` | `AUC_SpatialCV` | `TSS_SpatialCV` |
|---|---:|---:|---:|
| `predator` | 27 | 0,5368 | -0,0069 |

**Tabel 9. Kontribusi Variabel Prediktor (*Feature Importance*, %) pada Model Predator**

| Variabel Prediktor | Kontribusi Predator (%) |
|---|---:|
| `elevation` | 18,45 |
| `twi` | 18,05 |
| `slope` | 17,09 |
| `delta_ndmi` | 16,09 |
| `ndmi_kering` | 15,87 |
| `aspect` | 14,46 |
| **Total (efek pembulatan dua desimal)** | **100,01** |

Seluruh enam prediktor menunjukkan bobot kontribusi yang sangat merata (rentang 14,46% hingga 18,45%; selisih hanya 3,99 poin persentase). Adapun evaluasi tumpang susun relung spasial (*spatial niche overlap*) tidak dapat menghasilkan nilai numerik: **Schoener's *D* = `nan`** dan **Warren's *I* = `nan`**.

### 2.5 Fragmentasi Rantai Makanan, *Dry-Season Refugia*, Elevasi, dan Zonasi BTNGC

Di dalam batas kawasan TNGC, luasan ***Dry-Season Refugia*** yang teridentifikasi mencapai **7.377,07 ha** (setara sekitar 49,54% bila dibandingkan terhadap total luas zonasi vektor BTNGC sebesar 14.892,23 ha).

Hasil rekapitulasi kode *spatial mismatch* rantai makanan di dalam TNGC disajikan pada Tabel 10. Tidak ditemukan area berkode `101` (Defisit Mangsa: P+Pr) maupun `100` (*Empty Forest*: P saja) — keduanya bernilai tepat **0,00 ha**. Seluruh area berhutan terbagi menjadi kode **`111` (Utuh: P+M+Pr)** seluas **7.461,87 ha** dan kode **`110` (Defisit Predator: P+M)** seluas **5.180,85 ha**, disertai kode **`0` (Non-Hutan)** seluas **311,06 ha**.

**Tabel 10. Rekapitulasi Luas Kode *Spatial Mismatch* Rantai Makanan di Dalam TNGC**

| Kode | Keterangan | Luas TNGC (ha) |
|---|---|---:|
| `111` | Utuh (P+M+Pr) | 7.461,87 |
| `110` | Defisit Predator (P+M) | 5.180,85 |
| `101` | Defisit Mangsa (P+Pr) | 0,00 |
| `100` | *Empty Forest* (P saja) | 0,00 |
| `0` | Non-Hutan | 311,06 |
| **Total (hasil penjumlahan)** | — | **12.953,78** |

Ditinjau berdasarkan proporsi terhadap total area berhutan dalam Tabel 10 (12.642,72 ha = 7.461,87 ha + 5.180,85 ha), kode `111` menempati sekitar **59,02%**, sedangkan kode `110` menempati sekitar **40,98%**.

Distribusi perbandingan luas habitat utuh (`111`) terhadap area defisit predator (`110`) per kelas elevasi (interval 250 mdpl) disajikan pada Tabel 11. Kelas **0–500 m** merupakan satu-satunya sabuk elevasi di mana luas defisit predator (328,56 ha) melampaui luas habitat utuh (139,99 ha; hanya sekitar 29,88% utuh vs 70,12% defisit predator dari gabungan kedua kelas). Luas absolut habitat utuh mencapai puncak pada sabuk **1.000–1.250 m** (1.424,93 ha), sedangkan luas absolut defisit predator tertinggi berada pada sabuk **1.500–1.750 m** (855,77 ha), diikuti 1.000–1.250 m (842,03 ha).

**Tabel 11. Perbandingan Luas Kode `111` (Utuh) vs `110` (Defisit Predator) per Kelas Elevasi**

| Kelas Elevasi (mdpl) | Utuh `111` (ha) | Defisit Predator `110` (ha) |
|---|---:|---:|
| 0–500 m | 139,99 | 328,56 |
| 500–750 m | 769,19 | 572,23 |
| 750–1.000 m | 1.272,40 | 622,27 |
| 1.000–1.250 m | 1.424,93 | 842,03 |
| 1.250–1.500 m | 1.242,91 | 744,81 |
| 1.500–1.750 m | 1.111,17 | 855,77 |
| 1.750–2.000 m | 787,86 | 697,51 |
| 2.000–2.250 m | 524,36 | 373,01 |
| 2.250–3.100 m | 775,63 | 510,31 |
| **Total (hasil penjumlahan)** | **8.048,44** | **5.546,50** |

Pada tingkat zonasi pengelolaan BTNGC (Tabel 12), **Zona Inti** menampung luasan absolut terbesar baik untuk kategori utuh `111` (3.296,37 ha) maupun defisit predator `110` (2.093,95 ha), diikuti oleh **Zona Rehabilitasi** (2.098,00 ha utuh vs 1.552,35 ha defisit predator) dan **Zona Rimba** (1.821,99 ha utuh vs 1.484,62 ha defisit predator). Secara proporsional terhadap gabungan `111+110` di dalam tiap zona, tingkat defisit predator relatif tinggi muncul pada **Zona Rimba** (sekitar 44,90%) dan **Zona Rehabilitasi** (sekitar 42,53%), sedikit lebih tinggi dibandingkan Zona Inti (sekitar 38,85%) dan Zona Pemanfaatan (sekitar 37,98%).

**Tabel 12. Perbandingan Luas Kode `111` (Utuh) vs `110` (Defisit Predator) per Zona BTNGC**

| Zona (kolom `layer`) | Utuh `111` (ha) | Defisit Predator `110` (ha) |
|---|---:|---:|
| Religi, Budaya dan Sejarah | 7,75 | 2,39 |
| Zona Inti | 3.296,37 | 2.093,95 |
| Zona Khusus | 21,80 | 8,62 |
| Zona Pemanfaatan | 682,47 | 417,96 |
| Zona Rehabilitasi | 2.098,00 | 1.552,35 |
| Zona Rimba | 1.821,99 | 1.484,62 |
| **Total (hasil penjumlahan)** | **7.928,38** | **5.559,89** |

**Audit Konsistensi Aritmetika Antar-Tabel:** Perbandingan langsung antar-penjumlahan memperlihatkan selisih luasan sistematis yang wajib dicatat secara metodologis. Total luas kode `111` tercatat **7.461,87 ha** (Tabel 10), **8.048,44 ha** (Tabel 11; selisih +586,57 ha), dan **7.928,38 ha** (Tabel 12; selisih +466,51 ha). Serupa dengan itu, total kode `110` tercatat **5.180,85 ha** (Tabel 10), **5.546,50 ha** (Tabel 11; selisih +365,65 ha), dan **5.559,89 ha** (Tabel 12; selisih +379,04 ha). Bukti kuat efek tepi rasterisasi (*boundary pixel overcounting* / inklusi piksel batas saat *zonal clipping*) tampak jelas pada zona terkecil, yakni `Religi, Budaya dan Sejarah`: total luas poligon vektor resminya hanya **8,65 ha** (Tabel 1), tetapi penjumlahan `111+110` pada Tabel 12 mencapai **10,14 ha** (kelebihan 1,49 ha, setara kira-kira 16–17 piksel berukuran 30 × 30 m atau 0,09 ha/piksel). Selain itu, total Tabel 10 (12.953,78 ha) lebih rendah 1.938,45 ha dibanding total luas poligon BTNGC (14.892,23 ha), yang mengindikasikan adanya piksel kosong (*NoData*) atau area non-hutan di luar cakupan mask klasifikasi.

---

## 3. PEMBAHASAN

### 3.1 Ketimpangan Representasi Data GBIF dan bias Fungsional Gilda Trofik

Struktur dataset GBIF 2015–2025 di TNGC menyingkap ketimpangan taksonomis yang sangat tajam (*taxonomic and detection bias*), yang berimplikasi langsung pada interpretasi fragmentasi trofik. Pertama, **hilangnya seluruh titik primata** pasca-penyaringan ketidakpastian lokasi (`uncertainty <= 1000 m`) — termasuk 19 titik mentah *Macaca fascicularis*, 5 titik *Presbytis comata*, dan 4 titik *Trachypithecus auratus* — menunjukkan bahwa sebagian besar catatan sains warga (*citizen science*) primata di sekitar Gunung Ciremai memiliki akurasi GPS buruk, koordinat kabur (*obscured coordinates*) demi perlindungan spesies terancam, atau berada di luar filter koordinat presisi. Ketiadaan total titik mentah untuk *Muntiacus muntjak*, *Ratufa bicolor*, *Tupaia javanica*, dan *Anthracoceros albirostris* juga tidak dapat ditafsirkan sebagai kepunahan lokal, melainkan mencerminkan minimnya pelaporan berbasis GBIF bagi mamalia kriptik, nokturnal, atau penghuni hutan rapat.

Kedua, **seluruh komponen mamalia predator** (*Panthera pardus melas*, *Prionailurus bengalensis*, dan *Paradoxurus hermaphroditus*) tercatat 0 titik mentah maupun bersih. Akibatnya, gilda `predator` dalam model ini **100% direpresentasikan oleh burung pemangsa (raptor)**: *Spilornis cheela* (22 titik bersih), *Nisaetus bartelsi* (7), *Nisaetus cirrhatus* (7), dan *Falco moluccensis* (4). Secara ekologis, raptor memiliki mobilitas udara yang jauh melampaui rintangan fisik lanskap daratan (seperti jurang atau jalan kecil) dan kerap teramati saat *soaring* di atas tutupan hutan terbuka atau tepian lembah — perilaku yang berbeda mendasar dari karnivora puncak terestrial seperti macan tutul jawa (*Panthera pardus melas*) yang sangat peka terhadap fragmentasi jalur darat, gangguan jalan raya, dan kepadatan mangsa ungulata. Oleh sebab itu, peta kesesuaian predator dalam studi ini lebih tepat dibaca sebagai indikasi relung spasial raptor diurnal dibanding representasi utuh gilda predator hutan TNGC.

Demikian pula, gilda `mangsa` setelah penyaringan hanya diwakili oleh 5 titik *Psilopogon javensis* (takur tulung-tumpuk), burung frugivora tajuk yang tidak mewakili relung mamalia pemakan daun atau terestrial (kijang/primata). Kondisi inilah yang secara langsung membuat perhitungan tumpang susun relung **Schoener's *D* dan Warren's *I* gagal (`nan`)** dan tidak memungkinkan kalibrasi model SDM mangsa yang andal.

### 3.2 Evaluasi Jarak Infrastruktur Jalan (`REMARK`), Jaringan Sungai (`REMARK`), dan Diagnostik VIF `NaN`

Dalam ekologi lanskap pegunungan tropis, pemisahan fitur BIG berdasarkan kolom `REMARK` memiliki landasan mekanistik yang kuat:

1. **Jalan Arteri (103), Kolektor (88), Lokal (1.375), dan Jalan Lain (5.936) vs Jalan Setapak (376):**
   * Kelas `Jalan Arteri`, `Jalan Kolektor`, dan `Jalan Lokal` membentuk koridor berpermukaan keras dengan volume lalu lintas tinggi, kebisingan kronis, polusi cahaya, pemanasan mikroklimat tepi (*edge effect*), serta risiko mortalitas satwa (*roadkill*). Bagi mamalia terestrial (*Muntiacus muntjak*, *Prionailurus bengalensis*, *Panthera pardus melas*), jalan-jalan ini berfungsi sebagai penghalang semi-permeabel hingga mutlak yang memutus konektivitas genetik antara kawasan inti dan penyangga.
   * Sebaliknya, `Jalan Lain` yang mendominasi secara jumlah fitur (5.936 segmen atau sekitar 75,35% dari total 7.878 fitur jalan di cakupan AOI + *buffer* 5 km) merefleksikan jaringan akses desa, jalan pertanian, dan akses permukiman di kaki gunung yang mendorong fragmentasi tepian melalui perambahan ringan dan ekspansi `Lahan_Terbangun`.
   * Berbeda dengan keempat kelas bermotor tersebut, `Jalan Setapak` (376 fitur) umumnya berlebar sempit dengan tajuk yang sering tetap menutup di atasnya. Walaupun dampak fisik fragmentasinya jauh lebih kecil, jalur setapak tetap memicu **gangguan perilaku sementara** akibat aktivitas pendakian/rekreasi serta menciptakan **bias pengamatan spasial**, sebab catatan pengamat GBIF sangat cenderung menumpuk di sepanjang akses manusia ini.

2. **`Alur Sungai` (2.800 fitur) vs `Sungai Satu Garis` (468 fitur):**
   * `Alur Sungai` mendominasi jaringan hidrografi (sekitar 85,68% dari 3.268 fitur sungai BIG) sebagai alur drainase orde rendah di lereng atas dan menengah gunung berapi. Secara fungsional, alur ini berperan sebagai penentu indeks kebasahan topografis (`twi`), penyalur aliran permukaan pada musim hujan, dan pembentuk *micro-gullies* lembap saat kemarau meskipun sebagian bersifat musiman/intermiten.
   * `Sungai Satu Garis` (468 fitur) merepresentasikan sungai orde lebih tinggi dengan aliran permanen/hampir permanen dan lembah riparian lebih lebar. Pada lanskap yang mengalami tekanan `Lahan_Terbangun` di zona penyangga 5 km, koridor sungai utama ini berfungsi sebagai **koridor perpindahan alami (*riparian corridors*)** bagi satwa, sekaligus menjadi simpul kerentanan ketika berpotongan langsung dengan `Jalan Arteri`/`Kolektor` atau permukiman.

Namun demikian, **seluruh tujuh variabel jarak tersebut (`dist_alur_sungai`, `dist_jalan_arteri`, `dist_jalan_kolektor`, `dist_jalan_lain`, `dist_jalan_setapak`, `dist_sungai_satu_garis`, dan `dist_jalan_lokal`) menghasilkan VIF = `NaN`** sehingga seluruhnya tereliminasi dari model SDM. Secara matematis, VIF sejati bernilai `NaN` (bukan sekadar angka tinggi $> 10$) jarang disebabkan semata oleh kolinearitas biasa antar-dua jalan; kondisi ini jauh lebih sering timbul akibat **varians nol** (seluruh titik pengamatan atau sampel latar belakang memiliki nilai identik, misalnya nilai *fill*/*NoData* 0), **rasterisasi kosong/gagal proyeksikan CRS** saat ekspor GEE–Colab, **persinggungan nilai tak-terhingga (`inf`) atau `NaN` langsung** pada ekstraksi matriks regresi, maupun kolinearitas numerik sempurna ($R_j^2 = 1$). Dengan demikian, pengaruh langsung jarak infrastruktur jalan dan sungai belum dapat diuji secara statistik dalam model SDM saat ini; status `MULTIKOLINEARITAS (>=10)` pada Tabel 4 harus diperlakukan sebagai penanda eksekusi filter teknis (`VIF` tidak lulus syarat `< 10`), bukan bukti final bahwa ketujuh variabel tersebut saling redundan secara ekologis.

### 3.3 Dinamika Tutupan Lahan (*Dynamic World*) dan Evaluasi Kritis Iklim Empat Musim

Hasil Mann-Kendall pada kelas *Dynamic World* (2015–2025) menyingkap dua sinyal utama di skala AOI (TNGC + *buffer* 5 km):

* **Ekspansi Signifikan `Lahan_Terbangun` (+536,08 ha/thn; $p = 0{,}0051$; $\tau = 0{,}6727$):** ini merupakan sinyal perubahan lanskap terkuat dan paling robust secara statistik. Pertumbuhan lahan terbangun yang masif di wilayah penyangga 5 km mencerminkan tekanan urbanisasi, infrastruktur pariwisata, dan ekspansi permukiman di kaki Gunung Ciremai. Konsekuensinya meliputi peningkatan efek tepi, degradasi kualitas pergerakan satwa keluar-masuk taman nasional, serta meningkatnya potensi konflik satwa-manusia dan tekanan pembuangan sampah di sepanjang jalur akses jalan (`Jalan Lain` dan `Jalan Lokal`).
* **Kecenderungan Peningkatan Marginal `Pohon_Hutan` (+691,58 ha/thn; $p = 0{,}0617$; $\tau = 0{,}4545$):** laju kenaikan ini cukup besar secara numerik meski tepat di atas batas signifikansi $\alpha = 0{,}05$. Terdapat dua kemungkinan penjelasan yang saling melengkapi: (1) pemulihan vegetasi kayu/agroforestri dan program rehabilitasi hutan di Zona Rehabilitasi (3.932,12 ha) maupun kebun campuran berkayu di penyangga 5 km; serta (2) **artefak cakupan awal dataset *Dynamic World*** (produk berbasis Sentinel-2 yang umumnya baru tersedia secara parsial pada pertengahan 2015 sehingga tahun awal rentan memiliki lebih banyak komposit kosong/tutupan awan), serta kerentanan klasifikasi otomatis *Dynamic World* dalam membedakan tegakan hutan sekunder dari kebun tanaman keras/agroforestri di lereng tropis. Nilai `no trend` pada `Semak_Belukar` ($p = 1{,}0000$; -1,47 ha/thn), `Pertanian` ($p = 1{,}0000$; -8,98 ha/thn), dan `Lahan_Terbuka` ($p = 0{,}5334$; +2,06 ha/thn) mendukung kesan bahwa pergeseran ruang paling nyata terpolarisasi pada peningkatan struktur permukiman/terbangun dan re-klasifikasi kanopi berkayu di luar inti hutan primer.

Pada **tren iklim empat musim**, temuan paling krusial bukanlah absennya tren iklim signifikan, melainkan **pola anomali nilai konstan (`Sen's Slope = 0,0000`; `p_value = 1,0000`) pada seluruh sembilan pasangan variabel di musim `Peralihan_1`, `Kemarau`, dan `Peralihan_2`**. Di kawasan tropis pegunungan Jawa Barat, curah hujan CHIRPS, suhu udara ERA5-Land, dan kelembapan kanopi NDMI mustahil bernilai identik tanpa variasi sedikit pun selama 11 tahun berturut-turut di tiga dari empat musim. Satu-satunya musim yang menunjukkan variabilitas nyata adalah **`Hujan`**, di mana `CHIRPS_mm` mencatat kecenderungan penurunan sebesar -38,0975 mm/thn ($p = 0{,}0868$, marginal pada $\alpha = 0{,}10$), sementara `Suhu_C` (-0,0040 °C/thn; $p = 0{,}8763$) dan `NDMI` (-0,0011/thn; $p = 1{,}0000$) tetap datar. Pola konstan pada musim `Kemarau` juga menjelaskan secara langsung mengapa seluruh uji korelasi musim kemarau terhadap luas hutan (Pearson *r*, Spearman $\rho$, Kendall $\tau$) bernilai **`NaN`** (karena simpangan baku deret waktu iklim kemarau bernilai nol atau tidak memiliki pasangan data lengkap pada tahap penggabungan tabel). Oleh karena itu, interpretasi bahwa iklim TNGC "stabil" di tiga musim tersebut **tidak sahih secara ekologis** sebelum dilakukan audit skrip filter tanggal (*date filtering*) dan *reducer* musiman di GEE.

### 3.4 Diagnostik Kinerja Model SDM Predator dan Distribusi Prediktor

Kinerja validasi silang blok spasial untuk model predator ($\text{AUC}_{\text{SpatialCV}} = 0{,}5368$; $\text{TSS}_{\text{SpatialCV}} = -0{,}0069$) menandakan daya generalisasi geografis yang **sangat lemah dan belum layak dijadikan dasar penentuan habitat mikro secara deterministik**. Tiga faktor utama mendasari rendahnya performa ini:

1. **Kecilnya Jumlah Sampel (`N_Presence = 27`):** ketika dibagi ke dalam 4 kuadran spasial, setiap blok validasi atau pelatihan hanya memproses sebagian kecil titik raptor yang tidak memadai untuk memisahkan gradien lingkungan secara tajam.
2. **Eksklusi Variabel Jarak Antropogenik & Hidrografi:** dikeluarkannya tujuh fitur `REMARK` akibat `VIF = NaN` menghilangkan informasi tekanan manusia dan koridor riparian, menyisakan hanya prediktor topografi dan kelembapan kanopi.
3. **Heterogenitas Ekologi Sub-Gilda Raptor:** penggabungan *Nisaetus bartelsi* (spesies raptor hutan primer/pegunungan yang relatif sensitif terhadap gangguan) dengan *Spilornis cheela*, *Nisaetus cirrhatus*, dan *Falco moluccensis* (spesies yang lebih toleran terhadap tepian hutan, kebun campuran, dan area terbuka) meratakan sinyal preferensi habitat. Hal ini tercermin jelas dari bobot *Feature Importance* yang nyaris seragam di antara keenam variabel: `elevation` (18,45%), `twi` (18,05%), `slope` (17,09%), `delta_ndmi` (16,09%), `ndmi_kering` (15,87%), dan `aspect` (14,46%). Ketiadaan satu atau dua prediktor dominan konsisten dengan model berkapasitas pembeda mendekati acak (`AUC ≈ 0,54`).

### 3.5 Fragmentasi Rantai Makanan, Gradien Elevasi, Fungsi *Dry-Season Refugia*, dan Zonasi BTNGC

Terlepas dari keterbatasan kalibrasi SDM, integrasi spasial di dalam kawasan TNGC menghasilkan pola kerentanan lanskap yang sangat informatif sebagai peta hipotesis prioritas survei:

* **Absennya Kode `101` (Defisit Mangsa) dan `100` (*Empty Forest*):** nilai tepat 0,00 ha untuk kedua kelas ini perlu ditafsirkan dengan kehati-hatian tinggi. Di kondisi nyata lapangan, *empty forest* (hutan secara fisik masih berdiri tetapi telah kehilangan fauna mangsa/predator akibat perburuan) sangat mungkin terjadi secara tersembunyi. Hasil 0,00 ha pada kode `101` dan `100` secara teknis mengindikasikan bahwa komponen lapisan biner mangsa (**M**) dalam persamaan kode 3-digit kemungkinan aktif seragam bersama piksel hutan fisik (**P**) akibat belum tersedianya model SDM `mangsa` yang independen (hanya 5 titik *Psilopogon javensis*). Konsekuensinya, keragaman aktual yang terdeteksi model saat ini tereduksi menjadi dikotomi antara **`111` (Utuh: 7.461,87 ha)** dan **`110` (Defisit Predator: 5.180,85 ha)** di dalam matriks hutan.
* **Fungsi Ekologis *Dry-Season Refugia* (7.377,07 ha):** luasan refugia kemarau yang hampir setara dengan luas habitat utuh kode `111` (7.461,87 ha; selisih hanya 84,80 ha) menunjukkan peran krusial kantong-kantong kelembapan tajuk persisten dan cekungan ber-`twi` tinggi selama musim kemarau. Secara ekologis, *Dry-Season Refugia* di Gunung Ciremai berfungsi sebagai jangkar sumber daya pakan (buah/nektar/invertebrata), penyangga termal terhadap panas permukaan, penyedia air mikro di alur lembap (`Alur Sungai`), serta lokasi bertahan sementara (*seasonal sanctuary*) bagi burung pemangsa, frugivora, maupun primata dan mamalia hutan saat sabuk hutan bawah mengalami stres kekeringan. Apabila tren penurunan curah hujan musim Hujan (-38,0975 mm/thn; $p = 0{,}0868$) berlanjut pada periode mendatang dan mengurangi cadangan air tanah gunung berapi, integritas 7.377,07 ha refugia ini akan menentukan daya lenting (*resilience*) rantai makanan TNGC.
* **Pola Gradien Elevasi 0–3.100 mdpl:** ketimpangan tajam terjadi pada sabuk **0–500 mdpl**, satu-satunya kelas di mana **defisit predator `110` (328,56 ha) melampaui habitat utuh `111` (139,99 ha)**. Hal ini konsisten dengan tekanan tepi terkuat di batas bawah taman nasional yang berbatasan langsung dengan ekspansi `Lahan_Terbangun` dan kerapatan `Jalan Lain`/`Jalan Lokal`. Pada sabuk menengah (**750–1.500 mdpl**), luasan utuh mendominasi secara nyata (puncak 1.424,93 ha di 1.000–1.250 mdpl). Menariknya, di sabuk **1.500–1.750 mdpl** muncul puncak absolut defisit predator (855,77 ha), dan di **1.750–2.000 mdpl** selisih antara utuh (787,86 ha) dan defisit (697,51 ha) kembali menyempit. Pola tersebut dapat mencerminkan transisi vegetasi hutan pegunungan bawah ke hutan pegunungan atas, keterbatasan pengamatan burung pemangsa pada zona berkabut tebal, atau pengaruh jalur pendakian dan kemiringan curam terhadap ekstraksi sinyal prediktor.
* **Efektivitas Zonasi BTNGC:** **Zona Inti** tetap menjadi benteng terbesar dengan 3.296,37 ha area utuh `111` (sekitar 61,15% dari gabungan `111+110` zona tersebut), namun tetap menyimpan 2.093,95 ha area terindikasi defisit predator `110` (sekitar 38,85%). Sementara itu, **Zona Rehabilitasi** menampung 1.552,35 ha defisit predator (~42,53%) dan **Zona Rimba** mencatat proporsi defisit tertinggi di antara tiga zona utama, yakni 1.484,62 ha (~44,90% dari gabungan `111+110` zona). Tingginya angka kode `110` di Zona Rimba dan Zona Rehabilitasi menegaskan bahwa status legal zonasi tidak otomatis menjamin keutuhan fungsional predator apabila kualitas tajuk suksesi, aksesibilitas manusia, atau tekanan tepian dari zona penyangga belum tertangani. Di sisi lain, porsi utuh yang relatif tinggi pada Zona Pemanfaatan (682,47 ha vs 417,96 ha), Zona Khusus (21,80 ha vs 8,62 ha), serta Religi, Budaya dan Sejarah (7,75 ha vs 2,39 ha) perlu dibaca hati-hati karena kecilnya ukuran poligon (rentan efek tepi piksel 30 m) serta bias deteksi pengamat wisata/ziarah yang lebih banyak mencatat raptor di area yang mudah diakses.

---

## 4. KETERBATASAN

1. **Bias dan Kekurangan Data Kehadiran Satwa (GBIF):** dataset hanya berisi catatan sains warga/repositori terbuka tanpa data survei terstruktur BTNGC (seperti kamera jebak, transek garis, atau survei raptor sistematis). Akibatnya, seluruh mamalia predator (*Panthera pardus melas*, *Prionailurus bengalensis*, *Paradoxurus hermaphroditus*) dan mamalia mangsa kunci (*Muntiacus muntjak*, *Ratufa bicolor*, *Tupaia javanica*) bernilai 0, serta seluruh catatan primata tersisih oleh filter `uncertainty <= 1000 m`. Model predator sepenuhnya mencerminkan raptor diurnal, bukan keseluruhan gilda karnivora.
2. **Gagalnya Pemodelan SDM Mangsa dan *Niche Overlap*:** hanya 5 titik *Psilopogon javensis* yang lolos pembersihan sehingga model SDM gilda `mangsa` tidak dapat divalidasi secara spasial, dan metrik tumpang susun relung Schoener's *D* serta Warren's *I* bernilai `nan`. Akibat lanjutan lainnya, kode `101` dan `100` seluruhnya tercatat 0,00 ha dan tidak mampu menguji fenomena *empty forest* secara empiris.
3. **Kinerja Validasi Silang Spasial Rendah:** dengan `N_Presence = 27` titik raptor, nilai `AUC_SpatialCV = 0,5368` dan `TSS_SpatialCV = -0,0069` menunjukkan ketidakpastian prediksi tinggi. Peta kode `111` dan `110` hanya layak digunakan sebagai indikasi spasial awal (hipotesis zonasi survei), bukan peta definitif keberadaan predator.
4. **Anomali Teknis Variabel Jarak (`VIF = NaN`) dan Deret Iklim Konstan:** seluruh tujuh variabel jarak `REMARK` terbuang karena `VIF = NaN`, sehingga pengaruh kuantitatif jalan dan sungai belum terintegrasi dalam SDM. Selain itu, nilai konstan `Sens_Slope = 0,0000` dan `p = 1,0000` pada musim `Peralihan_1`, `Kemarau`, dan `Peralihan_2` (berimplikasi pada seluruh korelasi iklim kemarau bernilai `NaN`) mengindikasikan perlunya audit pipeline ekstraksi GEE sebelum menarik kesimpulan klimatologis.
5. **Keterbatasan Temporal Awal dan Klasifikasi *Dynamic World*:** seri waktu tahunan 2015–2025 mencakup tahun awal dengan ketersediaan citra optik Sentinel-2 yang belum penuh dan sensitivitas terhadap tutupan awan pegunungan. Produk *Dynamic World* juga berpotensi mengaburkan transisi hutan sekunder terhadap kebun campuran berkayu di zona penyangga 5 km.
6. **Ketidakkonsistenan Luas Antar-Tabel Zonal (Efek Piksel Tepi 30 m):** terdapat selisih luas antara Tabel 10 (`111` = 7.461,87 ha; `110` = 5.180,85 ha), Tabel 11 (`111` = 8.048,44 ha; `110` = 5.546,50 ha), dan Tabel 12 (`111` = 7.928,38 ha; `110` = 5.559,89 ha), serta perbedaan terhadap total poligon vektor BTNGC (14.892,23 ha vs total Tabel 10 sebesar 12.953,78 ha) dan kelebihan luas pada zona kecil `Religi, Budaya dan Sejarah` (10,14 ha raster vs 8,65 ha vektor). Perbedaan ini menunjukkan perlunya standardisasi metode kalkulasi luas (*equal-area projection* / *exact pixel fraction*) pada skrip evaluasi akhir.
7. **Ketiadaan Informasi Gangguan Antropogenik Non-Spektral:** variabel perburuan liar, pemungutan kayu/hasil hutan bukan kayu, kebisingan wisata, serta kelimpahan spesies invasif belum terwakili oleh citra satelit maupun layer BIG.

---

## 5. REKOMENDASI

### 5.1 Rekomendasi Teknis dan Audit Pipeline Analisis (Jangka Pendek: 0–6 Bulan)

1. **Audit dan Perbaikan Variabel Jarak BIG (`REMARK`):** periksa kesesuaian sistem referensi koordinat (CRS), mask batas *buffer* 5 km, keberadaan *NoData*/`inf`, dan varians nilai piksel sebelum menghitung ulang VIF. Hitung pula VIF secara terpisah untuk variabel gabungan (mis. jalan bermotor vs jalan setapak; sungai utama vs alur kecil) jika korelasi spasial antar-subkelas jalan memang tinggi.
2. **Audit Ekstraksi Iklim Musiman di GEE:** periksa skrip filter bulan untuk `Peralihan_1` (Mar–Apr–Mei), `Kemarau` (Jun–Jul–Agu), dan `Peralihan_2` (Sep–Okt–Nov), serta pastikan fungsi *reducer* tahunan tidak mengembalikan nilai konstan, citra *dummy*, atau daftar kosong sebelum menjalankan ulang Mann-Kendall dan korelasi iklim kemarau vs luas hutan.
3. **Standardisasi Perhitungan Luas Raster–Vektor:** gunakan satu proyeksi setara luas (*equal-area*), satu fungsi *pixel-area weighting* (menghitung fraksi luas piksel di tepi poligon agar zona kecil seperti `Religi, Budaya dan Sejarah` tidak menggelembung melebihi luas resminya), serta audit piksel kosong (*NoData*) penyebab selisih 1.938,45 ha terhadap total kawasan BTNGC.
4. **Pemisahan Pemodelan Berdasarkan Sub-Gilda dan Perluasan Data:** jangan menggabungkan *Nisaetus bartelsi* dengan raptor generalis (*Falco moluccensis*, *Spilornis cheela*). Terapkan metode SDM khusus sampel kecil (*ensemble* sederhana atau *jackknife validation*) hanya setelah jumlah titik kehadiran mencukupi, dan pisahkan pemodelan gilda mamalia dari burung.

### 5.2 Rekomendasi Pemantauan Ekologi Lapangan bagi Balai TNGC (Jangka Pendek–Menengah: 6–24 Bulan)

1. **Survei Berstrata pada Zona Prioritas Defisit Predator (`110`):** fokuskan penempatan jaringan kamera jebak (*camera trap*) dan transek satwa pada **sabuk elevasi 0–500 m** (satu-satunya kelas dengan dominasi kode `110`: 328,56 ha vs 139,99 ha), **sabuk 1.500–1.750 m** (luas absolut kode `110` terbesar: 855,77 ha), serta kantong-kantong **Zona Rimba** (1.484,62 ha) dan **Zona Rehabilitasi** (1.552,35 ha) guna memverifikasi secara empiris keberadaan *Panthera pardus melas*, *Prionailurus bengalensis*, *Paradoxurus hermaphroditus*, dan mangsa utamanya (*Muntiacus muntjak*, *Presbytis comata*, *Trachypithecus auratus*).
2. **Integrasi Protokol *Zero-Bias* & Koordinat Presisi:** terapkan pencatatan GPS dengan akurasi horizontal tinggi ($\le 30\text{ m}$ sesuai piksel kerja) untuk seluruh patroli *SMART Resort*, survei raptor (pemantauan titik tetap/*point count* dari lokasi terbuka lintas elevasi), dan perekaman bioakustik otomatis untuk primata serta burung frugivora (*Psilopogon javensis*, *Anthracoceros albirostris*). Simpan metadata koordinat sensitif secara internal untuk kepentingan analisis ekologi resmi BTNGC tanpa harus mempublikasikan koordinat eksak ke repositori terbuka.

### 5.3 Rekomendasi Pengelolaan Habitat, Konektivitas, dan Penyangga (Jangka Menengah–Panjang: 1–5 Tahun)

1. **Pengamanan dan Pemeliharaan *Dry-Season Refugia* (7.377,07 ha):** prioritaskan area refugia musim kemarau ke dalam rencana patroli musiman dan pencegahan kebakaran hutan/lahan (terutama menghadapi potensi penurunan curah hujan musim Hujan -38,0975 mm/thn). Pertahankan keutuhan vegetasi riparian di sepanjang 468 fitur `Sungai Satu Garis` dan 2.800 fitur `Alur Sungai` guna menjaga suplai air permukaan dan kelembapan tajuk saat kemarau.
2. **Mitigasi Tekanan `Lahan_Terbangun` pada Zona Penyangga 5 km:** perkuat koordinasi tata ruang bersama pemerintah daerah penyangga terkait laju signifikan peningkatan `Lahan_Terbangun` (+536,08 ha/thn; $p = 0{,}0051$). Batasi ekspansi permukiman/fasilitas wisata baru yang menempel langsung dengan sabuk hutan 0–500 m, kelola titik perlintasan rawan dan koridor hijau pada perpotongan `Jalan Arteri`, `Jalan Kolektor`, dan `Jalan Lokal`, serta dorong rehabilitasi koridor berkayu yang terhubung dengan Zona Rehabilitasi (3.932,12 ha).
3. **Pengelolaan Jalur Wisata dan `Jalan Setapak`:** lakukan pengaturan kuota, pemantauan dampak kebisingan/sampah, serta pemulihan tepi vegetasi di sekitar 376 fitur `Jalan Setapak` dan jalur akses di Zona Pemanfaatan maupun Zona Inti agar fungsi koridor satwa tetap berjalan tanpa menimbulkan gangguan kronis maupun memicu pergeseran habitat raptor dan primata.
4. **Penguatan Zona Rehabilitasi Menuju Keutuhan Trofik:** arahkan program penanaman pemulihan ekosistem di Zona Rehabilitasi pada spesies pohon pakan lokal (*keystone fruiting trees*) yang secara simultan menyediakan relung bersarang bagi raptor hutan (*Nisaetus bartelsi*), sumber pakan bagi frugivora (*Psilopogon javensis*, *Anthracoceros albirostris*) serta primata (*Presbytis comata*, *Trachypithecus auratus*), sekaligus meningkatkan kekompleksan struktur tajuk penahan kelembapan kemarau.

---

## Ringkasan Metadata Parameter Analisis (Lampiran Replikasi)

| Parameter | Nilai / Pengaturan |
|---|---|
| Area Studi (AOI) | Poligon batas TNGC tanpa *simplify* + *buffer* 5 km |
| Cakupan DEMNAS | Mengikuti AOI (*buffer* 5 km) tanpa *buffer* tambahan |
| Resolusi Kerja | 30 m |
| Direktori Kerja Drive/Colab | `/content/drive/MyDrive/TNGC_rantai` |
| Kolom Zonasi BTNGC | `layer` |
| Kolom Klasifikasi Sungai & Jalan BIG | `REMARK` |
| Fitur Sungai BIG (`REMARK`) | `Alur Sungai` (2.800), `Sungai Satu Garis` (468) |
| Fitur Jalan BIG (`REMARK`) | `Jalan Arteri` (103), `Jalan Kolektor` (88), `Jalan Lain` (5.936), `Jalan Lokal` (1.375), `Jalan Setapak` (376) |
| Filter Ketidakpastian GBIF | `uncertainty <= 1000 m` (rentang 2015–2025) |
| *Spatial Thinning* Tingkat Gilda | 500 m |
| Seleksi Multikolinearitas | VIF < 10 (`slope`, `elevation`, `delta_ndmi`, `ndmi_kering`, `twi`, `aspect`) |
| Validasi Silang SDM | *Spatial Block Cross-Validation* (4 kuadran) |
| Ambang Batas Biner Habitat | 0,5 |
| Pembagian 4 Musim | Hujan (Des–Jan–Feb), Peralihan 1 (Mar–Apr–Mei), Kemarau (Jun–Jul–Agu), Peralihan 2 (Sep–Okt–Nov) |
| Skema Kode *Spatial Mismatch* | `111` (Utuh), `110` (Defisit Predator), `101` (Defisit Mangsa), `100` (*Empty Forest*), `0` (Non-Hutan) |
