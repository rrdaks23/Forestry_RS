<div align="center">

# 🌲 Forestry_RS: Penginderaan Jauh & Pemodelan Geospasial Kehutanan Tropis

[![WebGIS Platform](https://img.shields.io/badge/Live_WebGIS-Interactive_Portal-10b981?style=for-the-badge&logo=leaflet&logoColor=white)](https://rrdaks23.github.io/Forestry_RS/)
[![Google Earth Engine](https://img.shields.io/badge/Google_Earth_Engine-GEE_Cloud-34d399?style=for-the-badge&logo=googleearthengine&logoColor=white)](https://earthengine.google.com/)
[![Python Deep Learning](https://img.shields.io/badge/AI_%26_Machine_Learning-PyTorch_%7C_Scikit--Learn-06b6d4?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org/)

<p align="center">
  <b>Kompendium Riset Komputasi Geospasial, Pemodelan Biofisik Kanopi, Ekologi Spasial, dan Dinamika Lanskap Hutan Tropis Indonesia Berbasis Multi-Sensor Satelit</b>
</p>

---</div>

## 🗺️ Gambaran Umum Repositori

Repositori **Forestry_RS** memadukan platform komputasi awan *Google Earth Engine* (GEE), arsitektur *Machine Learning* dan *Deep Learning*, serta data penginderaan jauh multi-sensor (Sentinel-1 SAR, Sentinel-2 MSI, Landsat 8/9, NASA GEDI LiDAR, MODIS, CHIRPS, dan ERA5-Land) untuk menyelesaikan tantangan inventarisasi, konservasi, dan mitigasi iklim pada berbagai ekosistem kritis di Indonesia.

```mermaid
graph LR
  A[Data Citra Satelit: Optik, SAR & LiDAR] --> B[Pemrosesan Komputasi Awan GEE]
  B --> C[Ekstraksi Fitur Biofisik & Lingkungan]
  C --> D[Pemodelan: ML, DL, PROSAIL PINN & SDM]
  D --> E[Validasi Statistik & In-Situ / GEDI]
  E --> F[Visualisasi Kartografis & WebGIS Portal]
```

---

## 📚 Daftar Notebook & Modul Riset

| No | Modul Riset | Lokasi Kajian & Sensor | Ringkasan Analisis & Temuan | Aksi Colab |
| :-: | :--- | :--- | :--- | :-: |
| 01 | [01_Mangrove_Angke.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) | **Kawasan Mangrove Angke, Jakarta**<br>`Sentinel-2 SR`, `Sentinel-1 SAR GRD` | Pemetaan 48,38 ha tegakan mangrove dengan MVI & NDVI. Seleksi 30 sampling plot representatif membuktikan keunggulan *Hybrid Convolutional Autoencoder-cLHS* (Composite Score 0,7500; KS-similarity 0,7081) mengatasi *class imbalance* kanopi. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| 02 | [02_Benteng_ekologis.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) | **TN Gunung Leuser & Penyangga 100 km**<br>`Landsat 8/9`, `Sentinel-1/2`, `VIIRS`, `NASADEM` | Evaluasi 2019–2025 membuktikan fungsi benteng TNGL: zona inti lebih sejuk 5,29°C (p < 10⁻⁶⁹) dan karbon lebih tinggi +7,38 Ton/Ha (p < 10⁻²⁸) dibanding zona penyangga berpenghuni 690.000 jiwa. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| 03 | [03_Biomass_Modelling.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) | **Sumatera Barat (Kabupaten/Kota)**<br>`Sentinel-2`, `Sentinel-1 SAR`, `ESA CCI AGB` | Pemodelan simpanan biomassa di atas permukaan tanah (AGB) menggunakan Random Forest Regressor (500 trees) berbasis integrasi spektral optik dan hamburan balik radar penembus awan untuk memetakan dinamika 2021–2025. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |
| 04 | [04_Pemodelan Transfer Radiatif PROSAIL.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/04_Pemodelan%20Transfer%20Radiatif%20PROSAIL.ipynb) | **Kabupaten Agam, Sumatera Barat**<br>`Sentinel-2 L2A`, `NASA GEDI L2B`, `CHIRPS`, `ERA5` | Inversi fisik PROSAIL berbasis PINN pada 20 kuartal (2021–2025) untuk estimasi LAI, klorofil Cab, dan kadar air Cw kanopi seluas 182.816 ha, diuji terhadap indeks kekeringan meteorologis dan permukaan. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/04_Pemodelan%20Transfer%20Radiatif%20PROSAIL.ipynb) |
| 05 | [05_Pemodelan_Fragmentasi_Rantai_Makanan_TNGC.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/05_Pemodelan_Fragmentasi_Rantai_Makanan_TNGC.ipynb) | **TN Gunung Ciremai & Penyangga 5 km**<br>`Dynamic World`, `DEMNAS`, `GBIF`, `CHIRPS` | Analisis gilda trofik mangsa-predator, dinamika tutupan lahan, dan identifikasi 7.377 ha Dry-Season Refugia. Sabuk elevasi 0–500 m teridentifikasi sebagai titik defisit predator terbesar akibat ekspansi lahan terbangun. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/05_Pemodelan_Fragmentasi_Rantai_Makanan_TNGC.ipynb) |

---

## 🖼️ Galeri Visualisasi Hasil Penelitian

### 1. Desain Peta Tematik Benteng Ekologis TN Gunung Leuser (2019–2025)
| Kerangka Spasial & Topografi | Dinamika Hutan & Permukiman | Rona Karbon & Termal 2019 |
| :-: | :-: | :-: |
| ![Topografi TNGL](docs/assets/02_benteng_ekologis/02_benteng_ekologis_01.png) | ![Dinamika Tutupan Lahan](docs/assets/02_benteng_ekologis/02_benteng_ekologis_02.png) | ![Baseline Karbon Termal 2019](docs/assets/02_benteng_ekologis/02_benteng_ekologis_03.png) |

| Kerapatan Kanopi NDVI 2021 | Akumulasi Karbon 2025 | Delta Dinamika Spasial 2019-2025 |
| :-: | :-: | :-: |
| ![NDVI Mid-Term 2021](docs/assets/02_benteng_ekologis/02_benteng_ekologis_05.png) | ![Karbon Terkini 2025](docs/assets/02_benteng_ekologis/02_benteng_ekologis_07.png) | ![Delta Karbon Suhu](docs/assets/02_benteng_ekologis/02_benteng_ekologis_09.png) |

### 2. Pemodelan Radiatif PROSAIL & Fragmentasi Rantai Makanan TNGC
| Validasi & Akurasi PROSAIL PINN | Dinamika Rantai Makanan TNGC | Dry-Season Refugia TNGC |
| :-: | :-: | :-: |
| ![Inversi PROSAIL PINN](docs/assets/04_pemodelan_transfer_radiatif_prosail/04_pemodelan_transfer_radiatif_prosail_auto_02.png) | ![Fragmentasi Trofik TNGC](docs/assets/05_pemodelan_fragmentasi_rantai_makanan_tngc/05_pemodelan_fragmentasi_rantai_makanan_tngc_auto_01.png) | ![Refugia Kemarau Ciremai](docs/assets/05_pemodelan_fragmentasi_rantai_makanan_tngc/05_pemodelan_fragmentasi_rantai_makanan_tngc_auto_02.png) |

---

## 👨‍💻 Kontributor & Peneliti

Pengembangan seluruh modul komputasi, analitik statistik, arsitektur pemodelan, dan penyusunan naskah penelitian dikerjakan oleh:

**Harun Al Rasyid**  
*GitHub:* [@rrdaks23](https://github.com/rrdaks23)  
*Fokus Kajian:* Penginderaan Jauh Hutan Tropis, Transfer Radiatif Biofisik, Pemodelan Habitat Satwa Liar, dan WebGIS Development.
