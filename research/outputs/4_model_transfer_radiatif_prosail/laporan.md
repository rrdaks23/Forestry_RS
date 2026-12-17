# Inversi Model Transfer Radiatif PROSAIL Berbasis *Physics-Informed Neural Network* pada Sentinel-2 terhadap Kekeringan (Studi Kasus: Kabupaten Agam 2021–2025)

**Penulis:** Harun Al Rasyid  
**Institusi:** Departemen Manajemen Hutan, Fakultas Kehutanan dan Lingkungan, Institut Pertanian Bogor (IPB University)  
**Tahun:** 2026  

---

## Abstrak

Penelitian ini menerapkan inversi model transfer radiatif fisik **PROSAIL** berbasis *Physics-Informed Neural Network* (PINN) musiman pada citra satelit **Sentinel-2 L2A** resolusi $20\text{ m}$ selama 20 kuartal meteorologis (2021–2025) di **Kabupaten Agam, Sumatera Barat** (total luas AOI $222.470,98\text{ ha}$; vegetasi dianalisis $182.816,10\text{ ha}$ atau $82,18\%$). Variabel biofisik tajuk yang diekstraksi meliputi *Leaf Area Index* ($LAI$), kandungan klorofil daun ($C_{ab}$), dan kadar air kanopi ($C_w$). Respons tajuk diuji terhadap indikator kekeringan meteorologis ($\text{SPI-3}$ CHIRPS dan $\text{VPD}$ ERA5-Land) serta kekeringan permukaan ($\text{TVDI}$ dan $\text{VHI}$ MODIS) melalui korelasi Lag-0, diagnostik *Variance Inflation Factor* ($\text{VIF}$), regresi berganda terstandarisasi ($\beta$), dan *variance partitioning* berbasis $R^2_{\text{adj}}$ pada skala regional ($n = 20$ kuartal) maupun spasial per piksel $20\text{ m}$ ($N = 4.262.820$ piksel). Model PINN menunjukkan akurasi sintetis tinggi pada $C_{ab}$ ($R^2 = 0,8521\text{–}0,8651$) dan $C_w$ ($R^2 = 0,8562\text{–}0,8694$) serta moderat pada $LAI$ ($R^2 = 0,6882\text{–}0,7043$), namun validasi independen terhadap $21.756$ jejak laser NASA GEDI L2B ($\text{PAI}$) menghasilkan kesesuaian lemah ($r = 0,1122$; $R^2_{1:1} = -0,5387$; $\text{RMSE} = 2,3594\text{ m}^2/\text{m}^2$; $\text{Bias} = -1,2338\text{ m}^2/\text{m}^2$). Audit integritas mencatat 86 file `OK`, 22 file `WARN_RANGE` (eksklusif pada 2022–2025 pasca-transisi *Processing Baseline* 04.00 ESA), dan 0 file `KRITIS`.

**Kata kunci:** Kabupaten Agam, kekeringan, NASA GEDI, *Physics-Informed Neural Network*, PROSAIL, Sentinel-2, *variance partitioning*

---

## 1. Pendahuluan

Pemantauan respons biofisik hutan tropis terhadap variabilitas kekeringan membutuhkan pendekatan penginderaan jauh yang mampu memisahkan sinyal struktural kerapatan tajuk ($LAI$) dari sinyal fisiologis pigmen ($C_{ab}$) dan status air daun ($C_w$). Indeks vegetasi empiris seperti $\text{NDVI}$ cenderung mengalami saturasi pada kanopi rapat. Inversi model transfer radiatif fisik (**PROSAIL**) menggunakan *Physics-Informed Neural Network* (**PINN**) memungkinkan estimasi parameter biofisik secara simultan dengan mempertahankan konsistensi fisik reflektansi terhadap geometri pengamatan satelit ($\text{SZA}, \text{VZA}, \text{RAA}$).

---

## 2. Formulasi Rumus Fisika dan Matematis Penelitian

### 2.1 Model Transfer Radiatif PROSAIL (PROSPECT + 4SAIL)

PROSAIL menggabungkan model sifat optik daun **PROSPECT** dan model reflektansi kanopi **4SAIL** untuk memetakan parameter biofisik kanopi $\mathbf{y}$ dan geometri pengamatan $\mathbf{g}$ menjadi reflektansi permukaan *Bidirectional Reflectance Factor* (BRF) $\mathbf{r}_{\text{S2}}$:

$$\mathbf{r}(\lambda) = \mathcal{M}_{\text{PROSAIL}}(\mathbf{y}, \mathbf{g}) = \mathcal{M}_{\text{4SAIL}}\!\left(\rho_{\text{leaf}}(\lambda),\, \tau_{\text{leaf}}(\lambda),\, \rho_{\text{soil}}(\lambda),\, LAI,\, ALA,\, h_{\text{spot}},\, \text{SZA},\, \text{VZA},\, \text{RAA}\right)$$

1. **Absorpsi Optik Daun (PROSPECT — Hukum Beer-Lambert pada $N$ lapisan daun):**
   Koefisien transmisi lapisan elementer $k(\lambda)$ ditentukan oleh kombinasi linear konstituen biokimia daun:
   $$k(\lambda) = \frac{C_{ab}\, k_{ab}(\lambda) + C_{ar}\, k_{ar}(\lambda) + C_{w}\, k_{w}(\lambda) + C_{m}\, k_{m}(\lambda)}{N}$$
   dengan:
   - $C_{ab}$ : kandungan klorofil $a+b$ daun ($\mu\text{g}/\text{cm}^2$),
   - $C_{ar}$ : kandungan karotenoid ($\mu\text{g}/\text{cm}^2$),
   - $C_w$ : ketebalan air ekuivalen/kadar air daun ($\text{cm}$),
   - $C_m$ : kandungan bahan kering daun ($\text{g}/\text{cm}^2$),
   - $N$ : parameter struktur internal mesofil daun (tak berdimensi).

2. **Reflektansi Kanopi (4SAIL — Empat Aliran Radiatif):**
   Fluks radiatif matahari langsung ($E_s$), difus menurun ($E_-$), difus menaik ($E_+$), dan radiansi arah sensor ($E_o$) dimodelkan oleh sistem persamaan diferensial:
   $$\frac{dE_s}{dz} = k E_s$$
   $$\frac{dE_-}{dz} = -s E_s + a E_- - \sigma E_+$$
   $$\frac{dE_+}{dz} = s' E_s + \sigma E_- - a E_+$$
   $$\frac{dE_o}{dz} = w E_s + v E_- + v' E_+ - K E_o$$
   dengan $z$ menyatakan kedalaman kanopi ternormalisasi ($0$ di puncak tajuk hingga $-1$ di permukaan tanah), $k$ koefisien ekstingsi langsung, $K$ koefisien ekstingsi arah pengamat, dan $a, \sigma, s, s', v, v', w$ merupakan koefisien hamburan-absorpsi yang bergantung pada $\rho_{\text{leaf}}, \tau_{\text{leaf}}$, serta *Average Leaf Angle* ($\text{ALA}$).

3. **Vektor Masukan dan Keluaran pada Sentinel-2:**
   $$\mathbf{x}_{\text{S2}} = [B_2, B_3, B_4, B_5, B_6, B_7, B_8, B_{8A}, B_{11}, B_{12}]^\top \in \mathbb{R}^{10}$$
   $$\mathbf{g} = [\text{SZA}, \text{VZA}, \text{RAA}]^\top \in \mathbb{R}^{3}, \qquad \mathbf{y} = [LAI, C_{ab}, C_w]^\top \in \mathbb{R}^{3}$$

---

### 2.2 Arsitektur dan Fungsi *Loss* Physics-Informed Neural Network (PINN)

Untuk menghindari sifat inversi yang *ill-posed*, digunakan empat pasang jaringan saraf musiman ($\text{DJF}, \text{MAM}, \text{JJA}, \text{SON}$) yang terdiri atas jaringan inversi $f_\theta$ (*encoder*) dan jaringan *surrogate* maju $g_\phi$ (*decoder*):

$$\hat{\mathbf{y}}_{\text{norm}} = f_\theta(\mathbf{x}_{\text{S2}}, \tilde{\mathbf{g}}), \qquad \hat{\mathbf{x}}_{\text{S2}} = g_\phi(\hat{\mathbf{y}}_{\text{norm}}, \tilde{\mathbf{g}})$$

dengan normalisasi *min-max* geometri dan parameter fisik:

$$\tilde{\mathbf{g}} = \frac{\mathbf{g} - \mathbf{g}_{\min}}{\mathbf{g}_{\max} - \mathbf{g}_{\min} + \epsilon}, \qquad \hat{\mathbf{y}} = \hat{\mathbf{y}}_{\text{norm}} \odot (\mathbf{y}_{\max} - \mathbf{y}_{\min}) + \mathbf{y}_{\min}$$

Fungsi *loss* total PINN memadukan galat supervisi parameter biofisik dan konsistensi fisika rekonstruksi reflektansi:

$$\mathcal{L}_{\text{PINN}}(\theta) = \mathcal{L}_{\text{data}}(\hat{\mathbf{y}}_{\text{norm}}, \mathbf{y}_{\text{norm}}) + \lambda_{\text{phys}}\, \mathcal{L}_{\text{phys}}(\hat{\mathbf{x}}_{\text{S2}}, \mathbf{x}_{\text{S2}})$$

Pada tahap inferensi spasial berjendela ($512 \times 512$ piksel), galat konsistensi fisika per piksel disimpan pada pita ke-4 raster luaran (`Physics_Recon_RMSE`):

$$\text{Physics\_Recon\_RMSE} = \sqrt{\frac{1}{10} \sum_{b=1}^{10} \left(\hat{x}_{b} - x_{b}\right)^2}$$

---

### 2.3 Statistik *Streaming* Paralel Chan (Tanpa Memuat Raster Penuh)

Untuk menghitung rata-rata ($\mu$) dan simpangan baku ($\sigma$) per pita secara tepat tanpa menyimpan seluruh array 20 m di RAM, digunakan pembaruan paralel Chan untuk gabungan blok $A$ (terakumulasi) dan blok $B$ (baru):

$$\delta = \mu_B - \mu_A, \qquad n_{AB} = n_A + n_B$$
$$\mu_{AB} = \mu_A + \delta \frac{n_B}{n_{AB}}$$
$$M_{2,AB} = M_{2,A} + M_{2,B} + \delta^2 \frac{n_A n_B}{n_{AB}}, \qquad \sigma = \sqrt{\frac{M_{2,AB}}{n_{AB}}}$$

---

### 2.4 Indeks Kekeringan Meteorologis dan Permukaan

1. **SPI-3 (*Standardized Precipitation Index* 3-bulanan):**
   Curah hujan akumulasi 3 bulan CHIRPS Pentad ($P_3$) distandarisasi terhadap *baseline* klimatologis 1991–2020:
   $$\text{SPI-3} = \frac{P_3 - \mu_{P_3,\,1991\text{–}2020}}{\sigma_{P_3,\,1991\text{–}2020}}$$

2. **VPD (*Vapor Pressure Deficit*, kPa) melalui Persamaan Tetens:**
   Dari suhu udara $T$ ($^\circ\text{C}$) dan suhu titik embun $T_d$ ($^\circ\text{C}$) ERA5-Land:
   $$e_s(T) = 0,61078 \exp\!\left(\frac{17,27\, T}{T + 237,3}\right)$$
   $$e_a(T_d) = 0,61078 \exp\!\left(\frac{17,27\, T_d}{T_d + 237,3}\right)$$
   $$\text{VPD} = e_s(T) - e_a(T_d)$$

3. **TVDI (*Temperature Vegetation Dryness Index*):**
   Diturunkan dari ruang segitiga $\text{LST}$–$\text{NDVI}$ MODIS menggunakan reduksi 15 bin $\text{NDVI} \in [0,15;\, 0,90]$ (dengan *fallback* persentil global $p_5/p_{95}$):
   $$\text{TVDI} = \frac{\text{LST} - \text{LST}_{\min}(\text{NDVI})}{\text{LST}_{\max}(\text{NDVI}) - \text{LST}_{\min}(\text{NDVI})}$$

4. **VHI (*Vegetation Health Index*):**
   Kombinasi linear *Vegetation Condition Index* (VCI) dan *Temperature Condition Index* (TCI) terhadap *baseline* MODIS 2001–2020 berbasis persentil $p_5$ dan $p_{95}$:
   $$\text{VCI} = 100 \times \frac{\text{NDVI} - \text{NDVI}_{p5}}{\text{NDVI}_{p95} - \text{NDVI}_{p5}}, \qquad \text{TCI} = 100 \times \frac{\text{LST}_{p95} - \text{LST}}{\text{LST}_{p95} - \text{LST}_{p5}}$$
   $$\text{VHI} = 0,5 \times \text{VCI} + 0,5 \times \text{TCI}$$

---

### 2.5 Metrik Validasi Independen NASA GEDI L2B (PAI)

Untuk $n = 21.756$ pasangan nilai observasi $O_i = \text{GEDI\_PAI}_i$ dan prediksi $P_i = \text{PINN\_LAI}_i$:

$$\text{Error}_i = P_i - O_i, \qquad \text{Bias} = \frac{1}{n} \sum_{i=1}^{n} (P_i - O_i)$$
$$\text{MAE} = \frac{1}{n} \sum_{i=1}^{n} |P_i - O_i|, \qquad \text{RMSE} = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (P_i - O_i)^2}$$
$$R^2_{1:1}\; (\text{NSE}) = 1 - \frac{\sum_{i=1}^{n} (O_i - P_i)^2}{\sum_{i=1}^{n} (O_i - \bar{O})^2}$$

---

### 2.6 Pemodelan Statistik: Korelasi, VIF, Regresi $\beta$, dan *Variance Partitioning*

1. **Korelasi Pearson ($r$) dan Spearman ($\rho$):**
   $$r_{xy} = \frac{\sum_{t=1}^{n} (x_t - \bar{x})(y_t - \bar{y})}{\sqrt{\sum_{t=1}^{n} (x_t - \bar{x})^2 \sum_{t=1}^{n} (y_t - \bar{y})^2}}$$

2. **Diagnostik Multikolinearitas ($\text{VIF}$):**
   Untuk prediktor ke-$j$ yang diregresikan terhadap tiga prediktor lainnya:
   $$\text{VIF}_j = \frac{1}{1 - R_j^2}$$

3. **Regresi Berganda Terstandarisasi ($\beta$):**
   Standarisasi $z$-score ($y_z = (y - \bar{y})/s_y$ dan $X_{z,j} = (X_j - \bar{X}_j)/s_{X_j}$):
   $$\mathbf{y}_z = \mathbf{X}_z \boldsymbol{\beta} + \boldsymbol{\varepsilon}, \qquad \hat{\boldsymbol{\beta}} = (\mathbf{X}_z^\top \mathbf{X}_z)^{-1} \mathbf{X}_z^\top \mathbf{y}_z$$
   dengan *adjusted* $R^2$ untuk $n$ observasi dan $p$ prediktor:
   $$R^2_{\text{adj}} = 1 - (1 - R^2)\frac{n - 1}{n - p - 1}$$

4. ***Variance Partitioning* Berbasis $R^2_{\text{adj}}$:**
   Misalkan $R^2_{\text{adj,full}}$ adalah model penuh ($\text{SPI-3}, \text{VPD}, \text{TVDI}, \text{VHI}$), $R^2_{\text{adj,met}}$ adalah sub-model meteorologis ($\text{SPI-3}, \text{VPD}$), dan $R^2_{\text{adj,surf}}$ adalah sub-model permukaan ($\text{TVDI}, \text{VHI}$):
   $$[a]\;\text{Met. Murni} = R^2_{\text{adj,full}} - R^2_{\text{adj,surf}}$$
   $$[c]\;\text{Perm. Murni} = R^2_{\text{adj,full}} - R^2_{\text{adj,met}}$$
   $$[b]\;\text{Bersama} = R^2_{\text{adj,met}} + R^2_{\text{adj,surf}} - R^2_{\text{adj,full}}$$
   $$[d]\;\text{Residual} = 1 - R^2_{\text{adj,full}}$$

   Klasifikasi dominansi spasial pada setiap piksel $20\text{ m}$ ditetapkan sebagai:
   - **Lemah** jika $R^2_{\text{adj,full}} < 0,15$ atau seluruh fraksi positif bernilai $0$;
   - **Dominan Met. Murni $[a]$**, **Bersama $[b]$**, atau **Perm. Murni $[c]$** berdasarkan nilai $\arg\max(\max(a,0),\,\max(b,0),\,\max(c,0))$ ketika $R^2_{\text{adj,full}} \ge 0,15$.

---

## 3. Metode Penelitian (Arsitektur *Pipeline* Modular)

| Tahap | Sel | Proses Utama & Optimasi Memori | Keluaran Utama |
| :--- | :--- | :--- | :--- |
| Penapisan Vegetasi | Sel 2 | ESA WorldCover v200 (2021), mask kelas 10, 20, 95; staging & deteksi `FAILED` | `Mask_Vegetasi_WorldCover*.tif` (2 pita) |
| Komposit S2 | Sel 3.0–3.6 | Ekspor tahunan 10 pita spektral + 3 sudut ($\text{SZA}, \text{VZA}, \text{RAA}$), grid $20\text{ m}$ | `S2_YYYY_SSS*.tif` (13 pita) |
| Indeks Kekeringan | Sel 5.0–5.6 | Ekspor tahunan $\text{SPI-3}, \text{VPD}, \text{TVDI}, \text{VHI}$ pada grid $500\text{ m}$ | `Drought_YYYY_SSS*.tif` (4 pita) |
| Pemodelan PINN | Sel 7 | Pelatihan 4 model musiman ($\text{DJF}, \text{MAM}, \text{JJA}, \text{SON}$) pada data sintetis PROSAIL | `PINN_PROSAIL_*.pt` |
| Inferensi Spasial | Sel 8.0–8.6 | Eksekusi per tahun, *windowed* $512 \times 512$, statistik Chan, kompresi LZW di `/tmp/` | `PROSAIL_PINN_YYYY_SSS.tif` (4 pita) |
| Validasi GEDI | Sel 9 | Pencocokan spasial-musiman NASA GEDI L2B ($\text{PAI}$) terhadap `PROSAIL_PINN` | `02_hasil_pencocokan_gedi_vs_pinn.csv` |
| Statistik & Spasial | Sel 12.0–12.5 | Tabular regional ($n=20$); spasial grid $20\text{ m}$ via `WarpedVRT` per variabel (`LAI`, `Cab`, `Cw`) | Peta $r$, peta VP $20\text{ m}$, CSV ringkasan |
| Audit Integritas | Sel 13 | Audit berjendela $512 \times 512$, cek $\text{NaN}/\text{Inf}$, rentang fisik lunak, konsistensi grid | `13_audit_*.csv` & `.png` |

---

## 4. Ringkasan Hasil Utama

### 4.1 Tutupan Lahan AOI Kabupaten Agam (Sel 2)

- **Total luas AOI:** $222.470,98\text{ ha}$
- **Vegetasi dianalisis (kelas 10 & 20):** $182.816,10\text{ ha}$ ($82,18\%$: Tutupan Pohon $82,07\%$, Semak Belukar $0,10\%$, Mangrove $0\%$)
- **Non-vegetasi dimask keluar:** $39.654,88\text{ ha}$ ($17,82\%$: Pertanian $6,94\%$, Padang Rumput $4,57\%$, Badan Air $4,55\%$, Terbangun $1,69\%$, lainnya $0,08\%$)

### 4.2 Akurasi Model Sintetis PINN (Sel 7) vs. Validasi NASA GEDI L2B (Sel 9)

| Musim | $LAI$ $R^2$ | $LAI$ RMSE ($\text{m}^2/\text{m}^2$) | $C_{ab}$ $R^2$ | $C_{ab}$ RMSE ($\mu\text{g}/\text{cm}^2$) | $C_w$ $R^2$ | $C_w$ RMSE ($\text{cm}$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| DJF | 0,6882 | 1,1586 | 0,8651 | 7,4974 | 0,8694 | 0,0043 |
| MAM | 0,7043 | 1,1294 | 0,8521 | 7,7451 | 0,8562 | 0,0044 |
| JJA | 0,6959 | 1,1613 | 0,8608 | 7,5440 | 0,8647 | 0,0044 |
| SON | 0,6940 | 1,1463 | 0,8537 | 7,6875 | 0,8668 | 0,0043 |

- **Validasi independen NASA GEDI L2B PAI ($n = 21.756$):** $r = 0,1122$ ($p = 7,166 \times 10^{-62}$), $r^2 = 0,0126$, $R^2_{1:1} = -0,5387$, $\text{RMSE} = 2,3594\text{ m}^2/\text{m}^2$, $\text{MAE} = 1,8960\text{ m}^2/\text{m}^2$, $\text{Bias} = -1,2338\text{ m}^2/\text{m}^2$.

### 4.3 Regresi Berganda Terstandarisasi & *Variance Partitioning* (Sel 12.1 & Sel 12.5)

- **VIF prediktor kekeringan:** $\text{SPI-3} = 1,2180$; $\text{VPD} = 1,3110$; $\text{TVDI} = 1,5130$; $\text{VHI} = 1,6170$ (seluruhnya rendah, $< 5$).
- **Regional ($n = 20$):** Hanya model $C_{ab}$ yang memiliki daya jelas positif ($R^2_{\text{adj}} = 0,4154$), dengan koefisien positif signifikan secara simultan terhadap $\text{SPI-3}$ ($\beta = +0,5322$), $\text{VPD}$ ($\beta = +0,5245$), dan $\text{TVDI}$ ($\beta = +0,6024$) serta fraksi bersama $[b] = -0,0735$ (*statistical suppression*). Model $LAI$ ($R^2_{\text{adj}} = -0,1247$) dan $C_w$ ($R^2_{\text{adj}} = -0,0118$) tidak signifikan.
- **Spasial grid $20\text{ m}$ ($N = 4.262.820$ piksel):**

| Variabel Tajuk | Median $R^2_{\text{adj}}$ | Lemah ($<0,15$) (%) | Met. Murni $[a]$ (%) | Bersama $[b]$ (%) | Perm. Murni $[c]$ (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $LAI$ | 0,0295 | 71,66 | 13,88 | 1,61 | 12,84 |
| $C_{ab}$ | 0,0545 | 65,37 | 19,32 | 3,25 | 12,07 |
| $C_w$ | -0,0185 | 79,37 | 8,77 | 1,49 | 10,37 |

### 4.4 Ringkasan Audit Integritas & Kualitas Data (Sel 13)

- **Status file (total 108):** `OK = 86`, `WARN_RANGE = 22`, `KRITIS = 0`.
- **Konsistensi grid $20\text{ m}$:** Seragam (`2499x4304 px`, `EPSG:4326`, resolusi `0.000179663°`).
- **Nilai tak hingga (`Inf`):** NIHIL (`0`).
- **Folder `GEE_PROSAIL_STAGING`:** Bersih (`0` file tertinggal).
- **Temuan peringatan (`WARN_RANGE`):** 10 file komposit Sentinel-2 (`max` reflektansi hingga $1,7732$ pada B2 `S2_2022_DJF`) dan 12 file `PROSAIL_PINN` (`Physics_Recon_RMSE` di luar rentang lunak di piksel ekstrem). Seluruh 22 file peringatan terjadi pada **2022–2025** bertepatan dengan transisi *Processing Baseline* 04.00 ESA (25 Januari 2022), dengan 0 peringatan pada 2021.

---

## 5. Pembahasan Kritis dan Keterbatasan

1. **Arah koefisien positif simultan pada $C_{ab}$:** Selama 2021–2025 tidak terjadi kekeringan meteorologis sedang ($\text{SPI-3}$ minimum $-0,7421$; $\text{VPD}$ $0,2662\text{–}0,4773\text{ kPa}$). Peningkatan $C_{ab}$ selalu memuncak pada musim JJA bersamaan dengan $\text{TVDI}$ dan sudut iluminasi tertinggi ($\text{SZA}, \text{RAA}$), sehingga hubungan positif $C_{ab}$ terhadap $\text{VPD}$ dan $\text{TVDI}$ mencerminkan *confounding* musiman dan *statistical suppression* ($[b] = -0,0735$), bukan respons stres kekeringan murni.
2. **Dampak validasi lemah GEDI L2B:** Nilai bias negatif ($-1,2338\text{ m}^2/\text{m}^2$) dan $R^2_{1:1} = -0,5387$ dipicu oleh perbedaan definisi PAI (termasuk komponen kayu) vs. LAI hijau, saturasi optik pada hutan lebat, serta kompleksitas lereng vulkanik Kabupaten Agam. Nilai absolut LAI saat ini belum layak untuk perhitungan karbon/biomassa operasional tanpa kalibrasi lapangan.
3. **Keterbatasan resolusi silang `WarpedVRT` ($500\text{ m} \to 20\text{ m}$):** Proyeksi virtual dari raster kekeringan $500\text{ m}$ (CHIRPS $\sim 5,5\text{ km}$; ERA5-Land $\sim 9\text{ km}$) ke grid $20\text{ m}$ tidak menambah informasi iklim mikro per $20\text{ m}$. Variasi halus spasial pada peta $20\text{ m}$ terutama merefleksikan respons lokal tajuk dan derau radiometrik.
4. **Rekomendasi utama:** Terapkan pemangkasan reflektansi ekstrem ($> 1,0$) dan verifikasi `BOA_ADD_OFFSET` pasca-PB 04.00 sebelum inferensi PINN, lakukan validasi *in-situ* dengan *hemispherical photography*, satukan model PINN lintas musim dengan fitur sudut kontinu, serta tambahkan analisis *deseasonalization* dan *lag-1/lag-2* kuartal.
