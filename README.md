<div align="center">

# 🌲 Forestry_RS: Remote Sensing & WebGIS for Forestry Ecosystems

[![WebGIS Platform](https://img.shields.io/badge/Live_WebGIS-Interactive_App-059669?style=for-the-badge&logo=googleearth&logoColor=white)](https://rrdaks23.github.io/Forestry_RS/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Google Earth Engine](https://img.shields.io/badge/GEE-Cloud_Computation-29A847?style=for-the-badge&logo=googleearth&logoColor=white)](https://earthengine.google.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

Repositori riset komprehensif analisis penginderaan jauh kehutanan, pemodelan biomassa, dinamika cadangan karbon, iklim mikro termal (LST), dan transfer radiatif kanopi berbasis Google Earth Engine (GEE), Python Geospatial, dan Machine/Deep Learning.

**Disusun oleh:** [Harun Al Rasyid (@rrdaks23)](https://github.com/rrdaks23)

</div>

---

## 🗺️ Alur Kerja & Arsitektur Analisis

```mermaid
graph LR
    A[Citra Satelit Multi-Sensor<br/>Sentinel-1/2, Landsat 8/9, MODIS, VIIRS] --> B[Google Earth Engine API & Python]
    B --> C{Pemrosesan & Pemodelan}
    C -->|Indeks & Machine Learning| D[Kerapatan Mangrove & Biomassa]
    C -->|Uji Komparatif & LST| E[Efektivitas Benteng Ekologis TNGL]
    C -->|PROSAIL Inversion| F[Parameter Biofisik Kanopi Tropis]
    D --> G[WebGIS Interactive Dashboard]
    E --> G
    F --> G
    G --> H[Evaluasi Kebijakan & Konservasi Hutan]
```

---

## 📚 Katalog Modul Penelitian

| No | Modul & Skrip | Lokasi Kajian & Sensor | Ringkasan Analisis & Metrik Kunci | Colab |
|:--:|:---|:---|:---|:--:|
| **01** | [`01_Mangrove_Angke.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) | **Suaka Margasatwa Muara Angke, DKI Jakarta**<br/>`Sentinel-2 MSI`, `Sentinel-1 SAR IW`, `GEE` | Klasifikasi kanopi mangrove via indeks MVI (*threshold* 3.5–20.0) dan NDVI. Stratifikasi 3 kelas kerapatan kanopi dan desain sampling 30 petak ukur lapangan otomatis (20x20 m). | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| **02** | [`02_Benteng_ekologis.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) | **Taman Nasional Gunung Leuser & Buffer 100 km, Aceh-Sumut**<br/>`Landsat 8/9`, `Sentinel-1/2`, `NASADEM`, `VIIRS`, `GFC` | Evaluasi efektivitas TNGL sebagai benteng penyangga (2019–2025). Uji-t Welch pada 574 titik membuktikan TNGL lebih dingin 5,29 °C ($p=5,14 \times 10^{-70}$) dan stok karbon lebih tinggi 7,38 Ton/Ha ($p=4,07 \times 10^{-29}$). | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| **03** | [`03_Biomass_Modelling.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) | **Kabupaten/Kota Provinsi Sumatera Barat**<br/>`Sentinel-2 MSI`, `Sentinel-1 SAR`, `ESA CCI AGB`, `GEE` | Pemodelan regresi biomassa kanopi (*Above Ground Biomass*) menggunakan Random Forest (500 *trees*) integrasi optik-SAR. Prediksi dinamika *loss* dan *gain* biomassa antar-wilayah administrasi 2021 vs 2025. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |
| **04** | [`04_Model Transfer Radiatif PROSAIL.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/04_Model%20Transfer%20Radiatif%20PROSAIL.ipynb) | **Hutan Tropis Indonesia**<br/>`PROSAIL RTM (PROSPECT+4SAIL)`, `Sentinel-2 MSI` | Simulasi dan inversi transfer radiatif berbasis fisika (*Physically-based Radiative Transfer Model*) untuk ekstraksi LAI, klorofil kanopi (Cab), dan kadar air daun (Cw) tanpa ketergantungan regresi empiris lokal. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/04_Model%20Transfer%20Radiatif%20PROSAIL.ipynb) |

---

## 🖼️ Galeri Visualisasi Hasil Kajian

### 01. Pemetaan Ekosistem Mangrove Angke
<p align="center">
  <img src="docs/assets/01_mangrove_angke/01_mangrove_angke_auto_01.png" width="48%" alt="Output Grafik 01 Angke" />
  <img src="docs/assets/01_mangrove_angke/01_mangrove_angke_auto_02.png" width="48%" alt="Output Grafik 02 Angke" />
</p>

### 02. Evaluasi Benteng Ekologis TNGL (2019–2025)
<p align="center">
  <img src="docs/assets/02_benteng_ekologis/02_benteng_ekologis_01.png" width="31%" alt="Batas & Data Pendukung TNGL" />
  <img src="docs/assets/02_benteng_ekologis/02_benteng_ekologis_02.png" width="31%" alt="Tutupan Hutan & Permukiman" />
  <img src="docs/assets/02_benteng_ekologis/02_benteng_ekologis_03.png" width="31%" alt="Rona Awal Suhu & Karbon 2019" />
</p>
<p align="center">
  <img src="docs/assets/02_benteng_ekologis/02_benteng_ekologis_04.gif" width="48%" alt="Dinamika Spasial TNGL Animasi" />
  <img src="docs/assets/02_benteng_ekologis/02_benteng_ekologis_05.png" width="48%" alt="Parameter 2025 Cadangan Karbon" />
</p>

### 03. Pemodelan Spasial Biomassa Sumatera Barat
<p align="center">
  <img src="docs/assets/03_biomass_modelling/03_biomass_modelling_auto_01.png" width="85%" alt="Output Regresi Biomassa Sumatera Barat" />
</p>

---

## 🚀 Akses Platform WebGIS Interaktif

Seluruh visualisasi interaktif, peta klasifikasi, dan metrik analitik dapat diakses secara real-time melalui [GitHub Pages Forestry_RS WebGIS](https://rrdaks23.github.io/Forestry_RS/).

```text
Forestry_RS/ 
├── 01_Mangrove_Angke.ipynb
├── 02_Benteng_ekologis.ipynb
├── 03_Biomass_Modelling.ipynb
├── 04_Model Transfer Radiatif PROSAIL.ipynb
├── docs/ (WebGIS assets & maps)
└── research/outputs/ (Raster & Vector Data)
```

---

**Kontributor Utama:**  
**Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23))  
*Remote Sensing, Forest Carbon Monitoring, & Geospatial Machine Learning Developer*
