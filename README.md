<div align="center">
  <h1>🌲 Forestry_RS — Remote Sensing & WebGIS Portfolio</h1>
  <p><strong>Platform Pemodelan Spasial Kehutanan, Ekologi Mangrove, dan Dynamic Carbon Baseline Modeling</strong></p>
  
  <p>
    <a href="https://rrdaks23.github.io/Forestry_RS/">
      <img src="https://img.shields.io/badge/🌐_Live_WebGIS-Dashboard_Interactive-blue?style=for-the-badge&logo=googlemaps" alt="Live WebGIS Dashboard" />
    </a>
    <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/Google_Earth_Engine-GEE-28A745?style=for-the-badge&logo=google-earth" alt="GEE" />
    <img src="https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter" />
  </p>
</div>

---

## 📌 Ringkasan Portofolio
**Forestry_RS** merupakan repositori riset dan pengembangan pemodelan spasial penginderaan jauh (*Forest Remote Sensing*), pemetaan ekologi pesisir, serta estimasi biomassa dan dinamika karbon berbasis *cloud-computing* Google Earth Engine (GEE), algoritma Machine Learning (Random Forest), dan Deep Learning (Convolutional Autoencoder).

## 🔄 Alur Metodologi & Analisis Spasial
```mermaid
graph LR
    A[Citra Satelit Sentinel-1 SAR & Sentinel-2 SR] --> B[Google Earth Engine Filtering & Cloud Masking]
    B --> C[Ekstraksi Indeks Vegetasi MVI / NDVI / EVI]
    C --> D[Pemodelan Machine Learning & Deep Learning]
    D --> E[Estimasi Biomassa AGB & Klasifikasi Kerapatan]
    E --> F[Dashboard WebGIS Interaktif & Laporan Analisis]
```

## 🔬 Daftar Proyek Riset
| No | Judul Proyek & File | Lokasi & Sensor | Metodologi Kunci | Colab Badge |
|---|---|---|---|---|
| 1 | [01_Mangrove_Angke.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) | Suaka Margasatwa Muara Angke, Jakarta <br> `Sentinel-2`, `Sentinel-1 SAR` | Mangrove Vegetation Index (MVI), Klasifikasi NDVI, PyTorch Convolutional Autoencoder | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| 2 | [02_Benteng_ekologis.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) | Pesisir Banten & Taman Nasional Ujung Kulon <br> `Sentinel-2`, `DEM SRTM` | Analisis Spasial Multi-Kriteria, Delineasi Zona Penyangga Benteng Ekologis | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| 3 | [03_Biomass_Modelling.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) | Sumatera Barat <br> `Sentinel-2`, `Sentinel-1 SAR`, `ESA CCI AGB` | Machine Learning Random Forest Regressor (500 Trees), Paired T-Test & Wilcoxon Test | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |

## 🖼️ Galeri Pratinjau Output Analisis
| Visualisasi Mangrove Angke | Visualisasi Benteng Ekologis | Visualisasi Biomassa Karbon |
|:---:|:---:|:---:|
| ![Mangrove Angke](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_01.png) | ![Benteng Ekologis](docs/assets/02_benteng_ekologis/02_benteng_ekologis_01.png) | ![Biomass Modelling](docs/assets/03_biomass_modelling/03_biomass_modelling_auto_01.png) |

---

## ✍️ Penulis & Peneliti
**Harun Al Rasyid (@rrdaks23)**  
*Forest Remote Sensing, GIS, Mangrove Ecology & Carbon/Biomass Modeling Specialist*  
🌐 **WebGIS Dashboard:** [https://rrdaks23.github.io/Forestry_RS/](https://rrdaks23.github.io/Forestry_RS/)
