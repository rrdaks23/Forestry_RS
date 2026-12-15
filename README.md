<div align="center">

# Forestry_RS: Remote Sensing & Forest Spatial Modelling

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Google Earth Engine](https://img.shields.io/badge/Google_Earth_Engine-GEE-28A745?style=for-the-badge&logo=googleearth&logoColor=white)](https://earthengine.google.com/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](https://jupyter.org/)
[![WebGIS Dashboard](https://img.shields.io/badge/WebGIS-Live_Dashboard-0078D4?style=for-the-badge&logo=leaflet&logoColor=white)](https://rrdaks23.github.io/Forestry_RS/)

Repositori riset penginderaan jauh kehutanan, pemodelan biomassa/karbon, ekologi mangrove, serta pemetaan koridor konservasi menggunakan integrasi citra optik multi-spektral (Sentinel-2), SAR (Sentinel-1), Machine Learning, dan Deep Learning.

[🌐 Buka Live WebGIS Dashboard](https://rrdaks23.github.io/Forestry_RS/)

</div>

---

## 📌 Alur Analisis Spasial & Pemodelan Ekologi

```mermaid
graph LR
    A[Citra Satelit Sentinel-2 & Sentinel-1 SAR] --> B[Pemrosesan & Filtering GEE]
    B --> C[Ekstraksi Indeks Vegetasi NDVI, MVI, EVI]
    C --> D1[Klasifikasi Kerapatan Tajuk Mangrove]
    C --> D2[Machine Learning Biomassa AGB Random Forest]
    C --> D3[Deep Learning Autoencoder PyTorch]
    D1 --> E[WebGIS Dashboard & Peta Interaktif]
    D2 --> E
    D3 --> E
```

---

## 📓 Daftar Notebook Riset

| No | Notebook & Repository Link | Lokasi & Sensor Satelit | Ringkasan Metode | Akses Colab |
|:---:|:---|:---|:---|:---:|
| 1 | [01_Mangrove_Angke.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) | Muara Angke, Jakarta<br>`Sentinel-2 SR`, `Sentinel-1 SAR` | Pemetaan baseline mangrove MVI (3.5–20.0), klasifikasi kerapatan NDVI, dan analisis anomali spasial PyTorch Autoencoder | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| 2 | [02_Benteng_ekologis.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) | Pesisir Jawa Barat<br>`Sentinel-2`, `Sentinel-1 SAR` | Pemetaan vegetasi benteng ekologis pesisir dan analisis zona penyangga koridor konservasi | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| 3 | [03_Biomass_Modelling.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) | Sumatra Barat<br>`Sentinel-2`, `Sentinel-1 SAR`, `ESA CCI AGB` | Pemodelan Above Ground Biomass (AGB) Machine Learning Random Forest (500 Trees) & deteksi perubahan stok karbon 2021–2025 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |

---

## 📸 Galeri Hasil Analisis Spasial

### Baseline & Kerapatan Mangrove Angke
![01_Mangrove_Angke — Output Grafik #01](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_01.png)
![01_Mangrove_Angke — Output Grafik #02](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_02.png)
![01_Mangrove_Angke — Output Grafik #03](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_03.png)
![01_Mangrove_Angke — Output Grafik #04](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_04.png)
![01_Mangrove_Angke — Output Grafik #06](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_06.png)

### Pemodelan & Dinamika Biomassa Sumatra Barat
![03_Biomass_Modelling — Output Grafik #01](docs/assets/03_biomass_modelling/03_biomass_modelling_auto_01.png)

---

## 👤 Penulis & Pengembang

**Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23))
*Forest Remote Sensing, GIS, Mangrove Ecology & Carbon Modelling Specialist*
