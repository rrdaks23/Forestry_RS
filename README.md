<div align="center">

# Forestry_RS
### Analisis Penginderaan Jauh & Pemodelan Geospasial Kehutanan Tropis Lanjut

[![WebGIS](https://img.shields.io/badge/Live_WebGIS-Interactive_Explorer-123524?style=for-the-badge&logo=leaflet&logoColor=white)](https://rrdaks23.github.io/Forestry_RS/)
[![Google Earth Engine](https://img.shields.io/badge/Google_Earth_Engine-Cloud_Computing-blue?style=for-the-badge&logo=googleearthengine&logoColor=white)](https://earthengine.google.com/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)

Repositori ini berisi serangkaian modul komputasi cloud geospasial berbasis Google Earth Engine (GEE), Machine Learning, Deep Learning, dan Radiative Transfer Models (RTM) fisika untuk memantau ekosistem hutan tropis Indonesia, dinamika cadangan karbon, ketahanan iklim mikro, serta respons kekeringan kanopi.

</div>

---

### Diagram Alur Kerja Repositori

```mermaid
graph LR
    A[Citra Multi-Sensor: Sentinel-1/2, Landsat, MODIS, GEDI] --> B[Pemrosesan Komputasi Awan Google Earth Engine]
    B --> C1[01. Pemetaan Mangrove MVI & Kerapatan Tajuk]
    B --> C2[02. Evaluasi Benteng Ekologis TNGL 2019-2025]
    B --> C3[03. Pemodelan Biomassa RF Multi-Sensor Sumbar]
    B --> C4[04. Inversi RTM PROSAIL-PINN & Cek Cekaman]
    C1 --> D[Platform Interaktif WebGIS Leaflet & Visualisasi]
    C2 --> D
    C3 --> D
    C4 --> D
```

---

### Daftar Modul & Buku Kerja (Notebooks)

| No | Modul / Notebook | Wilayah Kajian & Sensor | Ringkasan Analisis & Metrik Kunci | Eksekusi Cloud |
| :---: | :--- | :--- | :--- | :---: |
| **01** | [01_Mangrove_Angke.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) | **Suaka Margasatwa Muara Angke, Jakarta**<br>• Sentinel-2 SR Harmonized<br>• Sentinel-1 SAR GRD | Ekstraksi tutupan mangrove menggunakan Mangrove Vegetation Index (MVI, ambang 3.5–20.0), klasifikasi 3 strata kerapatan tajuk NDVI, desain sampling terstratifikasi 30 plot 20x20 m, serta fusi spektral-SAR penembus awan. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| **02** | [02_Benteng_ekologis.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) | **Taman Nasional Gunung Leuser (TNGL) & Buffer 100 km**<br>• Landsat 8/9, Sentinel-2, Sentinel-1 SAR<br>• NASADEM, VIIRS NTL, Hansen GFC | Evaluasi efektivitas kawasan lindung (2019–2025). Uji-t Welch 574 titik membuktikan cadangan karbon inti lebih tinggi (+7.38 Ton/Ha, p=4.07e-29) dan LST lebih sejuk 5.29°C (p=5.14e-70). Random Forest R²=0.9994, regresi spasial LST R²=0.3871, serta time-series LSTM. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| **03** | [03_Biomass_Modelling.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) | **Sumatera Barat (Seluruh Kabupaten/Kota)**<br>• Sentinel-2, Sentinel-1 SAR (VV/VH)<br>• ESA CCI Biomass 2020 (100 m) | Pemodelan regresi Machine Learning Random Forest (500 trees) untuk memprediksi Above-Ground Biomass (AGB) multitemporal (2021 vs 2025). Mengintegrasikan indeks NDVI, EVI, dan backscatter SAR untuk menghitung neraca perolehan (gain) dan kehilangan (loss) biomassa per daerah administratif. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |
| **04** | [04_Model Transfer Radiatif PROSAIL.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/04_Model%20Transfer%20Radiatif%20PROSAIL.ipynb) | **Kabupaten Agam, Sumatera Barat**<br>• Sentinel-2 L2A (20 m), NASA GEDI L2B<br>• CHIRPS (SPI-3), ERA5-Land (VPD), MODIS | Inversi RTM fisik PROSAIL berbasis PINN musiman untuk memetakan LAI, Cab, dan Cw. Variabel tajuk dihubungkan dengan indeks kekeringan via variance partitioning per piksel 20 m (N=4.262.820). Dilengkapi validasi independen 21.756 jejak GEDI L2B PAI dan audit integritas radiometrik. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/04_Model%20Transfer%20Radiatif%20PROSAIL.ipynb) |

---

### Dokumentasi Visual & Kartografis Terpilih

#### 1. Ekosistem Pesisir & Mangrove Angke
![01_Mangrove_Angke - Grafik #01](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_01.png)
![01_Mangrove_Angke - Grafik #02](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_02.png)

#### 2. Dinamika Spasial Benteng Ekologis TNGL
![02_Benteng_ekologis - Peta Tematik](docs/assets/02_benteng_ekologis/02_benteng_ekologis_01.png)
![02_Benteng_ekologis - Visualisasi Dinamika](docs/assets/02_benteng_ekologis/02_benteng_ekologis_02.png)
![02_Benteng_ekologis - Animasi Time Series](docs/assets/02_benteng_ekologis/02_benteng_ekologis_04.gif)

#### 3. Pemodelan Biomassa Berbasis Machine Learning
![03_Biomass_Modelling - Grafik Evaluasi](docs/assets/03_biomass_modelling/03_biomass_modelling_auto_01.png)

---

### Pengembang & Penulis
**Harun Al Rasyid (@rrdaks23)**  
Departemen Manajemen Hutan, Fakultas Kehutanan dan Lingkungan, IPB University.
