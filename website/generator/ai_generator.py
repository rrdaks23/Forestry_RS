import os
import sys
import json
import time
from google import genai
from google.genai import types

CANDIDATE_MODELS = [
    "gemini-3.8-flash",
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
]


def get_gemini_client():
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        print("ERROR: GEMINI_API_KEY tidak ditemukan! Tambahkan di Settings -> Secrets and variables -> Actions.")
        sys.exit(1)
    return genai.Client(api_key=api_key)


def build_offline_fallback(config: dict, notebooks_payload: list) -> dict:
    """Fallback otomatis jika seluruh server Gemini sedang 503 high demand."""
    pages_url = f"https://{config['repo_owner']}.github.io/{config['repo_name']}/"
    projects = []
    rows = []

    for idx, item in enumerate(notebooks_payload, start=1):
        slug = item["slug"]
        title = item["filename"].replace(".ipynb", "").replace("_", " ").title()
        manual_rep = item.get("manual_report", "").strip()
        summary_text = (
            manual_rep[:260].replace("\n", " ") + ("..." if len(manual_rep) > 260 else "")
            if manual_rep
            else f"Modul analisis spasial dari {item['filename']}."
        )
        brief_text = manual_rep if manual_rep else f"Ringkasan modul {item['filename']} (mode fallback offline)."

        projects.append({
            "slug": slug,
            "title": title,
            "category": "Analisis Spasial & Pemodelan",
            "location_name": "Indonesia",
            "lat": config.get("default_map_center", [-2.2, 116.5])[0],
            "lon": config.get("default_map_center", [-2.2, 116.5])[1],
            "sensors": ["Google Earth Engine", "Python GIS"],
            "summary": summary_text,
            "brief_report": brief_text,
            "methodology_html": f"<p>{brief_text}</p>",
        })
        rows.append(
            f"| {idx} | [{item['filename']}]({item['github_url']}) | {summary_text} | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]({item['colab_url']}) |"
        )

    readme_md = (
        f"<div align=\"center\">\n\n"
        f"# {config['repo_name']}\n\n"
        f"**{config['site_subtitle']}**\n\n"
        f"[![Live WebGIS](https://img.shields.io/badge/Live_WebGIS-Buka_Peta_Interaktif-10b981?style=for-the-badge)]({pages_url})\n\n"
        f"</div>\n\n"
        f"## Daftar Modul Analisis\n\n"
        f"| No | Skrip Notebook | Ringkasan | Colab |\n"
        f"|---|---|---|---|\n"
        + "\n".join(rows)
        + f"\n\n---\nDikembangkan oleh **{config['author']}** (@{config['repo_owner']}).\n"
    )
    return {"readme_md": readme_md, "projects": projects}


def generate_ai_content(config: dict, notebooks_payload: list) -> dict:
    if not notebooks_payload:
        print("PERINGATAN: Tidak ditemukan file .ipynb di root repository.")
        return {
            "readme_md": f"# {config['repo_name']}\n\nBelum ada file `.ipynb` di root repository.\n",
            "projects": [],
        }

    client = get_gemini_client()
    pages_url = f"https://{config['repo_owner']}.github.io/{config['repo_name']}/"

    compact_payload = []
    for item in notebooks_payload:
        copy_item = dict(item)
        if len(copy_item.get("content", "")) > 4500:
            copy_item["content"] = copy_item["content"][:4500] + "\n... [dipotong] ..."
        compact_payload.append(copy_item)

    prompt = f"""
Kamu adalah pakar Remote Sensing, Kehutanan, Klimatologi, Google Earth Engine, dan WebGIS Developer.
Analisis daftar modul pada repository `{config['repo_owner']}/{config['repo_name']}` berikut ini:

{json.dumps(compact_payload, ensure_ascii=False, indent=2)}

ATURAN PRIORITAS INPUT MANUAL:
- Jika `manual_report` tidak kosong, wajib gunakan seluruh data, lokasi, angka, dan temuan dari `manual_report` sebagai sumber utama untuk menyusun `summary`, `brief_report`, dan `methodology_html`.
- Jika `nb_read_error` tidak kosong, tetap hasilkan ringkasan lengkap berdasarkan `manual_report`, nama file, dan daftar `assets`.

URL WebGIS GitHub Pages: {pages_url}

Hasilkan JSON valid berisi:
1. `readme_md`: Dokumentasi `README.md` lengkap berbahasa Indonesia dengan header terpusat (`<div align="center">`), judul **{config['repo_name']}**, tombol **Live WebGIS** menuju `{pages_url}`, diagram Mermaid (`graph LR`), tabel daftar notebook di root repository (Nomor, Nama File + link `github_url`, Lokasi Kajian & Sensor, Ringkasan Laporan, tombol Colab), galeri `![caption](readme_path)` jika ada gambar di `assets`, dan kredit **{config['author']} (@{config['repo_owner']})**.
2. `projects`: Array objek untuk setiap modul dengan field:
   - `slug`: harus sama persis dengan `slug` input.
   - `title`: judul riset yang informatif.
   - `category`: kategori riset yang sesuai (maksimal 3 kata).
   - `location_name`: nama lokasi kajian di Indonesia.
   - `lat`: koordinat lintang desimal float akurat untuk lokasi kajian tersebut.
   - `lon`: koordinat bujur desimal float akurat untuk lokasi kajian tersebut.
   - `sensors`: array string sensor/platform yang digunakan (misalnya `["Sentinel-2", "Landsat 8/9", "Google Earth Engine"]`).
   - `summary`: ringkasan padat 2-3 kalimat.
   - `brief_report`: laporan singkat terstruktur (3-5 poin ringkas temuan utama) dalam bahasa Indonesia.
   - `methodology_html`: penjelasan metodologi & temuan dalam HTML bersih (`<p>`, `<ul>`, `<li>`, `<strong>`).
"""

    for model_id in CANDIDATE_MODELS:
        for attempt in range(1, 4):
            try:
                print(f"Memanggil Gemini ({model_id}, percobaan {attempt}/3)...")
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
                                            "brief_report": {"type": "STRING"},
                                            "methodology_html": {"type": "STRING"},
                                        },
                                        "required": [
                                            "slug", "title", "category", "location_name",
                                            "lat", "lon", "sensors", "summary", "brief_report", "methodology_html"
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
                err_str = str(e)
                print(f"Model {model_id} gagal (percobaan {attempt}): {type(e).__name__} -> {err_str}")
                if "503" in err_str or "429" in err_str or "UNAVAILABLE" in err_str:
                    wait_sec = attempt * 10
                    print(f"Server sibuk (503/429). Menunggu {wait_sec} detik sebelum mencoba ulang...")
                    time.sleep(wait_sec)
                else:
                    break

    print("PERINGATAN: Semua model Gemini sedang sibuk (503). Menggunakan fallback offline dari laporan.md agar build tetap sukses.")
    return build_offline_fallback(config, notebooks_payload)
