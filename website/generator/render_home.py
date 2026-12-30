import html
import json


def _default_theme() -> dict:
    return {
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
            "title": "Mengenal Ekosistem & Penginderaan Jauh Hutan Tropis",
            "description": "Data satelit membantu memantau tutupan hutan, stok karbon, dan kondisi biofisik kanopi secara cepat dan akurat.",
            "highlights": [
                "Pemantauan multitemporal mendeteksi perubahan tutupan hutan secara dini.",
                "Kombinasi sensor optik dan radar meningkatkan keandalan di wilayah berawan.",
                "Hasil WebGIS mendukung upaya konservasi dan pengambilan keputusan.",
            ],
        },
    }


def _theme_css_vars(theme: dict) -> str:
    t = {**_default_theme(), **(theme or {})}
    return (
        f"--theme-primary: {t['primary']}; "
        f"--theme-secondary: {t['secondary']}; "
        f"--theme-accent: {t['accent']}; "
        f"--theme-highlight: {t.get('highlight', '#fbbf24')}; "
        f"--theme-bg: {t['bg_dark']}; "
        f"--theme-card: {t['bg_card']}; "
        f"--theme-border: {t['border']}; "
        f"--theme-hero: {t['hero_gradient']}; "
        f"--theme-badge-bg: {t['badge_bg']}; "
        f"--theme-badge-text: {t['badge_text']};"
    )


def _wave_divider(fill_color: str = "var(--theme-bg)") -> str:
    return f"""
  <svg class="section-divider" viewBox="0 0 1440 48" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
    <path d="M0,24 C240,48 480,0 720,24 C960,48 1200,0 1440,24 L1440,48 L0,48 Z" fill="{fill_color}" fill-opacity="0.92"></path>
  </svg>"""


def _lightbox_html() -> str:
    return """
  <!-- Lightbox Modal Interaktif -->
  <div id="img-lightbox" class="hidden fixed inset-0 z-50 bg-black/90 backdrop-blur-sm flex flex-col items-center justify-center p-4 md:p-8">
    <button id="lightbox-close" type="button" class="lb-btn absolute top-5 right-5" title="Tutup (Esc)">&times;</button>
    <div class="flex items-center justify-center gap-3 md:gap-6 w-full max-w-6xl">
      <button id="lightbox-prev" type="button" class="lb-btn shrink-0" title="Sebelumnya (&larr;)">&lsaquo;</button>
      <img id="lightbox-img" src="" alt="" class="max-h-[78vh] max-w-[78vw] rounded-xl border border-white/20 shadow-2xl object-contain bg-slate-950/70">
      <button id="lightbox-next" type="button" class="lb-btn shrink-0" title="Berikutnya (&rarr;)">&rsaquo;</button>
    </div>
    <div class="mt-4 text-center space-y-1">
      <p id="lightbox-cap" class="text-sm text-slate-200"></p>
      <p id="lightbox-counter" class="text-xs font-mono text-slate-400"></p>
    </div>
  </div>
"""


def render_project_detail_page(config: dict, project: dict, nb_meta: dict) -> str:
    title = html.escape(project["title"])
    loc = html.escape(project["location_name"])
    theme = {**_default_theme(), **(project.get("theme") or {})}
    theme_vars = _theme_css_vars(theme)
    pattern = html.escape(theme.get("pattern", "forest"))
    cover_rel = f"../{nb_meta.get('cover_image') or 'assets/images/hero_forestry.jpg'}"
    theme_badge = f'<span class="px-3 py-1 rounded-full text-xs font-semibold theme-pill">{html.escape(theme["icon"])} {html.escape(theme["label"])}</span>'

    exp = project.get("topic_explainer") or theme.get("explainer") or _default_theme()["explainer"]
    exp_points = "".join(
        f'<li class="flex items-start gap-2.5 text-sm text-slate-200">'
        f'<span class="mt-1 w-2 h-2 rounded-full shrink-0" style="background: var(--theme-highlight);"></span>'
        f'<span>{html.escape(pt)}</span></li>'
        for pt in exp.get("highlights", [])
    )

    sensors_html = "".join(
        f'<span class="px-2.5 py-1 text-xs rounded-full theme-pill">{html.escape(s)}</span>'
        for s in project.get("sensors", [])
    )

    fallback_notice = ""
    if nb_meta.get("is_fallback"):
        fallback_notice = f"""
        <div class="rounded-xl p-4 badge-fallback text-xs space-y-1">
          <div class="font-bold uppercase tracking-wider">Mode Input Manual / Laporan Singkat Aktif</div>
          <p>Dirangkum otomatis oleh Gemini AI dari folder input <code>{html.escape(nb_meta.get('input_folder', ''))}/</code>.</p>
        </div>
        """

    assets_cards = []
    for item in nb_meta.get("assets", []):
        web_rel = f"../{item['web_path']}"
        cap = html.escape(item["caption"])
        if item["type"] == "image":
            assets_cards.append(f"""
            <div class="webgis-card rounded-xl p-4">
              <img src="{web_rel}" alt="{cap}" class="asset-thumb mb-3">
              <p class="text-xs font-mono" style="color: var(--theme-accent);">{html.escape(item['filename'])}</p>
              <p class="text-sm text-slate-200 mt-1">{cap}</p>
            </div>
            """)
        elif item["type"] == "map":
            assets_cards.append(f"""
            <div class="webgis-card rounded-xl p-4 col-span-full space-y-3">
              <div class="flex flex-wrap items-center justify-between gap-2">
                <div>
                  <p class="text-sm font-bold" style="color: var(--theme-accent);">🗺️ {cap}</p>
                  <p class="text-[11px] font-mono text-slate-400">{html.escape(item['filename'])}</p>
                </div>
                <a href="{web_rel}" target="_blank" rel="noopener noreferrer" class="px-3 py-1.5 rounded-lg text-xs font-bold theme-btn-primary">
                  Buka Peta Layar Penuh &#8599;
                </a>
              </div>
              <iframe src="{web_rel}" loading="lazy" class="w-full h-[460px] rounded-lg border bg-slate-950" style="border-color: var(--theme-border);"></iframe>
            </div>
            """)

    gallery_html = (
        f'<div class="grid grid-cols-1 md:grid-cols-2 gap-6">{"".join(assets_cards)}</div>'
        if assets_cards
        else f'<p class="text-sm text-slate-400 italic">Belum ada gambar. Anda dapat mengunggah gambar ke <code>{html.escape(nb_meta.get("input_folder", ""))}/</code>.</p>'
    )

    return f"""<!DOCTYPE html>
<html lang="id" style="{theme_vars}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — {html.escape(config['repo_name'])}</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="stylesheet" href="../assets/css/webgis.css">
</head>
<body class="theme-body min-h-screen flex flex-col" data-pattern="{pattern}">
  <div id="reading-progress"></div>

  <nav class="backdrop-blur-md sticky top-0 z-30 border-b" style="background: color-mix(in srgb, var(--theme-bg) 84%, transparent); border-color: var(--theme-border);">
    <div class="max-w-6xl mx-auto px-6 py-3.5 flex flex-wrap items-center justify-between gap-3">
      <a href="../index.html" class="font-semibold text-sm flex items-center gap-2 hover:opacity-80" style="color: var(--theme-accent);">
        &larr; Kembali ke WebGIS Utama
      </a>
      <div class="hidden md:flex items-center gap-5 text-xs text-slate-200/90 font-medium">
        <a href="#sec-ringkasan" class="hover:text-white">Ringkasan</a>
        <a href="#sec-topik" class="hover:text-white">Mengenal Topik</a>
        <a href="#sec-laporan" class="hover:text-white">Laporan</a>
        <a href="#sec-metodologi" class="hover:text-white">Metodologi</a>
        <a href="#sec-galeri" class="hover:text-white">Visualisasi ({len(assets_cards)})</a>
      </div>
      <span class="text-xs font-mono text-slate-300/80">{html.escape(nb_meta['filename'])}</span>
    </div>
  </nav>

  <!-- Hero Banner Sinematik Bertema -->
  <header id="sec-ringkasan" class="hero-cinematic">
    <img src="{cover_rel}" alt="{title}" class="hero-cinematic-bg">
    <div class="hero-cinematic-overlay">
      <div class="max-w-6xl mx-auto px-6 py-12 md:py-16 space-y-5">
        {fallback_notice}
        <div class="flex flex-wrap items-center gap-3 text-xs font-semibold uppercase tracking-wider" style="color: var(--theme-accent);">
          {theme_badge}
          <span class="px-2.5 py-1 rounded-full bg-black/35 border border-white/15 text-slate-200">{html.escape(project['category'])}</span>
          <span class="text-slate-200/90">{loc} ({project['lat']:.4f}, {project['lon']:.4f})</span>
        </div>
        <h1 class="text-3xl md:text-5xl font-extrabold text-white tracking-tight max-w-4xl leading-tight drop-shadow-lg">{title}</h1>
        <p class="text-slate-100/90 text-base md:text-lg max-w-3xl leading-relaxed">{html.escape(project['summary'])}</p>
        <div class="flex flex-wrap gap-2 pt-1">{sensors_html}</div>
        <div class="flex flex-wrap gap-3 pt-3">
          <a href="{nb_meta['colab_url']}" target="_blank" class="px-5 py-2.5 rounded-xl theme-btn-primary text-sm">
            Buka di Google Colab
          </a>
          <a href="{nb_meta['github_url']}" target="_blank" class="px-5 py-2.5 rounded-xl bg-slate-900/85 hover:bg-slate-800 border border-white/20 text-white text-sm font-semibold">
            Lihat Kode di GitHub
          </a>
        </div>
      </div>
      {_wave_divider("var(--theme-bg)")}
    </div>
  </header>

  <main class="max-w-6xl mx-auto px-6 py-10 flex-1 space-y-8 w-full">
    <!-- Blok Edukatif Visual: Mengenal Topik -->
    <section id="sec-topik" class="topic-explainer-card rounded-2xl p-6 md:p-8 grid grid-cols-1 lg:grid-cols-12 gap-6 items-center">
      <div class="lg:col-span-5">
        <div class="rounded-xl overflow-hidden border shadow-xl" style="border-color: var(--theme-border);">
          <img src="{cover_rel}" alt="{html.escape(exp['title'])}" class="asset-thumb w-full h-56 md:h-64 object-cover" style="height:240px; object-fit:cover;">
        </div>
      </div>
      <div class="lg:col-span-7 space-y-3">
        <span class="inline-block px-3 py-1 rounded-full text-[11px] font-bold uppercase tracking-wider" style="background: color-mix(in srgb, var(--theme-highlight) 20%, transparent); color: var(--theme-highlight); border: 1px solid color-mix(in srgb, var(--theme-highlight) 45%, transparent);">
          {html.escape(theme['icon'])} Mengenal Topik Riset
        </span>
        <h2 class="text-2xl font-bold text-white">{html.escape(exp['title'])}</h2>
        <p class="text-slate-200/90 leading-relaxed text-sm md:text-base">{html.escape(exp['description'])}</p>
        <ul class="space-y-2 pt-2">{exp_points}</ul>
      </div>
    </section>

    <section id="sec-laporan" class="webgis-card rounded-2xl p-8 border-l-4" style="border-left-color: var(--theme-highlight);">
      <h2 class="text-xl font-bold mb-3" style="color: var(--theme-highlight);">Laporan Singkat Hasil Analisis</h2>
      <p class="text-slate-200 whitespace-pre-line leading-relaxed">{html.escape(project.get('brief_report', ''))}</p>
    </section>

    <section id="sec-metodologi" class="webgis-card rounded-2xl p-8">
      <h2 class="text-xl font-bold mb-4" style="color: var(--theme-accent);">Metodologi &amp; Analisis Spasial</h2>
      <div class="prose prose-invert max-w-none text-slate-200/90 space-y-3 leading-relaxed">
        {project['methodology_html']}
      </div>
    </section>

    <section id="sec-galeri" class="space-y-4">
      <div class="flex flex-wrap items-center justify-between gap-2">
        <h2 class="text-xl font-bold text-white">Output Peta &amp; Visualisasi ({len(assets_cards)})</h2>
        <span class="text-xs text-slate-300">Klik gambar untuk memperbesar &amp; navigasi slide</span>
      </div>
      {gallery_html}
    </section>
  </main>

  <footer class="border-t py-6 text-center text-xs text-slate-300/80" style="border-color: var(--theme-border); background: color-mix(in srgb, var(--theme-primary) 8%, rgba(2,8,7,0.85));">
    {html.escape(config['repo_name'])} &mdash; Dikembangkan oleh {html.escape(config['author'])} (@{html.escape(config['repo_owner'])})
  </footer>

  {_lightbox_html()}
  <script src="../assets/js/webgis.js"></script>
</body>
</html>
"""


def render_home_page(config: dict, projects: list, nb_map: dict) -> str:
    total_assets = sum(len(nb_map[p["slug"]].get("assets", [])) for p in projects if p["slug"] in nb_map)
    categories = sorted({p["category"] for p in projects})
    all_sensors = sorted({s for p in projects for s in p.get("sensors", [])})

    cat_buttons = ['<button type="button" data-filter="ALL" class="cat-filter-btn filter-chip is-active px-3 py-1.5 rounded-lg text-xs font-semibold">Semua Kategori</button>']
    for c in categories:
        cat_buttons.append(
            f'<button type="button" data-filter="{html.escape(c)}" class="cat-filter-btn filter-chip px-3 py-1.5 rounded-lg text-xs font-semibold">{html.escape(c)}</button>'
        )

    sensor_buttons = ['<button type="button" data-sensor="ALL" class="sensor-filter-btn filter-chip is-active px-2.5 py-1 rounded-full text-[11px] font-medium">Semua Sensor</button>']
    for s in all_sensors[:10]:
        sensor_buttons.append(
            f'<button type="button" data-sensor="{html.escape(s)}" class="sensor-filter-btn filter-chip px-2.5 py-1 rounded-full text-[11px] font-medium">{html.escape(s)}</button>'
        )

    site_buttons = []
    project_cards = []
    gallery_tabs = []
    gallery_panels = []

    for idx, p in enumerate(projects):
        slug = p["slug"]
        meta = nb_map.get(slug, {})
        title = html.escape(p["title"])
        loc = html.escape(p["location_name"])
        cat = html.escape(p["category"])
        is_fb = meta.get("is_fallback", False)
        theme = {**_default_theme(), **(p.get("theme") or {})}
        p_color = theme["primary"]
        p_accent = theme["accent"]
        p_highlight = theme.get("highlight", "#fbbf24")
        p_icon = html.escape(theme["icon"])
        p_label = html.escape(theme["label"])
        sensors_pipe = html.escape("|".join(p.get("sensors", [])))
        cover_path = meta.get("cover_image") or "assets/images/hero_forestry.jpg"

        site_buttons.append(f"""
        <button type="button" data-slug="{slug}" onclick="flyToSite('{slug}')" class="site-jump-btn text-left p-3.5 rounded-xl border transition hover:-translate-y-0.5" style="background: linear-gradient(135deg, color-mix(in srgb, {p_color} 18%, rgba(4,17,14,0.92)), color-mix(in srgb, {p_highlight} 8%, rgba(4,17,14,0.92))); border-color: {p_color}55;">
          <div class="text-xs font-semibold flex items-center justify-between gap-2" style="color: {p_accent};">
            <span class="truncate">{p_icon} {loc}</span>
            <span class="w-2.5 h-2.5 rounded-full shrink-0" style="background: {p_color}; box-shadow: 0 0 8px {p_color};"></span>
          </div>
          <div class="text-sm font-bold text-white truncate mt-0.5">{title}</div>
          <div class="text-[11px] font-mono text-slate-300/75 mt-0.5">Lat: {p['lat']:.3f}, Lon: {p['lon']:.3f}</div>
        </button>
        """)

        sensors_badges = "".join(
            f'<span class="px-2 py-0.5 text-[11px] rounded border" style="background: {p_color}1f; color: {p_accent}; border-color: {p_color}48;">{html.escape(s)}</span>'
            for s in p.get("sensors", [])[:4]
        )

        fb_badge = (
            '<span class="px-2 py-0.5 text-[10px] rounded badge-fallback font-semibold">Manual</span>'
            if is_fb else ""
        )

        project_cards.append(f"""
        <article class="module-card webgis-card rounded-2xl overflow-hidden flex flex-col justify-between border-t-4" data-slug="{slug}" data-category="{cat}" data-sensors="{sensors_pipe}" style="border-top-color: {p_color};">
          <div>
            <a href="projects/{slug}.html" class="block card-cover-wrap">
              <img src="{cover_path}" alt="{title}" class="card-cover-img">
              <div class="card-cover-gradient"></div>
              <div class="absolute top-3 left-3 right-3 flex items-center justify-between gap-2">
                <span class="px-2.5 py-1 rounded-full text-[11px] font-bold backdrop-blur-md" style="background: rgba(3,12,10,0.72); color: {p_accent}; border: 1px solid {p_color}66;">{p_icon} {p_label}</span>
                {fb_badge}
              </div>
              <div class="absolute bottom-3 left-4 right-4">
                <p class="text-[11px] font-semibold uppercase tracking-wider" style="color: {p_highlight};">{loc}</p>
                <h3 class="text-lg font-extrabold text-white leading-snug">{title}</h3>
              </div>
            </a>
            <div class="p-5 space-y-3">
              <p class="text-sm text-slate-200/90 leading-relaxed">{html.escape(p['summary'])}</p>
              <div class="p-3 rounded-lg border text-xs text-slate-200/90" style="background: rgba(2,10,8,0.58); border-color: {p_color}38;">
                <strong class="block mb-1" style="color: {p_highlight};">Laporan Singkat:</strong>
                <span class="line-clamp-4">{html.escape(p.get('brief_report', ''))}</span>
              </div>
              <div class="flex flex-wrap gap-1.5 pt-1">{sensors_badges}</div>
            </div>
          </div>
          <div class="px-5 pb-5 pt-3 border-t border-slate-700/50 flex flex-wrap gap-2">
            <a href="projects/{slug}.html" class="px-3.5 py-1.5 rounded-lg text-xs font-bold transition hover:brightness-110" style="background: linear-gradient(135deg, {p_color}, {p_highlight}); color: #03110b;">
              Buka Laporan &amp; Detail
            </a>
            <button type="button" onclick="flyToSite('{slug}')" class="px-3 py-1.5 rounded-lg bg-slate-800/90 hover:bg-slate-700 text-slate-100 text-xs font-medium border border-slate-600/50">
              Terbang ke Peta
            </button>
            <a href="{meta.get('colab_url', '#')}" target="_blank" class="px-3 py-1.5 rounded-lg bg-slate-900 hover:bg-slate-800 text-slate-300 text-xs font-medium border border-slate-700/50">
              Colab
            </a>
          </div>
        </article>
        """)

        items = meta.get("assets", [])
        total_item_count = len(items)
        item_cards = []
        for it in items:
            if it["type"] == "image":
                item_cards.append(f"""
                <div class="webgis-card rounded-xl p-3">
                  <img src="{it['web_path']}" alt="{html.escape(it['caption'])}" class="asset-thumb mb-2">
                  <div class="text-xs font-mono" style="color: {p_accent};">{html.escape(it['filename'])}</div>
                  <div class="text-xs text-slate-300">{html.escape(it['caption'])}</div>
                </div>
                """)
            elif it["type"] == "map":
                item_cards.append(f"""
                <div class="webgis-card rounded-xl p-4 col-span-full space-y-2.5">
                  <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                      <div class="text-sm font-bold" style="color: {p_accent};">🗺️ {html.escape(it['caption'])}</div>
                      <div class="text-[11px] font-mono text-slate-400">{html.escape(it['filename'])}</div>
                    </div>
                    <a href="{it['web_path']}" target="_blank" rel="noopener noreferrer" class="px-3 py-1.5 rounded-lg text-xs font-bold" style="background: {p_color}; color: #03110b;">
                      Buka Peta Layar Penuh &#8599;
                    </a>
                  </div>
                  <iframe src="{it['web_path']}" loading="lazy" class="w-full h-[380px] rounded-lg border bg-slate-950" style="border-color: {p_color}48;"></iframe>
                </div>
                """)

        gallery_content = (
            f'<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">{"".join(item_cards)}</div>'
            if item_cards
            else f'<p class="text-xs text-slate-400">Belum ada gambar atau peta HTML. Unggah file ke <code>{html.escape(meta.get("input_folder", ""))}/</code> untuk ditampilkan otomatis di sini.</p>'
        )

        active_cls = "is-active" if idx == 0 else ""
        hidden_cls = "" if idx == 0 else "hidden"

        gallery_tabs.append(f"""
        <button type="button" data-tab="{slug}" class="gallery-tab {active_cls} px-4 py-2 rounded-xl text-xs font-semibold flex items-center gap-2" style="--tab-color: {p_color};">
          <span>{p_icon}</span>
          <span>{title}</span>
          <span class="px-1.5 py-0.5 rounded-full text-[10px] bg-black/35 font-mono">{total_item_count}</span>
        </button>
        """)

        gallery_panels.append(f"""
        <div class="gallery-panel {hidden_cls} rounded-2xl p-6 border space-y-4" data-panel="{slug}" style="background: linear-gradient(135deg, color-mix(in srgb, {p_color} 11%, rgba(4,17,14,0.88)), color-mix(in srgb, {p_highlight} 6%, rgba(4,17,14,0.88))); border-color: {p_color}48;">
          <div class="flex flex-wrap items-center justify-between gap-3">
            <div>
              <span class="text-[11px] font-semibold uppercase tracking-wider" style="color: {p_accent};">{p_icon} {p_label} &bull; {loc}</span>
              <h3 class="text-lg font-bold text-white">{title}</h3>
            </div>
            <div class="flex items-center gap-2">
              <span class="hidden sm:inline text-xs font-mono text-slate-400">Input: {html.escape(meta.get('input_folder', ''))}/</span>
              <a href="projects/{slug}.html" class="px-3 py-1.5 rounded-lg text-xs font-bold" style="background: {p_color}; color: #03110b;">
                Halaman Penuh &rarr;
              </a>
            </div>
          </div>
          <p class="text-xs text-slate-200/90 p-3 rounded-lg border" style="background: rgba(2,10,8,0.58); border-color: {p_color}38;">{html.escape(p.get('brief_report', ''))}</p>
          {gallery_content}
        </div>
        """)

    study_sites_json = json.dumps([
        {
            "slug": p["slug"],
            "title": p["title"],
            "location_name": p["location_name"],
            "category": p["category"],
            "sensors": p.get("sensors", []),
            "lat": p["lat"],
            "lon": p["lon"],
            "summary": p["summary"],
            "theme": {**_default_theme(), **(p.get("theme") or {})},
            "thumb": nb_map.get(p["slug"], {}).get("cover_image") or next((it["web_path"] for it in nb_map.get(p["slug"], {}).get("assets", []) if it["type"] == "image"), ""),
            "is_fallback": nb_map.get(p["slug"], {}).get("is_fallback", False),
            "colab_url": nb_map.get(p["slug"], {}).get("colab_url", "#"),
        }
        for p in projects
    ], ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(config['site_title'])}</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
  <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
  <link rel="stylesheet" href="assets/css/webgis.css">
</head>
<body class="theme-body min-h-screen flex flex-col">
  <header class="hero-cinematic">
    <img src="assets/images/hero_forestry.jpg" alt="Hutan Tropis Indonesia" class="hero-cinematic-bg">
    <div class="hero-cinematic-overlay">
      <div class="max-w-7xl mx-auto px-6 py-16 grid grid-cols-1 lg:grid-cols-3 gap-8 items-center">
        <div class="lg:col-span-2 space-y-4">
          <span class="inline-block px-3.5 py-1 rounded-full text-xs font-bold theme-pill">
            🌳 Indonesian Tropical Forest Remote Sensing &amp; WebGIS
          </span>
          <h1 class="text-3xl md:text-5xl font-extrabold text-white tracking-tight drop-shadow-lg">
            {html.escape(config['site_title'])}
          </h1>
          <p class="text-emerald-50/90 text-base md:text-lg max-w-2xl leading-relaxed">
            {html.escape(config['site_subtitle'])}
          </p>
          <div class="flex flex-wrap gap-3 pt-2">
            <a href="#webgis-section" class="px-5 py-2.5 rounded-xl theme-btn-primary text-sm">
              Buka Peta Satelit Esri
            </a>
            <a href="#catalog-section" class="px-5 py-2.5 rounded-xl bg-slate-900/80 hover:bg-slate-800 border border-cyan-400/40 text-cyan-200 font-semibold text-sm">
              Filter &amp; Cari Modul
            </a>
            <a href="https://github.com/{html.escape(config['repo_owner'])}/{html.escape(config['repo_name'])}" target="_blank" class="px-5 py-2.5 rounded-xl bg-amber-500/20 hover:bg-amber-500/30 border border-amber-400/45 text-amber-200 font-semibold text-sm">
              Repository GitHub
            </a>
          </div>
        </div>

        <div class="grid grid-cols-2 gap-4">
          <div class="webgis-card rounded-xl p-4" style="border-color: rgba(16,185,129,0.45);">
            <div class="text-xs text-emerald-200/80">Modul Riset (.ipynb)</div>
            <div class="text-3xl font-extrabold text-emerald-400 mt-1">{len(projects)}</div>
          </div>
          <div class="webgis-card rounded-xl p-4" style="border-color: rgba(20,184,166,0.45);">
            <div class="text-xs text-teal-200/80">Titik Kajian Hutan</div>
            <div class="text-3xl font-extrabold text-teal-300 mt-1">{len(projects)}</div>
          </div>
          <div class="webgis-card rounded-xl p-4" style="border-color: rgba(6,182,212,0.45);">
            <div class="text-xs text-cyan-200/80">Sensor &amp; Platform</div>
            <div class="text-3xl font-extrabold text-cyan-300 mt-1">{len(all_sensors)}</div>
          </div>
          <div class="webgis-card rounded-xl p-4" style="border-color: rgba(251,191,36,0.45);">
            <div class="text-xs text-amber-200/80">Peta &amp; Grafik Hasil</div>
            <div class="text-3xl font-extrabold text-amber-300 mt-1">{total_assets}</div>
          </div>
        </div>
      </div>
      {_wave_divider("var(--theme-bg)")}
    </div>
  </header>

  <main class="max-w-7xl mx-auto px-6 py-12 space-y-14 flex-1 w-full">
    <section id="webgis-section" class="space-y-4">
      <div>
        <h2 class="text-2xl font-bold text-white">Peta Satelit Interaktif Ekosistem Hutan Indonesia</h2>
        <p class="text-sm text-emerald-100/75">Marker berwarna sesuai tema masing-masing proyek. Gunakan panel layer untuk beralih antara Esri Satelit, Hybrid, Topografi, CartoDB Dark, atau OSM.</p>
      </div>
      <div id="webgis-map"></div>
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 pt-2">
        {"".join(site_buttons)}
      </div>
    </section>

    <section id="catalog-section" class="space-y-5">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h2 class="text-2xl font-bold text-white">Katalog Riset &amp; Laporan Singkat</h2>
          <p class="text-sm text-emerald-100/75">Menampilkan <strong id="visible-count" class="text-amber-300">{len(projects)}</strong> dari {len(projects)} modul (filter tersinkronisasi dengan peta).</p>
        </div>
        <div class="flex items-center gap-2">
          <input id="module-search" type="text" placeholder="Cari lokasi, sensor, metode..." class="px-4 py-2 rounded-xl bg-slate-950/90 border border-emerald-700/60 text-sm text-white focus:outline-none focus:border-emerald-400 w-full md:w-72">
          <button id="reset-filters-btn" type="button" class="px-3 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-slate-200 shrink-0">
            Reset
          </button>
        </div>
      </div>
      <div class="space-y-2.5">
        <div class="flex flex-wrap gap-2">{"".join(cat_buttons)}</div>
        <div class="flex flex-wrap gap-1.5">{"".join(sensor_buttons)}</div>
      </div>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        {"".join(project_cards)}
      </div>
    </section>

    <section id="gallery-section" class="space-y-6">
      <div>
        <h2 class="text-2xl font-bold text-white">Galeri Visualisasi per Proyek</h2>
        <p class="text-sm text-emerald-100/75">Pilih tab proyek di bawah ini untuk melihat output grafik/peta. Klik gambar untuk membuka mode zoom Lightbox.</p>
      </div>
      <div class="flex flex-wrap gap-2.5">
        {"".join(gallery_tabs)}
      </div>
      <div>
        {"".join(gallery_panels)}
      </div>
    </section>
  </main>

  <footer class="border-t py-8 text-center text-xs text-emerald-100/70" style="border-color: var(--theme-border); background: color-mix(in srgb, var(--theme-primary) 8%, rgba(2,8,7,0.88));">
    {html.escape(config['repo_name'])} &bull; WebGIS Kehutanan &amp; Otomasi AI oleh {html.escape(config['author'])} (@{html.escape(config['repo_owner'])})
  </footer>

  {_lightbox_html()}

  <script>
    window.MAP_CENTER = {json.dumps(config['default_map_center'])};
    window.MAP_ZOOM = {config['default_map_zoom']};
    window.STUDY_SITES = {study_sites_json};
  </script>
  <script src="assets/js/webgis.js"></script>
</body>
</html>
"""
