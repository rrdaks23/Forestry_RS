<div align="center">

# Forestry_RS
### Penginderaan Jauh Terapan Kehutanan, Pemodelan Biomassa, dan Analisis Dinamika Lanskap Tropis Berbasis Cloud Computing & AI

[![WebGIS Platform](https://img.shields.io/badge/Live_WebGIS-rrdaks23.github.io%2FForestry__RS-059669?style=for-the-badge&logo=googleearth&logoColor=white)](https://rrdaks23.github.io/Forestry_RS/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Google Earth Engine](https://img.shields.io/badge/Google_Earth_Engine-API-34A853?style=for-the-badge&logo=googleearthengine&logoColor=white)](https://earthengine.google.com/)

<p align="center">
  <strong>Repositori komprehensif riset geospasial kehutanan, pemodelan stok karbon, transfer radiatif kanopi vegetasi (PROSAIL), dan mitigasi perubahan iklim di Indonesia.</strong>
</p>

</div>

---

## 🗺️ Arsitektur Alur Kerja Sains & Komputasi

```mermaid
graph LR
    A[Multi-Sensor Satelit<br/>Sentinel-1/2, Landsat 8/9, GEDI, VIIRS] --> B[Google Earth Engine<br/>Cloud Preprocessing & Mosaicking]
    B --> C{Pemodelan & Estimasi}
    C -->|RTM Fisis| D[PROSAIL Inversion & PINN]
    C -->|Machine Learning| E[Random Forest Regressor<br/>Biomassa & Stok Karbon]
    C -->|Statistik Komparatif| F[Uji-t Welch, OLS, LSTM<br/>Iklim Mikro & Evaluasi Kawasan]
    D --> G[Validasi & WebGIS Interactive Viewer]
    E --> G
    F --> G
```

---

## 📚 Daftar Modul Riset Geospasial

| No | Notebook & Skrip | Wilayah Kajian & Sensor | Fokus & Ringkasan Metodologi | Interaktif | Akses Colab |
| :-: | :--- | :--- | :--- | :---: | :---: |
| **01** | [`01_Mangrove_Angke.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) | **Suaka Margasatwa Muara Angke, DKI Jakarta**<br/>`Sentinel-2 MSI`, `Sentinel-1 SAR` | Ekstraksi mangrove adaptif menggunakan Mangrove Vegetation Index (MVI, Baloloy et al., 2020), NDVI, stratifikasi 3 kelas kerapatan tajuk, dan desain 30 plot sampel 20x20 m. | [Peta HTML](assets/01_mangrove_angke/01_mangrove_angke_auto_05.html) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| **02** | [`02_Benteng_ekologis.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) | **Taman Nasional Gunung Leuser (TNGL) & Buffer 100 km**<br/>`Landsat 8/9`, `Sentinel-1/2`, `NASADEM`, `VIIRS` | Evaluasi efektivitas kawasan lindung (2019–2025): uji-t Welch 574 titik, stok karbon (+7.38 t/ha), pendinginan LST (-5.29 °C), Random Forest (R²=0.999), 71 GeoJSON katalog. | [Galeri Panel](#galeri-visualisasi-dan-kartografi) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| **03** | [`03_Biomass_Modelling.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) | **Kabupaten/Kota Provinsi Sumatera Barat**<br/>`ESA CCI Biomass`, `Sentinel-2`, `Sentinel-1 SAR` | Pemodelan Machine Learning Random Forest (500 trees) berbasis integrasi optik-SAR, kalibrasi ESA CCI 2020, dan pemetaan dinamika gain/loss biomassa periode 2021–2025 per wilayah administrasi. | [Grafik Output](assets/03_biomass_modelling/03_biomass_modelling_auto_01.png) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |
| **04** | [`4_Model Transfer Radiatif PROSAIL.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/4_Model%20Transfer%20Radiatif%20PROSAIL.ipynb) | **Kabupaten Agam, Sumatera Barat**<br/>`Sentinel-2`, `GEDI L2B`, `ESA WorldCover` | Inversi model fisik transfer radiatif PROSAIL & PINN lintas 20 kuartal iklim (2021–2025) untuk estimasi biofisik kanopi kanopi hutan tropis, divalidasi dengan LiDAR GEDI L2B. | [Peta HTML](assets/4_model_transfer_radiatif_prosail/4_model_transfer_radiatif_prosail_auto_01.html) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/4_Model%20Transfer%20Radiatif%20PROSAIL.ipynb) |

---

## 🖼️ Galeri Visualisasi dan Kartografi

### 1. Dinamika Ekologis TNGL & Benteng Iklim Mikro (2019–2025)
![02_Benteng_ekologis — Visualisasi #01](docs/assets/02_benteng_ekologis/02_benteng_ekologis_01.png)
![02_Benteng_ekologis — Visualisasi #02](docs/assets/02_benteng_ekologis/02_benteng_ekologis_02.png)
![02_Benteng_ekologis — Visualisasi #03](docs/assets/02_benteng_ekologis/02_benteng_ekologis_03.png)
![02_Benteng_ekologis — Visualisasi #04](docs/assets/02_benteng_ekologis/02_benteng_ekologis_04.png)

### 2. Monitoring Mangrove Muara Angke & Pemodelan PROSAIL
![01_Mangrove_Angke — Output Grafik #01](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_01.png)
![4_Model Transfer Radiatif PROSAIL — Output Grafik #02](docs/assets/4_model_transfer_radiatif_prosail/4_model_transfer_radiatif_prosail_auto_02.png)
![4_Model Transfer Radiatif PROSAIL — Output Grafik #03](docs/assets/4_model_transfer_radiatif_prosail/4_model_transfer_radiatif_prosail_auto_03.png)

---

## 👤 Penulis & Pengembang

**Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23))  
*Remote Sensing, Forestry Geoinformatics & Spatial Data Science*
