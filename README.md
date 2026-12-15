<div align="center">

# 🌲 Forestry_RS: Penginderaan Jauh & Pemodelan Spasial Kehutanan

**Repositori Komprehensif Analisis Ekosistem Hutan, Mangrove, dan Biomassa Berbasis Google Earth Engine, Machine Learning, dan Deep Learning**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Google Earth Engine](https://img.shields.io/badge/Google%20Earth%20Engine-API-green.svg?logo=google-earth)](https://earthengine.google.com/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg?logo=jupyter)](https://jupyter.org/)
[![WebGIS Dashboard](https://img.shields.io/badge/Live-WebGIS%20Dashboard-brightgreen.svg?style=for-the-badge&logo=leaflet)](https://rrdaks23.github.io/Forestry_RS/)

<p align="center">
  <a href="https://rrdaks23.github.io/Forestry_RS/">
    <img src="https://img.shields.io/badge/🚀_Buka_WebGIS_Interactive_Dashboard-007ACC?style=for-the-badge&logoColor=white" alt="WebGIS Dashboard" />
  </a>
</p>

</div>

---

## 📌 Ringkasan Repositori
**Forestry_RS** adalah repositori riset yang dirancang untuk mengintegrasikan teknologi penginderaan jauh (*remote sensing*), *Geographic Information System* (GIS), serta kecerdasan buatan (*Machine Learning* dan *Deep Learning*) dalam memantau dinamika ekosistem hutan dan kawasan pesisir di Indonesia. Riset ini mencakup ekstraksi struktur vegetasi mangrove pesisir Jakarta, pemetaan benteng ekologis koridor kawasan konservasi, serta estimasi simpanan biomassa di atas permukaan (*Above Ground Biomass*) tingkat kabupaten/kota.

---

## 🔄 Alur Pemrosesan Spasial & Pemodelan

```mermaid
graph LR
    A[Citra Satelit Multi-Sensor<br>Sentinel-2 & Sentinel-1 SAR] --> B[Pra-pemrosesan Cloud Masking & Filtering GEE]
    B --> C[Perhitungan Indeks Vegetasi<br>NDVI, EVI, MVI]
    C --> D1[Klasifikasi & Feature Stacking TIF]
    C --> D2[Integrasi Data Biomassa ESA CCI]
    D1 --> E1[Deep Learning Autoencoder<br>Ekstraksi Fitur Spasial Mangrove]
    D2 --> E2[Machine Learning Random Forest<br>500 Trees Regressor]
    E1 --> F[Visualisasi & WebGIS Dashboard Interaktif]
    E2 --> F
```

---

## 📚 Daftar Notebook & Proyek Riset

| No | Notebook | Lokasi & Sensor | Ringkasan Metodologi | Akses Interactive Colab |
|---|---|---|---|---|
| 1 | [`01_Mangrove_Angke.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) | **SM Muara Angke, Jakarta**<br>• Sentinel-2 SR<br>• Sentinel-1 SAR GRD | Kombinasi MVI (Mangrove Vegetation Index) & NDVI untuk klasifikasi kerapatan tajuk, integrasi polarisasi SAR (VV, VH, VH-VV), serta ekstraksi fitur non-linear menggunakan Convolutional Autoencoder (PyTorch). | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| 2 | [`02_Benteng_ekologis.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) | **Kawasan Konservasi & Koridor Ekologis**<br>• Sentinel-2 Multi-spectral | Analisis zonasi fungsi lindung ekologis, pemetaan tingkat fragmentasi habitat, serta evaluasi ambang batas koridor keanekaragaman hayati. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| 3 | [`03_Biomass_Modelling.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) | **Kabupaten/Kota Sumatera Barat**<br>• Sentinel-2 SR<br>• Sentinel-1 SAR<br>• ESA CCI Biomass | Pemodelan regresi biomassa *Above Ground Biomass* (AGB) menggunakan Random Forest (500 trees) berbasis data ESA CCI 2020, disertai uji beda paired t-test & Wilcoxon (2021 vs 2025). | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |

---

## 📸 Galeri Hasil Analisis Spasial

### 🌿 Ekosistem Mangrove Muara Angke
![01_Mangrove_Angke — Output Grafik #01](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_01.png)
*Grafik 1: Distribusi dan Profil Statistik Indeks Vegetasi Mangrove (NDVI & MVI) di Suaka Margasatwa Muara Angke.*

![01_Mangrove_Angke — Output Grafik #02](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_02.png)
*Grafik 2: Matriks Korelasi Polarisasi Sentinel-1 SAR (VV & VH) Terhadap Kerapatan Tajuk Mangrove.*

![01_Mangrove_Angke — Output Grafik #03](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_03.png)
*Grafik 3: Hasil Evaluasi Reconstruction Loss pada Arsitektur Convolutional Autoencoder PyTorch.*

![01_Mangrove_Angke — Output Grafik #04](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_04.png)
*Grafik 4: Profil Spasial Plot Sampel Kerapatan Mangrove 20x20m pada Batas Aset UTM Zone 48S.*

![01_Mangrove_Angke — Output Grafik #06](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_06.png)
*Grafik 5: Visualisasi Distribusi Kelas Kerapatan Mangrove (Jarang, Sedang, Lebat).*

### ⚖️ Pemodelan Biomassa & Perubahan Karbon Sumatera Barat
![03_Biomass_Modelling — Output Grafik #01](docs/assets/03_biomass_modelling/03_biomass_modelling_auto_01.png)
*Grafik 6: Perbandingan Rata-rata Cadangan Biomassa (2021 vs 2025) & Distribusi Selisih Perubahan Simpanan Biomassa (Mg/ha) Per Kabupaten/Kota.*

---

## 👤 Penulis & Kontributor

Developed with ❤️ by **Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23))
*Forest Remote Sensing, GIS, & Spatial Carbon Modelling Enthusiast*
