import os
import sys
import json
from google import genai
from google.genai import types

CANDIDATE_MODELS = [
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
    "gemini-3.0-flash",
    "gemini-2.5-flash",
    "gemini-2.0-flash",
]


def get_gemini_client():
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        print("ERROR: GEMINI_API_KEY tidak ditemukan di environment/secrets!")
        sys.exit(1)
    return genai.Client(api_key=api_key)


def generate_ai_content(config: dict, notebooks_payload: list) -> dict:
    client = get_gemini_client()
    pages_url = f"https://{config['repo_owner']}.github.io/{config['repo_name']}/"

    prompt = f"""
Kamu adalah pakar Forest Remote Sensing, GIS, Mangrove Ecology, Carbon/Biomass Modelling, dan WebGIS Developer.
Analisis seluruh daftar Jupyter Notebook di root repository `{config['repo_owner']}/{config['repo_name']}` berikut ini:

{json.dumps(notebooks_payload, ensure_ascii=False, indent=2)}

URL WebGIS GitHub Pages: {pages_url}

Hasilkan output JSON terstruktur berisi:
1. `readme_md`: Dokumentasi `README.md` lengkap berbahasa Indonesia dengan:
   - Header terpusat (`<div align="center">`), judul **{config['repo_name']}**, ringkasan riset penginderaan jauh kehutanan, badge Python, Google Earth Engine, Jupyter, serta tombol **Live WebGIS Dashboard** menuju `{pages_url}`.
   - Diagram Mermaid (`graph LR`) alur analisis spasial dari citra satelit hingga pemodelan ekologi/biomassa.
   - Tabel daftar notebook di root repository (Nomor, Nama File + link `github_url`, Lokasi & Sensor Satelit, Ringkasan Metode, tombol `[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](colab_url)`).
   - Galeri pratinjau hasil analisis (jika ada `assets` bertipe `image`, gunakan `![caption](readme_path)`).
   - Kredit penulis **{config['author']} (@{config['repo_owner']})**.
2. `projects`: Array objek untuk setiap notebook dengan field:
   - `slug`: harus sama persis dengan `slug` input.
   - `title`: judul riset yang informatif & akademis.
   - `category`: pilih salah satu dari `["Mangrove & Pesisir", "Konservasi & Ekologi", "Biomassa & Karbon", "Pemodelan Spasial"]`.
   - `location_name`: nama lokasi kajian spesifik yang terdeteksi di notebook (misalnya "Suaka Margasatwa Muara Angke, Jakarta", "Ekosistem Leuser, Aceh", dll.).
   - `lat`: koordinat lintang desimal float yang akurat untuk lokasi kajian tersebut (contoh: `-6.108` untuk Angke).
   - `lon`: koordinat bujur desimal float yang akurat untuk lokasi kajian tersebut (contoh: `106.768` untuk Angke).
   - `sensors`: array string sensor/dataset yang dipakai (misalnya `["Sentinel-2", "Sentinel-1 SAR", "Google Earth Engine", "Random Forest"]`).
   - `summary`: ringkasan padat 2-3 kalimat tentang tujuan dan hasil utama.
   - `methodology_html`: penjelasan metodologi & temuan dalam format HTML bersih (`<p>`, `<ul>`, `<li>`, `<strong>`) untuk ditampilkan di halaman detail proyek `docs/projects/<slug>.html`.
"""

    last_error = None
    for model_id in CANDIDATE_MODELS:
        try:
            print(f"Memanggil Gemini ({model_id}) untuk analisis notebook & pembuatan README...")
            response = client.models.generate_content(
                model=model_id,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema={
                        "type": "OBJECT",
                        "properties": {
                            "readme_md": {"type": "STRING"},
                            "projects": {
                                "type": "ARRAY",
                                "items": {
                                    "type": "OBJECT",
                                    "properties": {
                                        "slug": {"type": "STRING"},
                                        "title": {"type": "STRING"},
                                        "category": {"type": "STRING"},
                                        "location_name": {"type": "STRING"},
                                        "lat": {"type": "NUMBER"},
                                        "lon": {"type": "NUMBER"},
                                        "sensors": {"type": "ARRAY", "items": {"type": "STRING"}},
                                        "summary": {"type": "STRING"},
                                        "methodology_html": {"type": "STRING"},
                                    },
                                    "required": [
                                        "slug", "title", "category", "location_name",
                                        "lat", "lon", "sensors", "summary", "methodology_html"
                                    ],
                                },
                            },
                        },
                        "required": ["readme_md", "projects"],
                    },
                    temperature=0.2,
                ),
            )
            return json.loads(response.text)
        except Exception as e:
            print(f"Model {model_id} gagal: {e}")
            last_error = e

    print(f"ERROR FATAL: Semua model Gemini gagal: {last_error}")
    sys.exit(1)
