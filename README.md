<div align="center">

# 🌲 Forestry_RS: Remote Sensing & WebGIS Portfolio

**Repositori Riset Terintegrasi Penginderaan Jauh Kehutanan, Pemodelan Biomassa, Fisika Kanopi (PROSAIL-PINN), dan Ekologi Lanskap**

[![WebGIS Portal](https://img.shields.io/badge/WebGIS-Live_Dashboard-10B981?style=for-the-badge&logo=googlemaps&logoColor=white)](https://rrdaks23.github.io/Forestry_RS/)
[![GitHub Repo](https://img.shields.io/badge/GitHub-rrdaks23%2FForestry__RS-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/rrdaks23/Forestry_RS)
[![Author](https://img.shields.io/badge/Author-Harun_Al_Rasyid-0284C7?style=for-the-badge&logo=academic-cap&logoColor=white)](https://github.com/rrdaks23)

</div>

---

## 📌 Ringkasan Repositori

**Forestry_RS** menyajikan serangkaian modul analisis spasial lanjut berbasis **Google Earth Engine (GEE)**, **Machine Learning**, dan **Physics-Informed Deep Learning** untuk mengatasi berbagai tantangan dalam pengelolaan sumber daya kehutanan dan ekosistem tropis Indonesia. Kajian mencakup optimasi plot sampling mangrove sejati di Angke, evaluasi efektivitas kawasan konservasi TN Gunung Leuser, pemodelan biomassa di Sumatera Barat, inversi fisik PROSAIL untuk analisis stres kekeringan di Agam, hingga permodalan fragmentasi rantai makanan gilda trofik di TN Gunung Ciremai.

```mermaid
graph LR
    A[Data Satelit Multi-Sensor] --> B(Sentinel-1/2, Landsat 8/9, MODIS, GEDI)
    B --> C{Pemrosesan GEE & Python}
    C --> D[01. Baseline Mangrove Angke]
    C --> E[02. Evaluasi Benteng TNGL]
    C --> F[03. Pemodelan Biomassa Sumbar]
    C --> G[04. Inversi PROSAIL PINN Agam]
    C --> H[05. Fragmentasi Trofik TNGC]
    D & E & F & G & H --> I[WebGIS & Interactive Analytics]
```

---

## 📚 Daftar Modul & Analisis Utama

| No | Modul & Nama File | Lokasi & Sensor | Ringkasan Kajian Utama | Links |
|---|---|---|---|---|
| **01** | **Mangrove Angke**<br>`01_Mangrove_Angke.ipynb` | Kawasan Mangrove Angke, Jakarta<br>`Sentinel-2 SR`, `Sentinel-1 SAR` | Pemetaan *baseline* 48,38 ha mangrove sejati (98,02% kerapatan lebat). Optimasi penentuan 30 plot ukur menggunakan model **`Hybrid_CAE_cLHS`** (Score 0,7500; KS Similarity 0,7081) yang terbukti bebas bias K-Means. | [<img src="https://colab.research.google.com/assets/colab-badge.svg">](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) [<img src="https://img.shields.io/badge/GitHub-Code-blue?logo=github">](https://github.com/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| **02** | **Benteng Ekologis TNGL**<br>`02_Benteng_ekologis.ipynb` | TN Gunung Leuser & Buffer 100 km<br>`Landsat 8/9`, `Sentinel-1/2`, `NASADEM`, `VIIRS` | Uji-t Welch 574 titik sampel membuktikan fungsi pendinginan TNGL (LST 22,61 °C vs 27,90 °C; $\Delta = -5,29$ °C) dan simpanan karbon lebih tinggi (+7,38 Ton/Ha). Model Random Forest estimasi karbon mencapai $R^2 = 0,9994$. | [<img src="https://colab.research.google.com/assets/colab-badge.svg">](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) [<img src="https://img.shields.io/badge/GitHub-Code-blue?logo=github">](https://github.com/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| **03** | **Biomass Modelling**<br>`03_Biomass_Modelling.ipynb` | Sumatera Barat<br>`Sentinel-2`, `Sentinel-1 SAR`, `ESA CCI AGB` | Estimas biomassa atas permukaan (AGB) tingkat kabupaten/kota menggunakan Random Forest (500 trees) terintegrasi data optik + SAR penembus awan untuk analisis perubahan stok karbon 2021–2025. | [<img src="https://colab.research.google.com/assets/colab-badge.svg">](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) [<img src="https://img.shields.io/badge/GitHub-Code-blue?logo=github">](https://github.com/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |
| **04** | **PROSAIL PINN Inversi**<br>`04_Pemodelan Transfer Radiatif PROSAIL.ipynb` | Kabupaten Agam, Sumatera Barat<br>`Sentinel-2 L2A`, `NASA GEDI`, `CHIRPS`, `ERA5` | Inversi model fisik PROSAIL berbasis PINN untuk ekstraksi LAI, $C_{ab}$, dan $C_w$ pada 20 kuartal (2021–2025). Validasi independen terhadap 21.756 titik NASA GEDI L2B PAI serta pemisahan varians kekeringan. | [<img src="https://colab.research.google.com/assets/colab-badge.svg">](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/04_Pemodelan%20Transfer%20Radiatif%20PROSAIL.ipynb) [<img src="https://img.shields.io/badge/GitHub-Code-blue?logo=github">](https://github.com/rrdaks23/Forestry_RS/blob/main/04_Pemodelan%20Transfer%20Radiatif%20PROSAIL.ipynb) |
| **05** | **Fragmentasi Trofik TNGC**<br>`05_Pemodelan_Fragmentasi_Rantai_Makanan_TNGC.ipynb` | TN Gunung Ciremai & Buffer 5 km<br>`Dynamic World`, `CHIRPS`, `ERA5`, `DEMNAS`, `GBIF` | Pemodelan kesesuaian habitat 15 spesies indikator (574/110 titik GBIF). Pemetaan *Dry-Season Refugia* (7.377,07 ha), habitat utuh `111` (7.461,87 ha), dan zona defisit predator `110` (5.180,85 ha) lintas elevasi dan zonasi. | [<img src="https://colab.research.google.com/assets/colab-badge.svg">](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/05_Pemodelan_Fragmentasi_Rantai_Makanan_TNGC.ipynb) [<img src="https://img.shields.io/badge/GitHub-Code-blue?logo=github">](https://github.com/rrdaks23/Forestry_RS/blob/main/05_Pemodelan_Fragmentasi_Rantai_Makanan_TNGC.ipynb) |

---

## 🖼️ Galeri Visualisasi Utama

<div align="center">

| Baseline Mangrove Angke (Hybrid CAE-cLHS) | Benteng Ekologis TN Gunung Leuser |
|---|---|
| <img src="docs/assets/01_mangrove_angke/01_mangrove_angke_auto_01.png" width="400px"> | <img src="docs/assets/02_benteng_ekologis/02_benteng_ekologis_01.png" width="400px"> |

| Inversi PROSAIL PINN Biofisik Tajuk | Fragmentasi Trofik & Refugia TNGC |
|---|---|
| <img src="docs/assets/04_pemodelan_transfer_radiatif_prosail/04_pemodelan_transfer_radiatif_prosail_auto_02.png" width="400px"> | <img src="docs/assets/05_pemodelan_fragmentasi_rantai_makanan_tngc/05_pemodelan_fragmentasi_rantai_makanan_tngc_auto_01.png" width="400px"> |

</div>

---

## 👨‍💻 Kontributor & Lisensi

Seluruh analisis, pemodelan, dan penyusunan naskah dikembangkan oleh **Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23)), Departemen Manajemen Hutan, Fakultas Kehutanan dan Lingkungan, IPB University.

Distributed under the MIT License. See `LICENSE` for more information.
