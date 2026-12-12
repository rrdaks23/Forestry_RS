<div align="center">
  <h1>🌲 Forestry_RS — Remote Sensing & WebGIS Portfolio</h1>
  <p><strong>Riset Penginderaan Jauh Kehutanan, Ekologi Mangrove, Pemodelan Biomassa/Karbon & WebGIS</strong></p>
  <p>
    <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/Google%20Earth%20Engine-4285F4?style=for-the-badge&logo=googleearthengine&logoColor=white" alt="GEE" />
    <img src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter" />
    <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch" />
  </p>
  <p>
    <a href="https://rrdaks23.github.io/Forestry_RS/" target="_blank">
      <img src="https://img.shields.io/badge/🚀_Live_WebGIS_Dashboard-Click_Here-success?style=for-the-badge&logo=github" alt="Live WebGIS" />
    </a>
  </p>
</div>

---

## 📌 Ringkasan Repositori
Repositori **Forestry_RS** berisi rangkaian riset analisis spasial, ekologi mangrove, pemodelan simpanan karbon/biomassa di atas permukaan (*Above Ground Biomass* / AGB), dan aplikasi *Deep Learning* spasial berbasis citra satelit multitemporal (**Sentinel-2 SR**, **Sentinel-1 SAR**, dan **ESA CCI AGB**).

### 🔄 Alur Pemrosesan Data & Pemodelan Spasial
```mermaid
graph LR
    A[Citra Satelit Sentinel-1 SAR & Sentinel-2] --> B[Google Earth Engine Cloud Engine]
    B --> C[Ekstraksi Fitur Spektral & Index NDVI/MVI/EVI]
    C --> D1[01 Mangrove Angke: PyTorch Autoencoder]
    C --> D2[02 Benteng Ekologis: Analisis Koridor Habitat]
    C --> D3[03 Biomass Modelling: Machine Learning Random Forest]
    D1 --> E[Output WebGIS & Peta Tematik]
    D2 --> E
    D3 --> E
```

---

## 📓 Daftar Notebook Riset

| No | Nama File / Notebook | Lokasi & Sensor Satelit | Ringkasan Metodologi | Colab Notebook |
|---|---|---|---|---|
| 01 | [`01_Mangrove_Angke.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) | Suaka Margasatwa Muara Angke, Jakarta<br>`Sentinel-2 SR`, `Sentinel-1 SAR` | Perhitungan MVI & NDVI, ekstraksi fitur Convolutional Autoencoder (PyTorch) untuk baseline kerapatan tajuk mangrove. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| 02 | [`02_Benteng_ekologis.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) | Kawasan Ekosistem Leuser, Sumatra<br>`Sentinel-2`, `Landsat 8/9` | Pemodelan zonasi benteng konservasi ekologis, fragmentasi tutupan lahan, dan analisis koridor spasial habitat. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| 03 | [`03_Biomass_Modelling.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) | Provinsi Sumatera Barat<br>`ESA CCI AGB`, `Sentinel-2`, `Sentinel-1` | Pemodelan Machine Learning Random Forest Regressor (500 Trees) untuk estimasi perubahan simpanan biomassa (2021 vs 2025). | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |

---

## 🖼️ Galeri Pratinjau Analisis

### 🌿 Baseline Mangrove & Autoencoder Muara Angke
![01_Mangrove_Angke — Output Grafik #01](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_01.png)
![01_Mangrove_Angke — Output Grafik #02](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_02.png)

### 📊 Pemodelan Biomassa & Perubahan Stok Karbon (2021–2025)
![03_Biomass_Modelling — Output Grafik #01](docs/assets/03_biomass_modelling/03_biomass_modelling_auto_01.png)

---

## 👨‍💻 Penulis & Pengembang
**Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23))
*Forest Remote Sensing, GIS Analyst, Mangrove Carbon Specialist & WebGIS Developer*
