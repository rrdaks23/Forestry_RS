import json
import html
from pathlib import Path


def render_project_detail_page(config: dict, project: dict, nb_meta: dict) -> str:
    slug = project["slug"]
    title = html.escape(project["title"])
    loc = html.escape(project["location_name"])
    sensors_html = "".join(
        f'<span class="px-2.5 py-1 text-xs rounded-full bg-emerald-950 text-emerald-300 border border-emerald-700/50">{html.escape(s)}</span>'
        for s in project.get("sensors", [])
    )

    assets_cards = []
    for item in nb_meta.get("assets", []):
        web_rel = f"../{item['web_path']}"
        cap = html.escape(item["caption"])
        if item["type"] == "image":
            assets_cards.append(f"""
            <div class="webgis-card rounded-xl p-4">
              <img src="{web_rel}" alt="{cap}" class="asset-thumb mb-3">
              <p class="text-xs text-emerald-400 font-mono">{html.escape(item['filename'])}</p>
              <p class="text-sm text-slate-200 mt-1">{cap}</p>
            </div>
            """)
        elif item["type"] == "map":
            assets_cards.append(f"""
            <div class="webgis-card rounded-xl p-4 col-span-full">
              <p class="text-sm font-semibold text-emerald-300 mb-2">{cap}</p>
              <iframe src="{web_rel}" class="w-full h-96 rounded-lg border border-emerald-800/50"></iframe>
            </div>
            """)

    gallery_html = (
        f'<div class="grid grid-cols-1 md:grid-cols-2 gap-6">{"".join(assets_cards)}</div>'
        if assets_cards
        else '<p class="text-sm text-slate-400 italic">Belum ada output visual tersimpan untuk modul ini.</p>'
    )

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — {html.escape(config['repo_name'])}</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="stylesheet" href="../assets/css/webgis.css">
</head>
<body class="canopy-grid-bg min-h-screen flex flex-col">
  <nav class="border-b border-emerald-900/60 bg-slate-950/80 backdrop-blur sticky top-0 z-30">
    <div class="max-w-6xl mx-auto px-6 py-4 flex items-center justify-between">
      <a href="../index.html" class="text-emerald-400 hover:text-emerald-300 font-semibold text-sm flex items-center gap-2">
        &larr; Kembali ke WebGIS Utama
      </a>
      <span class="text-xs font-mono text-slate-400">{html.escape(nb_meta['filename'])}</span>
    </div>
  </nav>

  <main class="max-w-6xl mx-auto px-6 py-10 flex-1 space-y-8">
    <header class="webgis-card rounded-2xl p-8">
      <div class="flex flex-wrap items-center gap-3 text-xs text-emerald-400 font-semibold uppercase tracking-wider mb-2">
        <span>{html.escape(project['category'])}</span>
        <span>&bull;</span>
        <span>{loc} ({project['lat']:.4f}, {project['lon']:.4f})</span>
      </div>
      <h1 class="text-2xl md:text-4xl font-bold text-white">{title}</h1>
      <p class="text-slate-300 mt-3 leading-relaxed">{html.escape(project['summary'])}</p>
      <div class="flex flex-wrap gap-2 mt-5">{sensors_html}</div>
      <div class="flex flex-wrap gap-3 mt-6 pt-6 border-t border-emerald-900/50">
        <a href="{nb_meta['github_url']}" target="_blank" class="px-4 py-2 rounded-lg bg-slate-800 hover:bg-slate-700 text-white text-sm font-medium">
          Lihat Kode di GitHub
        </a>
        <a href="{nb_meta['colab_url']}" target="_blank" class="px-4 py-2 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white text-sm font-medium">
          Buka di Google Colab
        </a>
      </div>
    </header>

    <section class="webgis-card rounded-2xl p-8">
      <h2 class="text-xl font-bold text-emerald-400 mb-4">Metodologi &amp; Analisis Spasial</h2>
      <div class="prose prose-invert max-w-none text-slate-300 space-y-3 leading-relaxed">
        {project['methodology_html']}
      </div>
    </section>

    <section class="space-y-4">
      <h2 class="text-xl font-bold text-white">Output Peta &amp; Visualisasi ({len(assets_cards)})</h2>
      {gallery_html}
    </section>
  </main>

  <footer class="border-t border-emerald-900/50 py-6 text-center text-xs text-slate-400">
    {html.escape(config['repo_name'])} &mdash; Dikembangkan oleh {html.escape(config['author'])} (@{html.escape(config['repo_owner'])})
  </footer>
</body>
</html>
"""


def render_home_page(config: dict, projects: list, nb_map: dict) -> str:
    total_assets = sum(len(nb_map[p["slug"]].get("assets", [])) for p in projects if p["slug"] in nb_map)

    site_buttons = []
    project_cards = []
    gallery_sections = []

    for p in projects:
        slug = p["slug"]
        meta = nb_map.get(slug, {})
        title = html.escape(p["title"])
        loc = html.escape(p["location_name"])
        cat = html.escape(p["category"])

        site_buttons.append(f"""
        <button onclick="flyToSite('{slug}')" class="text-left p-3 rounded-lg bg-emerald-950/60 hover:bg-emerald-900/70 border border-emerald-800/60 transition">
          <div class="text-xs text-emerald-400 font-semibold">{loc}</div>
          <div class="text-sm font-bold text-white truncate">{title}</div>
          <div class="text-[11px] font-mono text-slate-400 mt-0.5">Lat: {p['lat']:.3f}, Lon: {p['lon']:.3f}</div>
        </button>
        """)

        sensors_badges = "".join(
            f'<span class="px-2 py-0.5 text-[11px] rounded bg-emerald-950 text-emerald-300 border border-emerald-800/60">{html.escape(s)}</span>'
            for s in p.get("sensors", [])[:4]
        )

        project_cards.append(f"""
        <article class="webgis-card rounded-2xl p-6 flex flex-col justify-between" data-category="{cat}">
          <div>
            <div class="flex items-center justify-between text-xs text-emerald-400 font-semibold mb-2">
              <span>{cat}</span>
              <span class="font-mono text-slate-400">{html.escape(meta.get('filename', ''))}</span>
            </div>
            <h3 class="text-lg font-bold text-white">{title}</h3>
            <p class="text-xs text-cyan-300 mt-1">{loc}</p>
            <p class="text-sm text-slate-300 mt-3 line-clamp-3">{html.escape(p['summary'])}</p>
            <div class="flex flex-wrap gap-1.5 mt-4">{sensors_badges}</div>
          </div>
          <div class="mt-6 pt-4 border-t border-emerald-900/50 flex flex-wrap gap-2">
            <a href="projects/{slug}.html" class="px-3 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-semibold">
              Buka Analisis
            </a>
            <button onclick="flyToSite('{slug}')" class="px-3 py-1.5 rounded-lg bg-cyan-900/60 hover:bg-cyan-800 text-cyan-200 text-xs font-medium">
              Lokasi Peta
            </button>
            <a href="{meta.get('colab_url', '#')}" target="_blank" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-200 text-xs font-medium">
              Colab
            </a>
          </div>
        </article>
        """)

        items = meta.get("assets", [])
        if items:
            item_cards = []
            for it in items:
                if it["type"] == "image":
                    item_cards.append(f"""
                    <div class="webgis-card rounded-xl p-3">
                      <img src="{it['web_path']}" alt="{html.escape(it['caption'])}" class="asset-thumb mb-2">
                      <div class="text-xs font-mono text-emerald-400">{html.escape(it['filename'])}</div>
                      <div class="text-xs text-slate-300">{html.escape(it['caption'])}</div>
                    </div>
                    """)
            if item_cards:
                gallery_sections.append(f"""
                <div class="border-l-4 border-emerald-500 pl-4 space-y-3">
                  <div class="flex items-center justify-between">
                    <h3 class="text-lg font-bold text-white">{title}</h3>
                    <span class="text-xs font-mono text-slate-400">docs/assets/{slug}/</span>
                  </div>
                  <div class="grid grid-cols-1 md:grid-cols-3 gap-4">{"".join(item_cards)}</div>
                </div>
                """)

    study_sites_json = json.dumps([
        {
            "slug": p["slug"],
            "title": p["title"],
            "location_name": p["location_name"],
            "lat": p["lat"],
            "lon": p["lon"],
            "summary": p["summary"],
            "colab_url": nb_map.get(p["slug"], {}).get("colab_url", "#"),
        }
        for p in projects
    ], ensure_ascii=False)

    gallery_block = (
        "".join(gallery_sections)
        if gallery_sections
        else '<div class="webgis-card rounded-xl p-6 text-sm text-slate-400">Folder aset per skrip sudah siap di <code>docs/assets/&lt;nama_skrip&gt;/</code>. Jalankan ulang notebook dengan output tersimpan atau unggah gambar hasil ke folder tersebut.</div>'
    )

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
<body class="canopy-grid-bg min-h-screen flex flex-col">
  <header class="hero-canopy">
    <div class="max-w-7xl mx-auto px-6 py-14 grid grid-cols-1 lg:grid-cols-3 gap-8 items-center">
      <div class="lg:col-span-2 space-y-4">
        <span class="inline-block px-3 py-1 rounded-full text-xs font-semibold bg-emerald-950 text-emerald-300 border border-emerald-700/60">
          Forest Remote Sensing &amp; Spatial Modelling
        </span>
        <h1 class="text-3xl md:text-5xl font-extrabold text-white tracking-tight">
          {html.escape(config['site_title'])}
        </h1>
        <p class="text-slate-300 text-base md:text-lg max-w-2xl leading-relaxed">
          {html.escape(config['site_subtitle'])}
        </p>
        <div class="flex flex-wrap gap-3 pt-2">
          <a href="#webgis-section" class="px-5 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white font-semibold text-sm">
            Jelajahi Peta WebGIS
          </a>
          <a href="https://github.com/{html.escape(config['repo_owner'])}/{html.escape(config['repo_name'])}" target="_blank" class="px-5 py-2.5 rounded-xl bg-slate-900 hover:bg-slate-800 border border-emerald-800/60 text-slate-200 font-semibold text-sm">
            Repository GitHub
          </a>
        </div>
      </div>

      <div class="grid grid-cols-3 lg:grid-cols-1 gap-4">
        <div class="webgis-card rounded-xl p-4">
          <div class="text-xs text-slate-400">Modul Riset (.ipynb)</div>
          <div class="text-3xl font-extrabold text-emerald-400 mt-1">{len(projects)}</div>
        </div>
        <div class="webgis-card rounded-xl p-4">
          <div class="text-xs text-slate-400">Lokasi Kajian Spasial</div>
          <div class="text-3xl font-extrabold text-cyan-400 mt-1">{len(projects)}</div>
        </div>
        <div class="webgis-card rounded-xl p-4">
          <div class="text-xs text-slate-400">Visualisasi &amp; Peta</div>
          <div class="text-3xl font-extrabold text-amber-400 mt-1">{total_assets}</div>
        </div>
      </div>
    </div>
  </header>

  <main class="max-w-7xl mx-auto px-6 py-12 space-y-14 flex-1 w-full">
    <!-- WebGIS Map Section -->
    <section id="webgis-section" class="space-y-4">
      <div class="flex flex-col md:flex-row md:items-end justify-between gap-2">
        <div>
          <h2 class="text-2xl font-bold text-white">Peta Interaktif Wilayah Kajian Kehutanan</h2>
          <p class="text-sm text-slate-400">Klik penanda lokasi atau kartu stasiun untuk memusatkan citra satelit Esri World Imagery / OpenStreetMap.</p>
        </div>
      </div>
      <div id="webgis-map"></div>
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3 pt-2">
        {"".join(site_buttons)}
      </div>
    </section>

    <!-- Research Notebooks Explorer -->
    <section class="space-y-6">
      <div>
        <h2 class="text-2xl font-bold text-white">Katalog Modul &amp; Skrip Analisis</h2>
        <p class="text-sm text-slate-400">Seluruh file Jupyter Notebook berada langsung di direktori utama repository untuk akses cepat.</p>
      </div>
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {"".join(project_cards)}
      </div>
    </section>

    <!-- Grouped Output Gallery -->
    <section class="space-y-6">
      <div>
        <h2 class="text-2xl font-bold text-white">Galeri Output Eksekusi per Skrip</h2>
        <p class="text-sm text-slate-400">Dikelompokkan otomatis ke dalam subfolder <code>docs/assets/&lt;nama_skrip&gt;/</code>.</p>
      </div>
      <div class="space-y-8">
        {gallery_block}
      </div>
    </section>
  </main>

  <footer class="border-t border-emerald-900/50 py-8 text-center text-xs text-slate-400">
    {html.escape(config['repo_name'])} &bull; Otomasi WebGIS &amp; Dokumentasi oleh {html.escape(config['author'])} (@{html.escape(config['repo_owner'])})
  </footer>

  <script>
    window.MAP_CENTER = {json.dumps(config['default_map_center'])};
    window.MAP_ZOOM = {config['default_map_zoom']};
    window.STUDY_SITES = {study_sites_json};
  </script>
  <script src="assets/js/webgis.js"></script>
</body>
</html>
"""
