<div align="center">

# Forestry_RS

### Advanced Remote Sensing, Forestry, Climatology & WebGIS Repository

[<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab"/>](https://colab.research.google.com/github/rrdaks23/Forestry_RS)

[![Live WebGIS](https://img.shields.io/badge/WebGIS-Live%20Viewer-brightgreen?style=for-the-badge&logo=leaflet)](https://rrdaks23.github.io/Forestry_RS/)

</div>

---

## 📊 Alur Kerja Sistem (Pipeline Architecture)

```mermaid
graph LR
    A[Google Earth Engine] --> B[Multi-Sensor Processing & ML]
    B --> C[Spatial Statistics & Deep Learning]
    C --> D[WebGIS Dashboard & Map Portals]
```

---

## 📂 Daftar Modul Riset & Analisis Spasial

| No | Nama Modul & File | Lokasi Kajian & Sensor | Ringkasan Laporan & Temuan | Colab ||
| :---: | :--- | :--- | :--- | :---: |
| **01** | **01_Mangrove_Angke.ipynb** | Kawasan Mangrove Angke, Jakarta<br>`Sentinel-2`, `Sentinel-1 SAR` | Evaluasi luasan baseline mangrove 48,38 ha didominasi kelas lebat (98,02%) dengan model Hybrid CAE-cLHS untuk penentuan plot. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| **02** | **02_Benteng_ekologis.ipynb** | Taman Nasional Gunung Leuser, Aceh & Sumut<br>`Landsat 8/9`, `Sentinel-2`, `VIIRS` | Evaluasi benteng ekologis 2019–2025: TNGL menyimpan cadangan karbon lebih tinggi dan suhu LST $5,29^\circ\text{C}$ lebih sejuk. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| **03** | **03_Biomass_Modelling.ipynb** | Provinsi Sumatera Barat<br>`Sentinel-2`, `Sentinel-1 GRD`, `GEE` | Pemodelan Random Forest regresi (500 pohon) untuk estimasi biomassa dan perubahan stok karbon tahun 2021–2025. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |
| **04** | **04_Pemodelan Transfer Radiatif PROSAIL.ipynb** | Kabupaten Agam, Sumatera Barat<br>`Sentinel-2`, `CHIRPS`, `MODIS`, `GEDI` | Inversi model fisik PROSAIL via PINN untuk mengkaji respons biofisik tajuk terhadap kekeringan meteorologis dan permukaan. | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/04_Pemodelan%20Transfer%20Radiatif%20PROSAIL.ipynb) |

---

## 🖼️ Galeri Visualisasi Utama

<p align="center">
  <img src="docs/assets/01_mangrove_angke/01_mangrove_angke_auto_01.png" width="48%" alt="Mangrove Angke" />
  <img src="docs/assets/02_benteng_ekologis/02_benteng_ekologis_01.png" width="48%" alt="Leuser Ecological Buffer" />
</p>

---

<div align="center">

**Developed with ❤️ by Harun Al Rasyid (@rrdaks23)**

</div>
