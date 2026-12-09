# Forestry_RS · Forest, Remote Sensing & Environmental Research

Bilingual research portfolio and notebook-to-website automation for forest ecosystems, geospatial analysis, satellite remote sensing, biomass, and environmental modelling.

## 🇬🇧 English

### How it works
1. Add a valid `.ipynb` file under `notebooks/` (recommended); notebooks in the repository root are also discovered for backward compatibility.
2. Save Markdown and visual outputs in Colab/Jupyter before committing. The website builder reads saved outputs and **does not execute notebooks**.
3. GitHub Actions parses notebooks, extracts supported PNG/JPEG/GIF/WebP outputs, generates project pages and a bilingual homepage.
4. HTML/CSS and local asset references are validated. Deployment only runs after the build and validation job succeeds.
5. A small update notice is shown to returning visitors after a new build. This is an in-site notice, not browser push notification.

### Local build
```bash
python -m pip install -r requirements.txt
python scripts/build_site.py
python scripts/render_home.py
python scripts/validate_site.py
```

### Enable GitHub Pages
In repository **Settings → Pages → Build and deployment**, select **GitHub Actions**. Merge the workflow to `main`, then check the Actions tab. GitHub displays the published URL in Settings → Pages.

### Optional private Google Drive assets
The service account must have Viewer access to each listed file. Add IDs and filenames to `config/drive_assets.json`:
```json
{"assets":[{"id":"DRIVE_FILE_ID","name":"map.png"}]}
```
Add the raw or base64 service-account JSON as Actions secret `GOOGLE_SERVICE_ACCOUNT_JSON`. **Anything copied into GitHub Pages becomes public. Do not list confidential files.** Never commit credentials.

### Optional AI descriptions
AI generation is disabled unless Actions variable `ENABLE_AI_GENERATION=true`. Add `OPENAI_API_KEY` as a secret and configure `OPENAI_MODEL_BUDGET`; optionally configure `OPENAI_MODEL_PREMIUM` and `AI_PREMIUM_COMPLEXITY_THRESHOLD`. Model IDs must be confirmed as available to your API account. API billing is separate from ChatGPT subscriptions. AI-generated descriptions are not scientific verification; review them before publishing.

## 🇮🇩 Bahasa Indonesia

### Alur otomatisasi
1. Tambahkan notebook `.ipynb` yang valid ke folder `notebooks/`. Notebook di direktori utama tetap dipindai agar kompatibel.
2. Simpan Markdown dan output visual dari Colab/Jupyter sebelum commit. Builder hanya membaca output tersimpan dan **tidak menjalankan notebook**.
3. GitHub Actions membaca notebook, mengekstrak gambar PNG/JPEG/GIF/WebP, membuat halaman proyek, dan menyusun beranda bilingual.
4. Sistem memvalidasi HTML/CSS dan referensi aset lokal. Deployment hanya berjalan jika proses build dan validasi berhasil.
5. Pengunjung yang kembali setelah build baru akan melihat pemberitahuan pembaruan di dalam website. Ini bukan notifikasi push browser.

### Build lokal
```bash
python -m pip install -r requirements.txt
python scripts/build_site.py
python scripts/render_home.py
python scripts/validate_site.py
```

### Aktivasi GitHub Pages
Buka **Settings → Pages → Build and deployment**, pilih **GitHub Actions**, lalu merge workflow ke branch `main`. Periksa tab Actions; URL website akan ditampilkan di Settings → Pages.

### Google Drive privat (opsional)
Berikan akses Viewer kepada email service account, lalu isi `config/drive_assets.json` dengan ID dan nama file. Simpan JSON service account sebagai GitHub Actions Secret `GOOGLE_SERVICE_ACCOUNT_JSON`. **File yang disalin ke GitHub Pages akan menjadi publik. Jangan cantumkan dokumen rahasia.** Jangan pernah menyimpan kredensial di repository.

### AI (opsional)
AI nonaktif secara default. Aktifkan melalui Actions variable `ENABLE_AI_GENERATION=true`, simpan API key sebagai secret `OPENAI_API_KEY`, lalu isi `OPENAI_MODEL_BUDGET` dan opsional `OPENAI_MODEL_PREMIUM` dengan ID model yang tersedia pada akun API. Biaya API terpisah dari langganan ChatGPT. Ringkasan AI perlu diperiksa dan tidak boleh dianggap sebagai verifikasi hasil ilmiah.

## Notes
- Notebook kosong/tidak valid dicatat pada `reports/notebook_errors.json`; notebook valid lainnya tetap dapat dipublikasikan.
- Tidak ada model AI atau free-tier yang diasumsikan tersedia.
- Jangan menaruh API key, OAuth token, atau kredensial Google pada kode frontend atau repository.

## Per-notebook assets / Aset per notebook

Put hand-picked images, map exports, and charts in a folder matching the notebook filename (lowercase kebab-case, without `.ipynb`). For example:

```text
assets/projects/
├── 01-mangrove-angke/
│   ├── images/   # field photos and illustrations
│   ├── maps/     # map exports and optional GeoJSON boundaries
│   └── charts/   # charts and figures
└── 03-biomass-modelling/
    ├── images/
    ├── maps/
    └── charts/
```

Supported gallery images: PNG, JPG/JPEG, WebP, GIF. Files appear automatically in that notebook's project page after the next push/build. A GeoJSON file placed in the project's `maps/` folder is added as an overlay on its interactive basemap; use WGS84 coordinates (EPSG:4326, longitude/latitude). Copy the `assets/projects/_template/` folder when adding a new notebook.

## Satellite basemaps / Basemap satelit

The homepage and every notebook page include an interactive Leaflet map with Esri World Imagery (satellite), OpenStreetMap streets, and CARTO light basemap options. The map opens at a general Indonesia view; it is a geographic reference, not a scientific result or a verified project boundary. Add a project GeoJSON boundary to show the actual area. Tile services require an internet connection and retain their provider attribution.

---
