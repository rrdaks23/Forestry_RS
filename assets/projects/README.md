# Per-notebook project assets

Create one folder per notebook using its filename converted to lowercase kebab-case (without .ipynb).

Example: `01_Mangrove_Angke.ipynb` → `assets/projects/01-mangrove-angke/`

Supported subfolders:
- `images/`: photos, field images, illustrations (PNG, JPG, JPEG, GIF, WebP).
- `maps/`: map exports (PNG/JPG/WebP) and optional GeoJSON boundaries/overlays.
- `charts/`: charts and figures (PNG, JPG, JPEG, GIF, WebP).

The website builder copies supported files into the matching project page automatically. GeoJSON files in `maps/` are overlaid on the interactive satellite map. Use valid WGS84 longitude/latitude GeoJSON (EPSG:4326). Do not add private data; the Pages site is public.
