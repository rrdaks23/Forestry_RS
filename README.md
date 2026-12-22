<div align="center">

# Forestry_RS: Remote Sensing & Geospatial Intelligence for Tropical Forest Ecology

[![WebGIS Platform](https://img.shields.io/badge/WebGIS-Live%20Platform-2ea44f?style=for-the-badge&logo=google-earth&logoColor=white)](https://rrdaks23.github.io/Forestry_RS/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![GEE Enabled](https://img.shields.io/badge/Google%20Earth%20Engine-API-brightgreen?style=for-the-badge&logo=googlecloud&logoColor=white)](https://earthengine.google.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

Repositori komputasi geospasial tingkat lanjut berbasis **Google Earth Engine (GEE)**, integrasi **Machine Learning / Deep Learning**, dan pemodelan biofisik transfer radiatif kanopi hutan tropis Indonesia.

[Explore Live WebGIS](https://rrdaks23.github.io/Forestry_RS/) • [Laporkan Isu](https://github.com/rrdaks23/Forestry_RS/issues)

</div>

---

## Alur Pemrosesan Geospasial

```mermaid
graph LR
    A[Data Satelit: S1, S2, Landsat, GEDI] --> B[GEE Cloud Pre-processing & Masking]
    B --> C[Indeks Spektral & Biofisik]
    C --> D[Machine Learning & Physics Inversion]
    D --> E[Validasi Statistik & Lidar GEDI]
    E --> F[WebGIS & Kartografi Terstandarisasi]
```

---

## Katalog Modul & Notebook Penelitian

| No | Modul Riset | Lokasi & Sensor | Fokus & Metodologi Utama | Akses Interaktif |
|:--:|:---|:---|:---|:--:|
| 1 | [01_Mangrove_Angke.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) | Suaka Margasatwa Muara Angke, Jakarta<br>`Sentinel-2 MSI`, `Sentinel-1 SAR` | Ekstraksi Mangrove Vegetation Index (MVI), zonasi kerapatan tajuk NDVI, desain sampling petak ukur 20x20 m, komputasi GEE. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| 2 | [02_Benteng_ekologis.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) | Taman Nasional Gunung Leuser, Aceh & Sumut<br>`Landsat 8/9`, `Sentinel-1/2`, `GEDI`, `VIIRS`, `NASADEM` | Evaluasi efektivitas kawasan lindung vs buffer 100 km (2019–2025). Estimasi karbon Random Forest (R²=0.999), mitigasi LST (-5.29°C), LSTM deret waktu, Welch t-test 574 titik. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| 3 | [03_Biomass_Modelling.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) | Provinsi Sumatera Barat<br>`Sentinel-2`, `Sentinel-1 SAR`, `ESA CCI Biomass` | Pemodelan Above Ground Biomass (AGB) multitemporal (2021 vs 2025) menggunakan Random Forest Regressor 500 pohon berbasis integrasi optik dan radar. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |
| 4 | [04_Pemodelan Transfer Radiatif PROSAIL.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/04_Pemodelan%20Transfer%20Radiatif%20PROSAIL.ipynb) | Kabupaten Agam, Sumatera Barat<br>`Sentinel-2 L2A`, `NASA GEDI L2B`, `CHIRPS`, `ERA5-Land`, `MODIS` | Inversi Physics-Informed Neural Network (PINN) model PROSAIL untuk ekstraksi LAI, Cab, Cw kuartalan (20 kuartal). Uji respons kekeringan dan variance partitioning. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/04_Pemodelan%20Transfer%20Radiatif%20PROSAIL.ipynb) |

---

## Visualisasi Pilihan & Galeri Analisis

### 01. Pemantauan Ekosistem Mangrove Angke
![01_Mangrove_Angke — Output Grafik #01](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_01.png)
*Gambar 1: Pola sebaran spektral dan kerapatan vegetasi mangrove pesisir Jakarta Utara.*

### 02. Evaluasi Efektivitas Ekologis TN Gunung Leuser (2019–2025)
![02_Benteng_ekologis — Visualisasi #01](docs/assets/02_benteng_ekologis/02_benteng_ekologis_01.png)
*Gambar 2: Pemetaan neraca karbon, anomali suhu permukaan LST, dan tutupan hutan bentang alam Leuser.*

### 03. Pemodelan Dinamika Biomassa Sumatera Barat
![03_Biomass_Modelling — Output Grafik #01](docs/assets/03_biomass_modelling/03_biomass_modelling_auto_01.png)
*Gambar 3: Prediksi dan komparasi stok biomassa di atas permukaan tanah (AGB) multitemporal.*

### 04. Inversi Biofisik PROSAIL-PINN Kabupaten Agam
![04_Pemodelan Transfer Radiatif PROSAIL — Output Grafik #02](docs/assets/04_pemodelan_transfer_radiatif_prosail/04_pemodelan_transfer_radiatif_prosail_auto_02.png)
*Gambar 4: Estimasi parameter LAI, klorofil kanopi (Cab), dan kadar air (Cw) berbanding indikator iklim.*

---

## Pengembang & Peneliti Utama

**Harun Al Rasyid (@rrdaks23)**  
Departemen Manajemen Hutan, Fakultas Kehutanan dan Lingkungan, IPB University  
Spesialisasi: Penginderaan Jauh Hutan Tropis, Geocomputation, Machine Learning Geospasial, dan WebGIS.
