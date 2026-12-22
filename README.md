<div align="center">

# Forestry_RS
### Remote Sensing, Forestry, Climatology & Deep Learning Research Portfolio

[![Live WebGIS](https://img.shields.io/badge/Live_WebGIS-Interactive_App-00F2FE?style=for-the-badge&logo=googleearth&logoColor=white)](https://rrdaks23.github.io/Forestry_RS/)
[![GitHub Repo](https://img.shields.io/badge/GitHub-Forestry__RS-181717?style=for-the-badge&logo=github)](https://github.com/rrdaks23/Forestry_RS)

</div>

## 📌 Ringkasan Repositori

**Forestry_RS** merupakan repositori komprehensif yang mengintegrasikan pemodelan Penginderaan Jauh (Remote Sensing), Ilmu Kehutanan, Klimatologi, Machine Learning/Deep Learning, dan Google Earth Engine (GEE) untuk analisis ekosistem hutan dan pesisir di Indonesia.

```mermaid
graph LR
    A[Data Satelit Multi-Sensor<br/>Sentinel-1/2, Landsat, GEDI, DEM] --> B[Google Earth Engine & Cloud Computing]
    B --> C[Machine Learning & PINN Modeling]
    C --> D[Analisis Biofisik, Karbon, & Trofik]
    D --> E[WebGIS & Kartografi Interaktif]
```

## 📑 Daftar Modul & Notebook Penelitian

| No | Modul & Judul Riset | Lokasi & Sensor | Ringkasan Kajian | Akses Colab |
| :-: | :--- | :--- | :--- | :-: |
| 01 | **01_Mangrove_Angke**<br/>_Pemetaan Baseline & Desain Plot Sampling Mangrove Angke_ | **Angke, Jakarta**<br/>Sentinel-1/2, GEE | Baseline 48,38 ha mangrove Angke; evaluasi Hybrid CAE-cLHS vs K-Means/GMM untuk sampling plot 20x20m. | [<img src="https://colab.research.google.com/assets/colab-badge.svg"/>](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| 02 | **02_Benteng_Ekologis**<br/>_Evaluasi Efektivitas TN Gunung Leuser (2019–2025)_ | **TN Gunung Leuser, Aceh-Sumut**<br/>Landsat 8/9, Sentinel-1/2, VIIRS | Evaluasi fungsi TNGL sebagai penyimpan karbon (+7,38 Ton/Ha) & pendingin mikro (-5,29°C) via Welch t-test & RF/LSTM. | [<img src="https://colab.research.google.com/assets/colab-badge.svg"/>](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| 03 | **03_Biomass_Modelling**<br/>_Pemodelan Biomassa Atas Permukaan (AGB)_ | **Sumatera Barat**<br/>Sentinel-1/2, ESA CCI AGB | Regresi Random Forest 500 pohon berbasis GEE & ESA CCI AGB 2020 untuk pemetaan dinamika biomassa 2021–2025. | [<img src="https://colab.research.google.com/assets/colab-badge.svg"/>](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |
| 04 | **04_PROSAIL_PINN**<br/>_Inversi RTM PROSAIL Berbasis PINN & Sentinel-2_ | **Kabupaten Agam, Sumbar**<br/>Sentinel-2, GEDI, CHIRPS, ERA5 | Inversi fisika PROSAIL via PINN kuartalan (LAI, Cab, Cw) terhadap stres kekeringan & validasi 21.756 shot GEDI L2B. | [<img src="https://colab.research.google.com/assets/colab-badge.svg"/>](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/04_Pemodelan%20Transfer%20Radiatif%20PROSAIL.ipynb) |
| 05 | **05_Trofik_TNGC**<br/>_Analisis Fragmentasi Rantai Makanan TNGC_ | **TN Gunung Ciremai, Jabar**<br/>Dynamic World, CHIRPS, GBIF, BIG | SDM Spatial Block CV gilda trofik, pemetaan 7.377 ha Dry-Season Refugia & kode mismatch biner (111 vs 110). | [<img src="https://colab.research.google.com/assets/colab-badge.svg"/>](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/05_Pemodelan_Fragmentasi_Rantai_Makanan_TNGC.ipynb) |

## 🖼️ Galeri Visualisasi Utama

![01 Mangrove Angke](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_01.png)
![02 Benteng Ekologis TNGL](docs/assets/02_benteng_ekologis/02_benteng_ekologis_01.png)
![04 Radiative Transfer PROSAIL](docs/assets/04_pemodelan_transfer_radiatif_prosail/04_pemodelan_transfer_radiatif_prosail_auto_02.png)
![05 Fragmentasi Trofik TNGC](docs/assets/05_pemodelan_fragmentasi_rantai_makanan_tngc/05_pemodelan_fragmentasi_rantai_makanan_tngc_auto_01.png)

---
**Penyusun & Pengembang:**  
**Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23))  
*Pakar Remote Sensing, Kehutanan, Klimatologi, & WebGIS Developer*
