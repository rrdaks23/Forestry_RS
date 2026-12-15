<div align="center">
  <h1>🌲 Forestry_RS</h1>
  <p><strong>Platform Remote Sensing, Forestry Analytics, Machine Learning & WebGIS Framework</strong></p>
  <p>
    <a href="https://rrdaks23.github.io/Forestry_RS/">
      <img src="https://img.shields.io/badge/Live_WebGIS-Visit_Platform-00C853?style=for-the-badge&logo=googleearth&logoColor=white" alt="Live WebGIS" />
    </a>
  </p>
</div>

---

## 📌 Ringkasan Repositori

**Forestry_RS** adalah repositori komprehensif yang mengintegrasikan pemrosesan data penginderaan jauh (*Remote Sensing*), kecerdasan buatan (*Machine Learning / Deep Learning*), dan visualisasi spasial interaktif untuk pengelolaan sumber daya hutan, pemantauan dinamika karbon, analisis stres mikroiklim, serta konservasi keanekaragaman hayati di Indonesia.

```mermaid
graph LR
    A[Data Satelit: Sentinel-1/2, Landsat 8/9, VIIRS] --> B[Google Earth Engine & Pythons Pipeline]
    B --> C[Ekstraksi Indeks Biofisik: NDVI, MVI, LST, AGB]
    C --> D[Model ML/DL: Random Forest & LSTM]
    D --> E[Visualisasi WebGIS & Dashboard Kartografis]
```

---

## 📓 Daftar Modul & Analisis Spasial

| No | Notebook / Modul | Lokasi & Sensor | Ringkasan Analisis | Akses Cepat |
| :-: | :--- | :--- | :--- | :-: |
| 1 | [01_Mangrove_Angke.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) | **Angke Kapuk, DKI Jakarta**<br>`Sentinel-2 MSI`, `Sentinel-1 SAR`, `GEE` | Pemetaan baseline mangrove, indeks vegetasi MVI & NDVI, serta klasifikasi kerapatan tajuk petak 20x20m. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab"/>](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb) |
| 2 | [02_Benteng_ekologis.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) | **TN Gunung Leuser (Aceh & Sumut)**<br>`Landsat 8/9`, `Sentinel-1/2`, `VIIRS`, `NASADEM` | Evaluasi efektivitas kawasan perlindungan TNGL (2019–2025), dinamika stok karbon, LST, UHI, serta pemodelan Random Forest & LSTM. | [<img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Colab"/>](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb) |
| 3 | [03_Biomass_Modelling.ipynb](https://github.com/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) | **Sumatera Barat**<br>`Sentinel-2 MSI`, `Sentinel-1 SAR`, `ESA CCI AGB`, `GEE` | Pemodelan biomassa di atas permukaan (*Above Ground Biomass*) menggunakan Random Forest Regressor 500 trees serta estimasi perubahan 2021–2025. | [<img src="https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb" alt="Colab"/>](https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb) |

---

## 📸 Galeri Hasil Analisis & Kartografi

### 🌿 Modul 01: Baseline Mangrove Angke
![Mangrove Angke Chart 01](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_01.png)
![Mangrove Angke Chart 02](docs/assets/01_mangrove_angke/01_mangrove_angke_auto_02.png)

### 🛡️ Modul 02: Benteng Ekologis Taman Nasional Gunung Leuser
![TNGL Visualisasi 01](docs/assets/02_benteng_ekologis/02_benteng_ekologis_01.png)
![TNGL Visualisasi 02](docs/assets/02_benteng_ekologis/02_benteng_ekologis_02.png)
![TNGL Visualisasi 03](docs/assets/02_benteng_ekologis/02_benteng_ekologis_03.png)
![TNGL Visualisasi 04](docs/assets/02_benteng_ekologis/02_benteng_ekologis_04.png)

### 📊 Modul 03: Pemodelan Biomassa Hutan Sumatera Barat
![Biomass Modelling Chart 01](docs/assets/03_biomass_modelling/03_biomass_modelling_auto_01.png)

---

## 👤 Penulis & Pengembang

Diprakarsai dan dikembangkan oleh **Harun Al Rasyid** ([@rrdaks23](https://github.com/rrdaks23)).

*Website WebGIS:* [https://rrdaks23.github.io/Forestry_RS/](https://rrdaks23.github.io/Forestry_RS/)
