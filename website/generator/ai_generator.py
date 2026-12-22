import json
import os
import re
import sys
import time
from google import genai
from google.genai import types

CANDIDATE_MODELS = [
    "gemini-3.8-flash",
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
]

HEX_RE = re.compile(r"^#[0-9a-fA-F]{6}$")

THEME_PRESETS = {
    "mangrove": {
        "key": "mangrove",
        "label": "Pesisir & Mangrove",
        "icon": "🌊",
        "primary": "#14b8a6",
        "secondary": "#06b6d4",
        "accent": "#2dd4bf",
        "bg_dark": "#031317",
        "bg_card": "rgba(6, 30, 36, 0.88)",
        "border": "rgba(20, 184, 166, 0.35)",
        "hero_gradient": "linear-gradient(135deg, rgba(3, 24, 30, 0.96) 0%, rgba(7, 45, 52, 0.92) 55%, rgba(11, 66, 68, 0.88) 100%)",
        "badge_bg": "rgba(20, 184, 166, 0.16)",
        "badge_text": "#5eead4",
    },
    "thermal": {
        "key": "thermal",
        "label": "Termal & UHI",
        "icon": "🔥",
        "primary": "#f97316",
        "secondary": "#ef4444",
        "accent": "#fb923c",
        "bg_dark": "#160904",
        "bg_card": "rgba(38, 16, 8, 0.88)",
        "border": "rgba(249, 115, 22, 0.35)",
        "hero_gradient": "linear-gradient(135deg, rgba(34, 11, 4, 0.96) 0%, rgba(66, 23, 10, 0.92) 55%, rgba(92, 32, 16, 0.88) 100%)",
        "badge_bg": "rgba(249, 115, 22, 0.16)",
        "badge_text": "#fdba74",
    },
    "solar_floating": {
        "key": "solar_floating",
        "label": "PLTS Terapung & Danau",
        "icon": "☀️",
        "primary": "#0ea5e9",
        "secondary": "#fbbf24",
        "accent": "#38bdf8",
        "bg_dark": "#04111e",
        "bg_card": "rgba(8, 28, 48, 0.88)",
        "border": "rgba(14, 165, 233, 0.35)",
        "hero_gradient": "linear-gradient(135deg, rgba(4, 18, 36, 0.96) 0%, rgba(9, 41, 68, 0.92) 55%, rgba(56, 48, 18, 0.85) 100%)",
        "badge_bg": "rgba(251, 191, 36, 0.16)",
        "badge_text": "#fde68a",
    },
    "solar": {
        "key": "solar",
        "label": "Energi Surya & PLTS",
        "icon": "⚡",
        "primary": "#f59e0b",
        "secondary": "#eab308",
        "accent": "#fbbf24",
        "bg_dark": "#120d03",
        "bg_card": "rgba(33, 24, 7, 0.88)",
        "border": "rgba(245, 158, 11, 0.35)",
        "hero_gradient": "linear-gradient(135deg, rgba(24, 16, 4, 0.96) 0%, rgba(52, 34, 8, 0.92) 55%, rgba(74, 48, 10, 0.88) 100%)",
        "badge_bg": "rgba(245, 158, 11, 0.16)",
        "badge_text": "#fcd34d",
    },
    "hydrology": {
        "key": "hydrology",
        "label": "DAS & Hidrologi",
        "icon": "💧",
        "primary": "#3b82f6",
        "secondary": "#22d3ee",
        "accent": "#60a5fa",
        "bg_dark": "#040d1d",
        "bg_card": "rgba(8, 22, 46, 0.88)",
        "border": "rgba(59, 130, 246, 0.35)",
        "hero_gradient": "linear-gradient(135deg, rgba(4, 14, 34, 0.96) 0%, rgba(10, 32, 66, 0.92) 55%, rgba(12, 52, 82, 0.88) 100%)",
        "badge_bg": "rgba(59, 130, 246, 0.16)",
        "badge_text": "#93c5fd",
    },
    "prosail": {
        "key": "prosail",
        "label": "Transfer Radiatif & PINN",
        "icon": "🛰️",
        "primary": "#a78bfa",
        "secondary": "#34d399",
        "accent": "#c4b5fd",
        "bg_dark": "#0b0818",
        "bg_card": "rgba(22, 16, 44, 0.88)",
        "border": "rgba(167, 139, 250, 0.35)",
        "hero_gradient": "linear-gradient(135deg, rgba(16, 10, 38, 0.96) 0%, rgba(30, 20, 62, 0.92) 55%, rgba(14, 48, 46, 0.88) 100%)",
        "badge_bg": "rgba(167, 139, 250, 0.16)",
        "badge_text": "#ddd6fe",
    },
    "biomass": {
        "key": "biomass",
        "label": "Biomassa & Karbon",
        "icon": "🌿",
        "primary": "#84cc16",
        "secondary": "#10b981",
        "accent": "#a3e635",
        "bg_dark": "#071204",
        "bg_card": "rgba(16, 30, 9, 0.88)",
        "border": "rgba(132, 204, 22, 0.35)",
        "hero_gradient": "linear-gradient(135deg, rgba(10, 24, 6, 0.96) 0%, rgba(22, 46, 12, 0.92) 55%, rgba(12, 54, 34, 0.88) 100%)",
        "badge_bg": "rgba(132, 204, 22, 0.16)",
        "badge_text": "#d9f99d",
    },
    "forest": {
        "key": "forest",
        "label": "Konservasi Hutan Tropis",
        "icon": "🌳",
        "primary": "#10b981",
        "secondary": "#14b8a6",
        "accent": "#34d399",
        "bg_dark": "#04110b",
        "bg_card": "rgba(7, 26, 18, 0.88)",
        "border": "rgba(16, 185, 129, 0.35)",
        "hero_gradient": "linear-gradient(135deg, rgba(4, 24, 15, 0.96) 0%, rgba(6, 40, 26, 0.92) 55%, rgba(13, 59, 46, 0.88) 100%)",
        "badge_bg": "rgba(16, 185, 129, 0.16)",
        "badge_text": "#6ee7b7",
    },
}


def infer_theme_for_project(text: str, priority_text: str = "") -> dict:
    """Pilih preset tema otomatis: prioritaskan nama skrip/judul, lalu isi laporan.md."""
    def _match(t: str) -> dict | None:
        if any(k in t for k in ("mangrove", "pesisir", "coastal", "estuari", "angke")):
            return dict(THEME_PRESETS["mangrove"])
        if any(k in t for k in ("prosail", "radiatif", "radiative", "pinn", "klorofil", "inversi")):
            return dict(THEME_PRESETS["prosail"])
        if any(k in t for k in ("terapung", "floating", "fpv", "danau")):
            return dict(THEME_PRESETS["solar_floating"])
        if any(k in t for k in ("plts", "solar", "surya", "lcoe", "npv", "fotovoltaik")):
            return dict(THEME_PRESETS["solar"])
        if any(k in t for k in ("biomassa", "biomass", "agb", "gedi", "lidar")):
            return dict(THEME_PRESETS["biomass"])
        if any(k in t for k in ("benteng", "leuser", "tngl", "konservasi")):
            return dict(THEME_PRESETS["forest"])
        if any(k in t for k in ("das ", "cileungsi", "presipitasi", "hidrologi", "chirps", "imerg", "swat", "banjir")):
            return dict(THEME_PRESETS["hydrology"])
        if any(k in t for k in ("uhi", "urban heat", "suhu permukaan", "lst", "termal", "thermal", "panas")):
            return dict(THEME_PRESETS["thermal"])
        return None

    if priority_text:
        hit = _match(priority_text.lower())
        if hit:
            return hit
    return _match((text or "").lower()) or dict(THEME_PRESETS["forest"])


def _valid_hex(val: str, default: str) -> str:
    if isinstance(val, str) and HEX_RE.match(val.strip()):
        return val.strip()
    return default


def _hex_to_rgba(hex_color: str, alpha: float) -> str:
    c = hex_color.lstrip("#")
    r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    return f"rgba({r}, {g}, {b}, {alpha})"


def normalize_theme(raw_theme: dict | None, fallback_text: str, priority_text: str = "") -> dict:
    """Gabungkan tema hasil Gemini dengan fallback preset agar warna selalu valid."""
    base = infer_theme_for_project(fallback_text, priority_text=priority_text)
    if not isinstance(raw_theme, dict):
        return base

    primary = _valid_hex(raw_theme.get("primary", ""), base["primary"])
    secondary = _valid_hex(raw_theme.get("secondary", ""), base["secondary"])
    accent = _valid_hex(raw_theme.get("accent", ""), base["accent"])
    bg_dark = _valid_hex(raw_theme.get("bg_dark", ""), base["bg_dark"])
    bg_card_hex = _valid_hex(raw_theme.get("bg_card", ""), "")
    bg_card = _hex_to_rgba(bg_card_hex, 0.88) if bg_card_hex else base["bg_card"]

    label = str(raw_theme.get("label") or base["label"]).strip()[:40]
    icon = str(raw_theme.get("icon") or base["icon"]).strip()[:8]

    return {
        "key": str(raw_theme.get("key") or base["key"]).strip()[:32],
        "label": label,
        "icon": icon,
        "primary": primary,
        "secondary": secondary,
        "accent": accent,
        "bg_dark": bg_dark,
        "bg_card": bg_card,
        "border": _hex_to_rgba(primary, 0.36),
        "hero_gradient": f"linear-gradient(135deg, {_hex_to_rgba(bg_dark, 0.96)} 0%, {_hex_to_rgba(primary, 0.22)} 55%, {_hex_to_rgba(secondary, 0.20)} 100%)",
        "badge_bg": _hex_to_rgba(primary, 0.16),
        "badge_text": accent,
    }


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
        theme = infer_theme_for_project(manual_rep, priority_text=f"{item['filename']} {slug}")

        projects.append({
            "slug": slug,
            "title": title,
            "category": theme["label"],
            "location_name": "Indonesia",
            "lat": config.get("default_map_center", [-2.2, 116.5])[0],
            "lon": config.get("default_map_center", [-2.2, 116.5])[1],
            "sensors": ["Google Earth Engine", "Python GIS"],
            "summary": summary_text,
            "brief_report": brief_text,
            "methodology_html": f"<p>{brief_text}</p>",
            "theme": theme,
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
    payload_by_slug = {}
    for item in notebooks_payload:
        copy_item = dict(item)
        if len(copy_item.get("content", "")) > 4500:
            copy_item["content"] = copy_item["content"][:4500] + "\n... [dipotong] ..."
        compact_payload.append(copy_item)
        payload_by_slug[item["slug"]] = item

    prompt = f"""
Kamu adalah pakar Remote Sensing, Kehutanan, Klimatologi, Google Earth Engine, dan WebGIS Developer.
Analisis daftar modul pada repository `{config['repo_owner']}/{config['repo_name']}` berikut ini:

{json.dumps(compact_payload, ensure_ascii=False, indent=2)}

ATURAN PRIORITAS INPUT MANUAL:
- Jika `manual_report` tidak kosong, wajib gunakan seluruh data, lokasi, angka, dan temuan dari `manual_report` sebagai sumber utama untuk menyusun `summary`, `brief_report`, `methodology_html`, dan `theme`.
- Jika `nb_read_error` tidak kosong, tetap hasilkan ringkasan lengkap berdasarkan `manual_report`, nama file, dan daftar `assets`.

ATURAN TEMA VISUAL DINAMIS (`theme`):
- Setiap proyek WAJIB memiliki tema warna gelap yang BERBEDA dan sesuai dengan topik risetnya (misalnya: mangrove/pesisir = teal/cyan, hutan/konservasi = emerald, biomassa/karbon = lime/hijau tua, PROSAIL/transfer radiatif = violet/teal, suhu/UHI/kebakaran = oranye/merah, hidrologi = biru/cyan).
- Gunakan format warna hex 6 digit valid (`#RRGGBB`) untuk `primary`, `secondary`, `accent`, `bg_dark`, dan `bg_card`. Pastikan kontras teks terang tetap tinggi di atas `bg_dark` dan `bg_card`.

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
   - `theme`: objek tema visual unik sesuai topik `laporan.md` / notebook (`key`, `label`, `icon`, `primary`, `secondary`, `accent`, `bg_dark`, `bg_card`).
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
                                            "theme": {
                                                "type": "OBJECT",
                                                "properties": {
                                                    "key": {"type": "STRING"},
                                                    "label": {"type": "STRING"},
                                                    "icon": {"type": "STRING"},
                                                    "primary": {"type": "STRING"},
                                                    "secondary": {"type": "STRING"},
                                                    "accent": {"type": "STRING"},
                                                    "bg_dark": {"type": "STRING"},
                                                    "bg_card": {"type": "STRING"},
                                                },
                                                "required": ["label", "icon", "primary", "secondary", "accent", "bg_dark"],
                                            },
                                        },
                                        "required": [
                                            "slug", "title", "category", "location_name",
                                            "lat", "lon", "sensors", "summary", "brief_report",
                                            "methodology_html", "theme"
                                        ],
                                    },
                                },
                            },
                            "required": ["readme_md", "projects"],
                        },
                        temperature=0.2,
                    ),
                )
                result = json.loads(response.text)
                for p in result.get("projects", []):
                    src = payload_by_slug.get(p.get("slug", ""), {})
                    priority_text = f"{src.get('filename', '')} {p.get('slug', '')} {p.get('title', '')}"
                    p["theme"] = normalize_theme(p.get("theme"), src.get("manual_report", ""), priority_text=priority_text)
                return result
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
