<div align="center">
  <h1>🌲 Forestry_RS — Remote Sensing & Forestry Analytics</h1>
  <p><strong>Platform Analisis Penginderaan Jauh, Ekologi Hutan, Pemodelan Biomassa, dan Klimatologi Berbasis Google Earth Engine & Machine Learning</strong></p>
  <p>
    <a href="https://rrdaks23.github.io/Forestry_RS/"><img src="https://img.shields.io/badge/Live-WebGIS%20Portal-10B981?style=for-the-badge&logo=googlemaps&logoColor=white" alt="Live WebGIS Portal"/></a>
    <a href="https://github.com/rrdaks23/Forestry_RS"><img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Repo"/></a>
  </p>
</div>

---

## 📌 Ringkasan Repositori

**Forestry_RS** adalah repositori komprehensif yang mengintegrasikan pemrosesan citra satelit multisensor (Sentinel-1 SAR, Sentinel-2 MSI, Landsat 8/9, NASADEM, VIIRS), pemodelan transfer radiatif fisika (PROSAIL RTM / PINN), serta algoritma Machine Learning (Random Forest & Deep Learning LSTM) untuk pemantauan kesehatan hutan, dinamika karbon, dan evaluasi mikroklimatologi di Indonesia.

```mermaid
graph LR
    A[Data Satelit: S1 SAR, S2 MSI, Landsat, GEDI] --> B[Google Earth Engine Cloud Processing]
    B --> C[Indeks Biofisik & Masking Vegetasi: MVI, NDVI, EVI]
    C --> D[Pemodelan ML / RTM Fisika: RF, PROSAIL, PINN]
    D --> E[Visualisasi Spasial & WebGIS Dashboard]
```

---

## 📚 Daftar Modul Analisis

| No | Notebook | Lokasi & Sensor | Ringkasan Kajian | Akses Colab |
| :-: | :--- | :--- | :--- | :-: |
| 1 | [01_Mangrove_Angke.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) | **Angke Kapuk, DKI Jakarta**<br>`Sentinel-2`, `Sentinel-1 SAR` | Pemodelan kerapatan tajuk & estimasi stok karbon mangrove menggunakan Mangrove Vegetation Index (MVI) dan integrasi optik-radar. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab"/>](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| 2 | [02_Benteng_ekologis.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) | **TN Gunung Leuser & Buffer 100km**<br>`Landsat 8/9`, `Sentinel-1/2`, `VIIRS`, `NASADEM` | Evaluasi efektivitas TNGL (2019–2025) sebagai penyimpan karbon (+7.38 Ton/Ha) dan penyangga termal lokal (-5.29°C) via Uji-t Welch & Random Forest. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab"/>](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| 3 | [03_Biomass_Modelling.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) | **Provinsi Sumatera Barat**<br>`Sentinel-2`, `Sentinel-1 SAR`, `ESA CCI AGB` | Pemodelan stok dan dinamika biomassa atas permukaan (AGB 2021–2025) menggunakan Random Forest Regressor (500 trees) tingkat kabupaten/kota. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab"/>](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |
| 4 | [04_Pemodelan Transfer Radiatif PROSAIL.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/04_Pemodelan%20Transfer%20Radiatif%20PROSAIL.ipynb) | **Kabupaten Agam, Sumbar**<br>`Sentinel-2`, `PROSAIL RTM`, `GEDI L2B` | Inversi fisik kuartalan (20 kuartal 2021–2025) untuk estimasi LAI dan klorofil kanopi via PROSAIL & PINN serta validasi LiDAR GEDI. | [<img src="https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/04_Pemodelan%20Transfer%20Radiatif%20PROSAIL.ipynb") |

---

## 🖼️ Galeri Visualisasi Hasil Analisis

### Mangrove Angke Kapuk & Pemodelan Biomassa
![01_Mangrove_Angke — Output Grafik #01](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_01.png)
![03_Biomass_Modelling — Output Grafik #01](docs/assets/03_biomass_modelling/03_biomass_modelling_auto_01.png)

### Evaluasi Benteng Ekologis TNGL (2019–2025)
![02_Benteng_ekologis — Visualisasi #01](docs/assets/02_benteng_ekologis/02_benteng_ekologis_01.png)
![02_Benteng_ekologis — Visualisasi #07](docs/assets/02_benteng_ekologis/02_benteng_ekologis_07.png)

### Inversi PROSAIL & Validasi GEDI LiDAR
![04_Pemodelan Transfer Radiatif PROSAIL — Output Grafik #02](docs/assets/04_pemodelan_transfer_radiatif_prosail/04_pemodelan_transfer_radiatif_prosail_auto_02.png)

---

## 👤 Penulis & Lisensi

Disusun oleh **Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23))  
Dikembangkan untuk riset penginderaan jauh kehutanan, mitigasi perubahan iklim, dan integrasi WebGIS interaktif.
