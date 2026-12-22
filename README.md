<div align="center">

# Forestry_RS
### Analisis Penginderaan Jauh Hutan, Ekologi Tropis & Pemodelan Biofisik Berbasis Google Earth Engine

[![WebGIS Platform](https://img.shields.io/badge/Live-WebGIS%20App-059669?style=for-the-badge&logo=googleearth&logoColor=white)](https://rrdaks23.github.io/Forestry_RS/)
[![Author](https://img.shields.io/badge/Author-Harun%20Al%20Rasyid%20(@rrdaks23)-10b981?style=for-the-badge&logo=github&logoColor=white)](https://github.com/rrdaks23)
[![Engine](https://img.shields.io/badge/Cloud%20Computing-Google%20Earth%20Engine-4285F4?style=for-the-badge&logo=google)](https://earthengine.google.com/)

<p align="center">
  Koleksi komprehensif notebook riset penginderaan jauh kehutanan, inversi transfer radiatif fisik, pemodelan habitat rantai makanan, estimasi biomassa multi-sensor, dan evaluasi iklim mikro kawasan konservasi di Indonesia.
</p>

</div>

---

## Alur Kerja Metodologi Repositori

```mermaid
graph LR
    A[Data Satelit Optik & Radar<br/>Sentinel-1/2, Landsat, MODIS, GEDI] --> B[Pemrosesan Komputasi Awan<br/>Google Earth Engine]
    B --> C{Pemodelan & Algoritma Kehutanan}
    C -->|Fisika & PINN| D1[PROSAIL Inversion & Drought VP]
    C -->|Machine Learning| D2[Random Forest Biomass & Carbon]
    C -->|Deep Learning Spatial| D3[CAE + cLHS Stratified Sampling]
    C -->|Fragmentasi Ekologi| D4[Trophic Food Web & Patch Analysis]
    D1 & D2 & D3 & D4 --> E[Sintesis Spasial & Validasi Lapangan]
    E --> F[Interactive WebGIS Showcase]
```

---

## Ringkasan Modul Riset Kehutanan

| No | Modul Notebook | Lokasi Kajian & Sensor | Fokus Riset & Metodologi Utama | Akses Interaktif |
| :-: | :--- | :--- | :--- | :-: |
| 01 | [`01_Mangrove_Angke.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) | **Kawasan Mangrove Angke, DKI Jakarta**<br/>• Sentinel-2 MSI<br/>• Sentinel-1 SAR GRD | Masking MVI Baloloy (48,38 ha), klasifikasi kerapatan NDVI, komparasi penentuan plot 20x20 m via Convolutional Autoencoder (CAE) + cLHS (KS similarity 0,7081, NNI 2,6208). | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| 02 | [`02_Benteng_ekologis.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) | **Taman Nasional Gunung Leuser (TNGL), Aceh - Sumut**<br/>• Landsat 8/9, Sentinel-1/2<br/>• VIIRS, NASADEM, Hansen GFC | Evaluasi benteng iklim 2019–2025 (uji-t Welch 574 titik: karbon +7,38 Ton/Ha, LST sejuk -5,29°C), Random Forest karbon (R²=0,9994), neraca defisit/surplus regional. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| 03 | [`03_Biomass_Modelling.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) | **Provinsi Sumatera Barat (Kota/Kab)**<br/>• Sentinel-2 MSI<br/>• Sentinel-1 C-SAR<br/>• ESA CCI Biomass 2020 | Estimasi stok biomassa di atas permukaan tanah (AGB) 2021 vs 2025 dengan regresi Random Forest (500 trees) terpadu spektral optik dan hamburan balik SAR. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |
| 04 | [`04_Pemodelan Transfer Radiatif PROSAIL.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/04_Pemodelan%20Transfer%20Radiatif%20PROSAIL.ipynb) | **Kabupaten Agam, Sumatera Barat**<br/>• Sentinel-2 L2A (20 m)<br/>• NASA GEDI L2B (PAI)<br/>• CHIRPS, ERA5-Land, MODIS | Inversi radiatif fisik PINN 20 kuartal (2021–2025) untuk LAI, Cab, Cw (182.816 ha vegetasi), validasi 21.756 footprint GEDI, serta regresi variance partitioning kekeringan. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/04_Pemodelan%20Transfer%20Radiatif%20PROSAIL.ipynb) |
| 05 | [`05_Pemodelan_Fragmentasi_Rantai_Makanan_TNGC.ipynb`](https://github.com/rrdaks23/Forestry_RS/blob/main/05_Pemodelan_Fragmentasi_Rantai_Makanan_TNGC.ipynb) | **Taman Nasional Gunung Ciremai (TNGC), Jawa Barat**<br/>• Dynamic World 10 m<br/>• SRTM DEM, Jaringan Jalan & Sungai<br/>• Titik Okurensi GBIF (15 Spesies) | Pemodelan spasial keterhubungan jaring makanan (herbivora, mesokarnivora, apex predator macan tutul Jawa), analisis fragmentasi lanskap dan tren Mann-Kendall 2015–2025. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/05_Pemodelan_Fragmentasi_Rantai_Makanan_TNGC.ipynb) |

---

## Galeri Visual Riset

<div align="center">
  <img src="docs/assets/01_mangrove_angke/01_mangrove_angke_auto_01.png" width="32%" alt="Mangrove Angke Baseline" />
  <img src="docs/assets/02_benteng_ekologis/02_benteng_ekologis_01.png" width="32%" alt="TNGL Ecological Bastion" />
  <img src="docs/assets/04_pemodelan_transfer_radiatif_prosail/04_pemodelan_transfer_radiatif_prosail_auto_02.png" width="32%" alt="PROSAIL PINN Radiative Transfer" />
</div>

---

## Penulis & Lisensi

* **Penyusun:** Harun Al Rasyid ([@rrdaks23](https://github.com/rrdaks23))
* **Fokus Riset:** Geoinformatika Kehutanan, Pemodelan Biofisik Satelit, dan Ekologi Lanskap Tropis.
* **Lisensi:** Open Access untuk riset akademik dan konservasi kehutanan Indonesia.
