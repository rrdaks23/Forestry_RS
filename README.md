<div align="center">

# Forestry_RS: Penginderaan Jauh Kehutanan & Geospasial Tropis

[![GitHub Pages](https://img.shields.io/badge/WebGIS-Live%20Demo-2ea44f?style=for-the-badge&logo=github)](https://rrdaks23.github.io/Forestry_RS/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)](https://python.org)
[![Google Earth Engine](https://img.shields.io/badge/Google%20Earth%20Engine-API-brightgreen?style=for-the-badge&logo=googleearthengine)](https://earthengine.google.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

Repositori riset komprehensif analisis penginderaan jauh kehutanan tropis, pemodelan biofisik, transfer radiatif kanopi, cadangan karbon, dan dinamika iklim mikro berbasis Google Earth Engine, Machine Learning, dan Deep Learning.

[🚀 Kunjungi Portal Interaktif WebGIS](https://rrdaks23.github.io/Forestry_RS/)

</div>

---

## 🗺️ Alur Kerja Riset & Metodologi

```mermaid
graph LR
    A[Citra Satelit Multi-Sensor<br/>Sentinel-1/2, Landsat 8/9, GEDI, MODIS] --> B[Pra-pemrosesan Cloud & GEE<br/>Harmonized SR, Masking Awan, QA60/SCL]
    B --> C[Ekstraksi Parameter Biofisik<br/>MVI, NDVI, EVI, LST, PROSAIL PINN]
    C --> D[Pemodelan Geospasial & AI<br/>Random Forest, Regresi Berganda, LSTM]
    D --> E[Validasi & Uji Statistik<br/>Welch t-test, In-situ GEDI, Variance Partitioning]
    E --> F[Diseminasi Hasil Riset<br/>WebGIS Interaktif & Kartografi Tematik]
```

---

## 📂 Daftar Modul Riset Notebook

| No | Judul & Notebook | Cakupan Wilayah & Sensor | Ringkasan Analisis | Google Colab |
| :-: | :--- | :--- | :--- | :-: |
| **01** | [01_Mangrove_Angke.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) | **Suaka Margasatwa Muara Angke, Jakarta**<br/>`Sentinel-2 MSI`, `Sentinel-1 SAR`, `GEE` | Zonasi kerapatan tajuk mangrove berbasis Mangrove Vegetation Index (MVI) dan NDVI, serta desain plot sampling berstrata 20x20 m. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| **02** | [02_Benteng_ekologis.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) | **Taman Nasional Gunung Leuser (TNGL) & Buffer 100 km**<br/>`Landsat 8/9`, `Sentinel-1/2`, `NASADEM`, `VIIRS`, `GEE` | Evaluasi efektivitas kawasan lindung sebagai benteng karbon (+12,9% stok karbon) dan penyangga termal (LST 5,29°C lebih sejuk) via uji-t Welch 574 sampel. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| **03** | [03_Biomass_Modelling.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) | **Sumatera Barat (Regional Multi-Kabupaten)**<br/>`Sentinel-2`, `Sentinel-1 SAR`, `ESA CCI Biomass`, `GEE` | Pemodelan Machine Learning Random Forest (500 trees) untuk estimasi dinamis Above Ground Biomass (AGB) dan neraca loss/gain biomassa 2021–2025. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |
| **04** | [4_Model Transfer Radiatif PROSAIL.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/4_Model%20Transfer%20Radiatif%20PROSAIL.ipynb) | **Kabupaten Agam, Sumatera Barat**<br/>`Sentinel-2 L2A`, `NASA GEDI L2B`, `CHIRPS`, `ERA5-Land`, `MODIS` | Inversi model fisik PROSAIL menggunakan Physics-Informed Neural Network (PINN) untuk estimasi LAI, Cab, dan Cw serta responsnya terhadap indeks kekeringan. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/4_Model%20Transfer%20Radiatif%20PROSAIL.ipynb) |

---

## 🖼️ Galeri Visualisasi & Hasil Analisis

### 1. Dinamika Ekologis TNGL & Benteng Iklim Mikro
![Dinamika Hutan dan LST TNGL](docs/assets/02_benteng_ekologis/02_benteng_ekologis_01.png)
*Gambar 1: Evaluasi efektivitas Taman Nasional Gunung Leuser dan zona penyangga 100 km (2019–2025).*

### 2. Inversi Biofisik PROSAIL & Pemantauan Kekeringan Hutan Tropis
![Inversi PROSAIL PINN](docs/assets/4_model_transfer_radiatif_prosail/4_model_transfer_radiatif_prosail_auto_02.png)
*Gambar 2: Hasil estimasi parameter biofisik tajuk (LAI, Cab, Cw) menggunakan Physics-Informed Neural Network di Kabupaten Agam.*

### 3. Pemantauan Mangrove Muara Angke
![Pemantauan Mangrove Angke](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_01.png)
*Gambar 3: Klasifikasi kerapatan tajuk dan MVI pada ekosistem mangrove Muara Angke.*

---

## 👤 Peneliti & Kontributor

Dikembangkan oleh **Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23))  
Departemen Manajemen Hutan, Fakultas Kehutanan dan Lingkungan, Institut Pertanian Bogor (IPB University).
