<div align="center">
  <h1>Forestry_RS</h1>
  <p><strong>Repository Pemodelan Remote Sensing, Kehutanan, Klimatologi Spasial & WebGIS Interactive Dashboard</strong></p>
  <p>
    <a href="https://rrdaks23.github.io/Forestry_RS/" target="_blank">
      <img src="https://img.shields.io/badge/Live_WebGIS-Forestry__RS-10B981?style=for-the-badge&logo=google-maps&logoColor=white" alt="Live WebGIS">
    </a>
    <a href="https://github.com/rrdaks23/Forestry_RS" target="_blank">
      <img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Repository">
    </a>
  </p>
</div>

---

## 📌 Gambaran Umum

**Forestry_RS** adalah repositori komprehensif yang mengintegrasikan penginderaan jauh kuantitatif, analisis ekologi kehutanan, klimatologi mikro, Machine Learning, dan pemodelan fisik transfer radiatif menggunakan Google Earth Engine (GEE), Python, dan WebGIS. Repositori ini dirancang untuk menjawab tantangan pemantauan stok karbon, efektivitas kawasan konservasi, dinamika biomassa tropis, serta karakteristik biofisik kanopi hutan.

```mermaid
graph LR
    A[Data Remote Sensing S1/S2/Landsat/VIIRS/DEM] --> B[Pengolahan GEE & Python Pipeline]
    B --> C[Machine Learning RF & Model PROSAIL RTM]
    C --> D[Analisis Biomassa, Stok Karbon & Suhu LST]
    D --> E[WebGIS Interactive & Spatial Report]
```

---

## 📓 Daftar Modul & Notebook Penelitian

| No | Modul & Notebook | Lokasi & Sensor | Ringkasan Analisis | Akses Colab |
| :---: | :--- | :--- | :--- | :---: |
| **01** | [01_Mangrove_Angke.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) | **Angke Kapuk, DKI Jakarta**<br>`Sentinel-2 SR`, `Sentinel-1 SAR` | Pemetaan kerapatan tajuk mangrove dan pemisahan tambak/air menggunakan Mangrove Vegetation Index (MVI) & NDVI. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab">](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| **02** | [02_Benteng_ekologis.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) | **TN Gunung Leuser & Buffer 100 km**<br>`Landsat 8/9`, `Sentinel-1/2`, `VIIRS`, `NASADEM` | Evaluasi efektivitas TNGL (2019–2025) sebagai benteng stok karbon (+7,38 Ton/Ha) dan penyejuk LST (-5,29°C) via uji Welch-t & Random Forest. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab">](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| **03** | [03_Biomass_Modelling.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) | **Sumatera Barat**<br>`Sentinel-2`, `Sentinel-1 SAR`, `ESA CCI AGB` | Pemodelan Above Ground Biomass (AGB) berbasis Random Forest Regressor (500 trees) untuk analisis perubahan biomassa 2021–2025. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab">](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |
| **04** | [04_Model Transfer Radiatif PROSAIL.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/04_Model%20Transfer%20Radiatif%20PROSAIL.ipynb) | **Indonesia (Nasional)**<br>`Sentinel-2 MSI`, `PROSAIL RTM` | Simulasi fisik model transfer radiatif PROSAIL (PROSPECT + SAIL) untuk inversi variabel biofisik kanopi vegetasi (LAI & Klorofil). | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab">](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/04_Model%20Transfer%20Radiatif%20PROSAIL.ipynb) |

---

## 🖼️ Galeri Hasil Visualisasi Spasial

### 🌿 Hutan Mangrove Angke Kapuk
![01_Mangrove_Angke — Output Grafik #01](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_01.png)
![01_Mangrove_Angke — Output Grafik #02](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_02.png)

### 🛡️ Benteng Ekologis Taman Nasional Gunung Leuser (2019–2025)
![02_Benteng_ekologis — Visualisasi #01](docs/assets/02_benteng_ekologis/02_benteng_ekologis_01.png)
![02_Benteng_ekologis — Visualisasi #02](docs/assets/02_benteng_ekologis/02_benteng_ekologis_02.png)
![02_Benteng_ekologis — Visualisasi #06](docs/assets/02_benteng_ekologis/02_benteng_ekologis_06.gif)

### 🌲 Pemodelan Biomassa Atas Tanah (AGB) Sumatera Barat
![03_Biomass_Modelling — Output Grafik #01](docs/assets/03_biomass_modelling/03_biomass_modelling_auto_01.png)

---

## 👤 Peneliti & Pengembang

Disusun dan dikembangkan oleh **Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23)). Ditujukan untuk mendukung riset geospasial kehutanan, mitigasi perubahan iklim, dan tata kelola lingkungan berbasis bukti spasial.
