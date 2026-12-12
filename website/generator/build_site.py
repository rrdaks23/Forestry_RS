import base64
import json
import re
import shutil
import nbformat
from pathlib import Path
from urllib.parse import quote

from ai_generator import generate_ai_content
from render_home import render_home_page, render_project_detail_page
from validate_site import validate_generated_site

ROOT_DIR = Path(".")
DOCS_DIR = Path("docs")
CONFIG_PATH = Path("website/config/site_config.json")


def sanitize_slug(stem: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "_", stem).strip("_").lower()
    return slug or "notebook"


def collect_notebooks_and_assets(config: dict):
    docs_assets = DOCS_DIR / "assets"
    docs_assets.mkdir(parents=True, exist_ok=True)

    # Salin aset CSS & JS dari website/assets/ ke docs/assets/
    shutil.copytree("website/assets/css", docs_assets / "css", dirs_exist_ok=True)
    shutil.copytree("website/assets/js", docs_assets / "js", dirs_exist_ok=True)

    # Cari .ipynb di root repository terlebih dahulu (fallback ke research/notebooks jika belum dipindah)
    nb_files = sorted(ROOT_DIR.glob("*.ipynb"))
    if not nb_files and Path("research/notebooks").exists():
        nb_files = sorted(Path("research/notebooks").glob("*.ipynb"))

    valid_img_exts = {".png", ".jpg", ".jpeg", ".webp", ".gif"}
    ai_payload = []
    nb_map = {}

    for nb_path in nb_files:
        slug = sanitize_slug(nb_path.stem)
        rel_nb_path = nb_path.as_posix()
        encoded_path = quote(rel_nb_path)

        github_url = f"https://github.com/{config['repo_owner']}/{config['repo_name']}/blob/{config['branch']}/{encoded_path}"
        colab_url = f"https://colab.research.google.com/github/{config['repo_owner']}/{config['repo_name']}/blob/{config['branch']}/{encoded_path}"

        script_asset_dir = docs_assets / slug
        script_asset_dir.mkdir(parents=True, exist_ok=True)

        # Hapus hanya file auto-extracted lama agar file manual di docs/assets/<slug>/ aman
        for old_auto in script_asset_dir.glob(f"{slug}_auto_*"):
            old_auto.unlink()

        # Kumpulkan gambar manual dari docs/assets/<slug>/ maupun research/outputs/<slug>/
        manual_sources = [
            f for f in sorted(script_asset_dir.iterdir())
            if f.is_file() and f.suffix.lower() in valid_img_exts and not f.name.startswith(f"{slug}_auto_")
        ]
        research_out_dir = Path("research/outputs") / slug
        if research_out_dir.exists():
            for f in sorted(research_out_dir.iterdir()):
                if f.is_file() and f.suffix.lower() in valid_img_exts:
                    dest = script_asset_dir / f.name
                    shutil.copy2(f, dest)
                    if dest not in manual_sources:
                        manual_sources.append(dest)

        assets_list = []
        counter = 1

        for m_file in manual_sources:
            target_name = f"{slug}_{counter:02d}{m_file.suffix.lower()}"
            target_path = script_asset_dir / target_name
            if m_file.name != target_name:
                m_file.rename(target_path)
            assets_list.append({
                "type": "image",
                "filename": target_name,
                "web_path": f"assets/{slug}/{target_name}",
                "readme_path": f"docs/assets/{slug}/{target_name}",
                "caption": f"{nb_path.stem} — Visualisasi #{counter:02d}",
            })
            counter += 1

        # Ekstrak output gambar & peta dari sel notebook
        nb = nbformat.read(nb_path, as_version=4)
        clean_cells = []
        for cell in nb.cells:
            src = "".join(cell.get("source", [])).strip()
            if src and cell.cell_type in {"markdown", "code"}:
                clean_cells.append(f"[{cell.cell_type.upper()}]\n{src}")

            if cell.cell_type != "code":
                continue
            for output in cell.get("outputs", []):
                data = output.get("data", {})
                if "image/png" in data:
                    out_name = f"{slug}_auto_{counter:02d}.png"
                    (script_asset_dir / out_name).write_bytes(base64.b64decode(data["image/png"]))
                    assets_list.append({
                        "type": "image",
                        "filename": out_name,
                        "web_path": f"assets/{slug}/{out_name}",
                        "readme_path": f"docs/assets/{slug}/{out_name}",
                        "caption": f"{nb_path.stem} — Output Grafik #{counter:02d}",
                    })
                    counter += 1
                elif "image/jpeg" in data:
                    out_name = f"{slug}_auto_{counter:02d}.jpg"
                    (script_asset_dir / out_name).write_bytes(base64.b64decode(data["image/jpeg"]))
                    assets_list.append({
                        "type": "image",
                        "filename": out_name,
                        "web_path": f"assets/{slug}/{out_name}",
                        "readme_path": f"docs/assets/{slug}/{out_name}",
                        "caption": f"{nb_path.stem} — Output Citra #{counter:02d}",
                    })
                    counter += 1
                elif "text/html" in data:
                    html_str = "".join(data["text/html"])
                    if any(k in html_str.lower() for k in ["folium", "leaflet", "ipyleaflet"]):
                        out_name = f"{slug}_auto_{counter:02d}.html"
                        (script_asset_dir / out_name).write_text(html_str, encoding="utf-8")
                        assets_list.append({
                            "type": "map",
                            "filename": out_name,
                            "web_path": f"assets/{slug}/{out_name}",
                            "readme_path": f"docs/assets/{slug}/{out_name}",
                            "caption": f"{nb_path.stem} — Peta Interaktif #{counter:02d}",
                        })
                        counter += 1

        gitkeep = script_asset_dir / ".gitkeep"
        if not assets_list:
            gitkeep.write_text("", encoding="utf-8")
        elif gitkeep.exists():
            gitkeep.unlink()

        full_text = "\n\n".join(clean_cells)[:10000]
        meta = {
            "slug": slug,
            "filename": nb_path.name,
            "github_url": github_url,
            "colab_url": colab_url,
            "assets": assets_list,
        }
        nb_map[slug] = meta
        ai_payload.append({**meta, "content": full_text})

    return ai_payload, nb_map


def main():
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / "projects").mkdir(parents=True, exist_ok=True)

    # Buat .nojekyll agar GitHub Pages bebas dari error Jekyll SCSS
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")

    ai_payload, nb_map = collect_notebooks_and_assets(config)
    ai_result = generate_ai_content(config, ai_payload)

    # Tulis README.md
    Path("README.md").write_text(ai_result["readme_md"].strip() + "\n", encoding="utf-8")

    # Tulis halaman detail per proyek di docs/projects/<slug>.html
    projects = ai_result["projects"]
    for proj in projects:
        slug = proj["slug"]
        if slug in nb_map:
            detail_html = render_project_detail_page(config, proj, nb_map[slug])
            (DOCS_DIR / "projects" / f"{slug}.html").write_text(detail_html, encoding="utf-8")

    # Tulis halaman utama WebGIS di docs/index.html
    home_html = render_home_page(config, projects, nb_map)
    (DOCS_DIR / "index.html").write_text(home_html, encoding="utf-8")

    validate_generated_site()


if __name__ == "__main__":
    main()
