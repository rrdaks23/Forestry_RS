import json
import os
import re
import sys
import time
from pathlib import Path
from google import genai
from google.genai import types

CANDIDATE_MODELS = [
    "gemini-3.8-flash",
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
]

IMAGE_MODELS = [
    "gemini-2.5-flash-image",
    "gemini-2.0-flash-preview-image-generation",
]

HEX_RE = re.compile(r"^#[0-9a-fA-F]{6}$")

THEME_PRESETS = {
    "mangrove": {
        "key": "mangrove",
        "pattern": "mangrove",
        "label": "Pesisir & Mangrove",
        "icon": "🌊",
        "primary": "#14b8a6",
        "secondary": "#06b6d4",
        "accent": "#5eead4",
        "highlight": "#fb923c",
        "bg_dark": "#041418",
        "bg_card": "rgba(6, 30, 36, 0.85)",
        "border": "rgba(20, 184, 166, 0.40)",
        "hero_gradient": "linear-gradient(135deg, rgba(3, 22, 28, 0.90) 0%, rgba(8, 52, 60, 0.78) 55%, rgba(251, 146, 60, 0.24) 100%)",
        "badge_bg": "rgba(20, 184, 166, 0.20)",
        "badge_text": "#5eead4",
        "explainer": {
            "title": "Mengenal Ekosistem Mangrove & Karbon Biru",
            "description": "Hutan mangrove adalah benteng alami pesisir yang menyerap gelombang pasang, melindungi garis pantai dari abrasi, dan menyimpan karbon biru hingga berkali-kali lipat lebih besar per hektare dibanding hutan darat biasa. Pemetaan Sentinel-1/2 dan Mangrove Vegetation Index (MVI) memudahkan pemantauan kerapatan tajuk dan kesehatan ekosistem secara berkala.",
            "highlights": [
                "Akar tunjang menahan sedimen dan meredam energi gelombang laut.",
                "Indeks MVI & NDVI membedakan kerapatan tajuk mangrove dari vegetasi darat.",
                "Kombinasi optik (Sentinel-2) dan radar (Sentinel-1 SAR) menembus tutupan awan pesisir.",
            ],
        },
    },
    "forest": {
        "key": "forest",
        "pattern": "forest",
        "label": "Konservasi Hutan Tropis",
        "icon": "🌳",
        "primary": "#10b981",
        "secondary": "#0ea5e9",
        "accent": "#6ee7b7",
        "highlight": "#fbbf24",
        "bg_dark": "#04130e",
        "bg_card": "rgba(7, 28, 22, 0.85)",
        "border": "rgba(16, 185, 129, 0.40)",
        "hero_gradient": "linear-gradient(135deg, rgba(4, 22, 16, 0.90) 0%, rgba(6, 44, 34, 0.78) 55%, rgba(251, 191, 36, 0.20) 100%)",
        "badge_bg": "rgba(16, 185, 129, 0.20)",
        "badge_text": "#6ee7b7",
        "explainer": {
            "title": "Mengenal Peran Benteng Ekologis Hutan Primer",
            "description": "Kawasan konservasi hutan tropis seperti Taman Nasional Gunung Leuser berfungsi sebagai pengatur iklim mikro, penyangga hidrologi, dan benteng keanekaragaman hayati. Perbandingan antara inti kawasan lindung dan zona penyangga (buffer) membantu mengukur efektivitas perlindungan hutan terhadap tekanan lahan dan kenaikan suhu permukaan (LST).",
            "highlights": [
                "Hutan primer menjaga suhu permukaan lebih sejuk dibanding area terbuka.",
                "Integrasi Landsat, Sentinel, GEDI, dan VIIRS mengungkap tekanan deforestasi.",
                "Uji statistik deret waktu membuktikan kestabilan stok karbon di dalam kawasan.",
            ],
        },
    },
    "biomass": {
        "key": "biomass",
        "pattern": "biomass",
        "label": "Biomassa & Karbon",
        "icon": "🌿",
        "primary": "#84cc16",
        "secondary": "#06b6d4",
        "accent": "#d9f99d",
        "highlight": "#f59e0b",
        "bg_dark": "#071206",
        "bg_card": "rgba(16, 30, 11, 0.85)",
        "border": "rgba(132, 204, 22, 0.40)",
        "hero_gradient": "linear-gradient(135deg, rgba(9, 22, 6, 0.90) 0%, rgba(26, 50, 12, 0.78) 55%, rgba(245, 158, 11, 0.22) 100%)",
        "badge_bg": "rgba(132, 204, 22, 0.20)",
        "badge_text": "#d9f99d",
        "explainer": {
            "title": "Apa Itu Biomassa di Atas Permukaan Tanah (AGB)?",
            "description": "Biomassa hutan (Above Ground Biomass / AGB) adalah total massa material hidup tumbuhan di atas permukaan tanah—meliputi batang, cabang, ranting, dan daun—yang biasanya dinyatakan dalam ton/ha. Sekitar 47% dari biomassa kering adalah karbon tersimpan, sehingga pemetaan AGB menjadi kunci utama dalam mitigasi perubahan iklim dan perdagangan karbon.",
            "highlights": [
                "Semakin rapat dan tinggi tajuk pohon, semakin besar stok AGB dan karbon.",
                "Gabungan citra optik (Sentinel-2) dan radar (Sentinel-1 SAR) meningkatkan akurasi prediksi.",
                "Kalibrasi dengan data global seperti ESA CCI / LiDAR GEDI memperkuat validasi spasial.",
            ],
        },
    },
    "prosail": {
        "key": "prosail",
        "pattern": "prosail",
        "label": "Transfer Radiatif & PINN",
        "icon": "🛰️",
        "primary": "#a78bfa",
        "secondary": "#22d3ee",
        "accent": "#ddd6fe",
        "highlight": "#34d399",
        "bg_dark": "#0b081b",
        "bg_card": "rgba(22, 16, 46, 0.85)",
        "border": "rgba(167, 139, 250, 0.40)",
        "hero_gradient": "linear-gradient(135deg, rgba(15, 10, 38, 0.90) 0%, rgba(34, 22, 70, 0.78) 55%, rgba(34, 211, 238, 0.22) 100%)",
        "badge_bg": "rgba(167, 139, 250, 0.20)",
        "badge_text": "#ddd6fe",
        "explainer": {
            "title": "Mengenal Model Transfer Radiatif PROSAIL & PINN",
            "description": "PROSAIL memodelkan secara fisika bagaimana cahaya matahari berinteraksi dengan daun dan struktur kanopi sebelum dipantulkan kembali ke sensor satelit. Dengan menggabungkannya bersama Physics-Informed Neural Network (PINN), kita dapat menginversi citra Sentinel-2 untuk mengekstrak parameter biofisik penting seperti LAI, kadar klorofil (Cab), dan kadar air kanopi (Cw).",
            "highlights": [
                "LAI (Leaf Area Index) mengukur kerapatan luas daun per satuan luas lahan.",
                "Cab (klorofil) menjadi indikator kesehatan fotosintesis dan stres vegetasi.",
                "Cw (kadar air) membantu memantau respons kekeringan musiman secara kuartalan.",
            ],
        },
    },
    "thermal": {
        "key": "thermal",
        "pattern": "thermal",
        "label": "Termal & UHI",
        "icon": "🔥",
        "primary": "#f97316",
        "secondary": "#ef4444",
        "accent": "#fdba74",
        "highlight": "#14b8a6",
        "bg_dark": "#160904",
        "bg_card": "rgba(38, 16, 8, 0.85)",
        "border": "rgba(249, 115, 22, 0.40)",
        "hero_gradient": "linear-gradient(135deg, rgba(34, 11, 4, 0.90) 0%, rgba(66, 23, 10, 0.78) 55%, rgba(20, 184, 166, 0.20) 100%)",
        "badge_bg": "rgba(249, 115, 22, 0.20)",
        "badge_text": "#fdba74",
        "explainer": {
            "title": "Mengenal Fenomena Termal & Pulau Panas",
            "description": "Perubahan tutupan vegetasi menjadi lahan terbuka atau terbangun mengurangi pendinginan alami melalui evapotranspirasi sehingga memicu lonjakan suhu permukaan tanah (LST). Pemantauan satelit termal membantu menemukan zona rawan panas dan mengarahkan prioritas penghijauan.",
            "highlights": [
                "Band termal Landsat 8/9 memetakan anomali suhu permukaan secara multitemporal.",
                "Korelasi negatif antara NDVI dan LST menegaskan peran pendinginan vegetasi.",
                "Informasi spasial menjadi dasar perencanaan ruang terbuka hijau dan mitigasi iklim.",
            ],
        },
    },
    "hydrology": {
        "key": "hydrology",
        "pattern": "hydrology",
        "label": "DAS & Hidrologi",
        "icon": "💧",
        "primary": "#3b82f6",
        "secondary": "#22d3ee",
        "accent": "#93c5fd",
        "highlight": "#10b981",
        "bg_dark": "#040d1d",
        "bg_card": "rgba(8, 22, 46, 0.85)",
        "border": "rgba(59, 130, 246, 0.40)",
        "hero_gradient": "linear-gradient(135deg, rgba(4, 14, 34, 0.90) 0%, rgba(10, 34, 70, 0.78) 55%, rgba(16, 185, 129, 0.20) 100%)",
        "badge_bg": "rgba(59, 130, 246, 0.20)",
        "badge_text": "#93c5fd",
        "explainer": {
            "title": "Mengenal Dinamika Hidrologi & Daerah Aliran Sungai",
            "description": "Kualitas tata air di suatu DAS sangat ditentukan oleh curah hujan, topografi, dan tutupan hutan di bagian hulu. Integrasi data presipitasi satelit dengan pengamatan lapangan menghasilkan model aliran yang lebih akurat untuk pengelolaan air dan mitigasi banjir.",
            "highlights": [
                "Tutupan hutan hulu meningkatkan infiltrasi dan menahan limpasan permukaan.",
                "Data satelit curah hujan menjembatani minimnya stasiun pengukur di wilayah terpencil.",
                "Koreksi bias memastikan keandalan input bagi pemodelan hidrologi DAS.",
            ],
        },
    },
}


def infer_theme_for_project(text: str, priority_text: str = "") -> dict:
    """Pilih preset tema otomatis: prioritaskan nama skrip/judul, lalu isi laporan.md."""
    def _match(t: str) -> dict | None:
        if any(k in t for k in ("mangrove", "pesisir", "coastal", "estuari", "angke")):
            return dict(THEME_PRESETS["mangrove"])
        if any(k in t for k in ("prosail", "radiatif", "radiative", "pinn", "klorofil", "inversi")):
            return dict(THEME_PRESETS["prosail"])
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
    """Gabungkan tema hasil Gemini dengan fallback preset agar warna dan pola selalu valid."""
    base = infer_theme_for_project(fallback_text, priority_text=priority_text)
    if not isinstance(raw_theme, dict):
        return base

    primary = _valid_hex(raw_theme.get("primary", ""), base["primary"])
    secondary = _valid_hex(raw_theme.get("secondary", ""), base["secondary"])
    accent = _valid_hex(raw_theme.get("accent", ""), base["accent"])
    highlight = _valid_hex(raw_theme.get("highlight", ""), base["highlight"])
    bg_dark = _valid_hex(raw_theme.get("bg_dark", ""), base["bg_dark"])
    bg_card_hex = _valid_hex(raw_theme.get("bg_card", ""), "")
    bg_card = _hex_to_rgba(bg_card_hex, 0.85) if bg_card_hex else base["bg_card"]

    label = str(raw_theme.get("label") or base["label"]).strip()[:40]
    icon = str(raw_theme.get("icon") or base["icon"]).strip()[:8]
    pattern = str(raw_theme.get("pattern") or base["pattern"]).strip().lower()
    if pattern not in THEME_PRESETS:
        pattern = base["pattern"]

    return {
        "key": str(raw_theme.get("key") or base["key"]).strip()[:32],
        "pattern": pattern,
        "label": label,
        "icon": icon,
        "primary": primary,
        "secondary": secondary,
        "accent": accent,
        "highlight": highlight,
        "bg_dark": bg_dark,
        "bg_card": bg_card,
        "border": _hex_to_rgba(primary, 0.40),
        "hero_gradient": (
            f"linear-gradient(135deg, {_hex_to_rgba(bg_dark, 0.90)} 0%, "
            f"{_hex_to_rgba(primary, 0.28)} 52%, {_hex_to_rgba(highlight, 0.22)} 100%)"
        ),
        "badge_bg": _hex_to_rgba(primary, 0.20),
        "badge_text": accent,
        "explainer": base["explainer"],
    }


def normalize_explainer(raw_exp: dict | None, theme: dict) -> dict:
    base = theme.get("explainer") or THEME_PRESETS["forest"]["explainer"]
    if not isinstance(raw_exp, dict):
        return base
    title = str(raw_exp.get("title") or base["title"]).strip()
    desc = str(raw_exp.get("description") or base["description"]).strip()
    highlights = raw_exp.get("highlights")
    if not isinstance(highlights, list) or not highlights:
        highlights = base["highlights"]
    return {
        "title": title[:120],
        "description": desc[:700],
        "highlights": [str(h).strip()[:200] for h in highlights[:4]],
    }


def get_gemini_client():
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        print("ERROR: GEMINI_API_KEY tidak ditemukan! Tambahkan di Settings -> Secrets and variables -> Actions.")
        sys.exit(1)
    return genai.Client(api_key=api_key)


def generate_cover_image_if_missing(slug: str, title: str, theme: dict, summary: str, images_dir: Path) -> str | None:
    """Buat gambar cover sinematik ilmiah otomatis untuk notebook .ipynb baru bila belum ada."""
    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        existing = images_dir / f"{slug}{ext}"
        if existing.exists():
            return f"assets/images/{existing.name}"

    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return None

    try:
        client = genai.Client(api_key=api_key)
        images_dir.mkdir(parents=True, exist_ok=True)
        prompt = (
            f"Cinematic ultra-realistic scientific editorial photograph illustrating: {title}. "
            f"Topic context: {summary[:220]}. Indonesian tropical forestry and satellite remote sensing theme. "
            f"Vibrant dark color palette inspired by {theme.get('primary', '#10b981')}, "
            f"{theme.get('secondary', '#06b6d4')}, and {theme.get('highlight', '#fbbf24')}. "
            f"No text, no labels, no watermarks, 16:9 widescreen."
        )
        for img_model in IMAGE_MODELS:
            try:
                print(f"Mencoba generate cover otomatis untuk '{slug}' ({img_model})...")
                resp = client.models.generate_content(
                    model=img_model,
                    contents=prompt,
                    config=types.GenerateContentConfig(response_modalities=["IMAGE"]),
                )
                for part in getattr(resp, "candidates", [None])[0].content.parts:
                    inline = getattr(part, "inline_data", None)
                    if inline and getattr(inline, "data", None):
                        out_path = images_dir / f"{slug}.png"
                        out_path.write_bytes(inline.data)
                        print(f"Cover otomatis berhasil dibuat: {out_path}")
                        return f"assets/images/{out_path.name}"
            except Exception as inner_e:
                print(f"Info: {img_model} dilewati untuk '{slug}': {inner_e}")
    except Exception as e:
        print(f"Info: Auto-generate cover dilewati untuk '{slug}': {e}")
    return None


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
            "topic_explainer": normalize_explainer(None, theme),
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
- Jika `manual_report` tidak kosong, wajib gunakan seluruh data, lokasi, angka, dan temuan dari `manual_report` sebagai sumber utama untuk menyusun `summary`, `brief_report`, `methodology_html`, `theme`, dan `topic_explainer`.
- Jika `nb_read_error` tidak kosong, tetap hasilkan ringkasan lengkap berdasarkan `manual_report`, nama file, dan daftar `assets`.

ATURAN TEMA VISUAL DINAMIS (`theme`):
- Setiap proyek WAJIB memiliki tema warna gelap yang **vibrant, tri-color (3 warna harmonis), dan BERBEDA** sesuai topik risetnya (mis. mangrove/pesisir = teal + cyan + coral, hutan/konservasi = emerald + sky + gold, biomassa/karbon = lime + amber + cyan, PROSAIL = violet + cyan + mint, termal/UHI = oranye + merah + teal, hidrologi = biru + aqua + emerald).
- Gunakan format warna hex 6 digit valid (`#RRGGBB`) untuk `primary`, `secondary`, `accent`, `highlight`, `bg_dark`, dan `bg_card`.
- Isi `pattern` dengan salah satu: `["mangrove", "forest", "biomass", "prosail", "thermal", "hydrology"]`.

ATURAN `topic_explainer`:
- Berikan penjelasan ilmiah singkat & mudah dipahami (seperti *"Apa Itu Biomassa (AGB)?"* atau *"Mengenal Ekosistem Mangrove"*) terdiri dari `title`, `description` (2-3 kalimat), dan `highlights` (3 poin ringkas).

URL WebGIS GitHub Pages: {pages_url}

Hasilkan JSON valid berisi:
1. `readme_md`: Dokumentasi `README.md` lengkap berbahasa Indonesia dengan header terpusat (`<div align="center">`), judul **{config['repo_name']}**, tombol **Live WebGIS** menuju `{pages_url}`, diagram Mermaid (`graph LR`), tabel daftar notebook di root repository (Nomor, Nama File + link `github_url`, Lokasi Kajian & Sensor, Ringkasan Laporan, tombol Colab), galeri `![caption](readme_path)` jika ada gambar di `assets`, dan kredit **{config['author']} (@{config['repo_owner']})**.
2. `projects`: Array objek untuk setiap modul.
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
                                                    "pattern": {"type": "STRING"},
                                                    "label": {"type": "STRING"},
                                                    "icon": {"type": "STRING"},
                                                    "primary": {"type": "STRING"},
                                                    "secondary": {"type": "STRING"},
                                                    "accent": {"type": "STRING"},
                                                    "highlight": {"type": "STRING"},
                                                    "bg_dark": {"type": "STRING"},
                                                    "bg_card": {"type": "STRING"},
                                                },
                                                "required": ["label", "icon", "primary", "secondary", "accent", "highlight", "bg_dark"],
                                            },
                                            "topic_explainer": {
                                                "type": "OBJECT",
                                                "properties": {
                                                    "title": {"type": "STRING"},
                                                    "description": {"type": "STRING"},
                                                    "highlights": {"type": "ARRAY", "items": {"type": "STRING"}},
                                                },
                                                "required": ["title", "description", "highlights"],
                                            },
                                        },
                                        "required": [
                                            "slug", "title", "category", "location_name",
                                            "lat", "lon", "sensors", "summary", "brief_report",
                                            "methodology_html", "theme", "topic_explainer"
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
                    p["topic_explainer"] = normalize_explainer(p.get("topic_explainer"), p["theme"])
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
