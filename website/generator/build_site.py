import base64
import json
import re
import shutil
import nbformat
from pathlib import Path
from urllib.parse import quote

from ai_generator import generate_ai_content, generate_cover_image_if_missing
from render_home import render_home_page, render_project_detail_page
from validate_site import validate_generated_site

ROOT_DIR = Path(".")
DOCS_DIR = Path("docs")
RESEARCH_OUT_DIR = Path("research/outputs")
CONFIG_PATH = Path("website/config/site_config.json")
IMAGES_SRC_DIR = Path("website/assets/images")


def sanitize_slug(stem: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "_", stem).strip("_").lower()
    return slug or "notebook"


def collect_notebooks_and_assets(config: dict):
    docs_assets = DOCS_DIR / "assets"
    docs_assets.mkdir(parents=True, exist_ok=True)
    RESEARCH_OUT_DIR.mkdir(parents=True, exist_ok=True)

    # Salin aset CSS, JS & gambar cover kustom dari website/assets/ ke docs/assets/
    shutil.copytree("website/assets/css", docs_assets / "css", dirs_exist_ok=True)
    shutil.copytree("website/assets/js", docs_assets / "js", dirs_exist_ok=True)
    if IMAGES_SRC_DIR.exists():
        shutil.copytree(IMAGES_SRC_DIR, docs_assets / "images", dirs_exist_ok=True)

    # Cari seluruh .ipynb di root repository (atau fallback ke research/notebooks)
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

        # Siapkan dua folder terstruktur sesuai nama skrip:
        # 1) research/outputs/<slug>/ -> tempat user menaruh gambar & laporan.md jika skrip bermasalah
        # 2) docs/assets/<slug>/      -> folder publik untuk WebGIS GitHub Pages
        user_input_dir = RESEARCH_OUT_DIR / slug
        user_input_dir.mkdir(parents=True, exist_ok=True)

        script_asset_dir = docs_assets / slug
        script_asset_dir.mkdir(parents=True, exist_ok=True)

        # Buat file panduan/template laporan.md otomatis jika belum ada di research/outputs/<slug>/
        report_md_path = user_input_dir / "laporan.md"
        report_txt_path = user_input_dir / "laporan.txt"
        if not report_md_path.exists() and not report_txt_path.exists():
            report_md_path.write_text(
                f"# Laporan Singkat — {nb_path.stem}\n"
                f"<!-- Jika notebook .ipynb bermasalah atau belum memiliki output, tulis catatan hasil analisis di bawah ini dan unggah gambar peta/grafik ke folder ini ({user_input_dir.as_posix()}/) -->\n\n"
                f"- **Lokasi Kajian:** (Opsional: isi jika ingin memperjelas koordinat/wilayah)\n"
                f"- **Catatan Hasil:** \n",
                encoding="utf-8"
            )

        # Baca isi laporan manual user jika sudah diisi
        manual_report_text = ""
        for r_path in [report_md_path, report_txt_path]:
            if r_path.exists():
                raw_rep = r_path.read_text(encoding="utf-8").strip()
                # Abaikan jika masih berupa template kosong bawaan
                if "- **Catatan Hasil:**" in raw_rep and raw_rep.endswith("- **Catatan Hasil:**"):
                    continue
                manual_report_text = raw_rep
                break

        # Hapus hanya file auto-extracted lama agar file manual user aman
        for old_auto in script_asset_dir.glob(f"{slug}_auto_*"):
            old_auto.unlink()

        # Salin gambar & peta interaktif (.html) yang di-upload user di research/outputs/<slug>/ ke docs/assets/<slug>/
        valid_map_exts = {".html", ".htm"}
        for f in sorted(user_input_dir.iterdir()):
            if f.is_file() and f.suffix.lower() in (valid_img_exts | valid_map_exts):
                shutil.copy2(f, script_asset_dir / f.name)

        manual_files = sorted(
            f for f in script_asset_dir.iterdir()
            if f.is_file() and f.suffix.lower() in valid_img_exts and not f.name.startswith(f"{slug}_auto_")
        )
        manual_map_files = sorted(
            f for f in script_asset_dir.iterdir()
            if f.is_file() and f.suffix.lower() in valid_map_exts and not f.name.startswith(f"{slug}_auto_")
        )

        assets_list = []
        counter = 1

        for m_file in manual_files:
            target_name = f"{slug}_{counter:02d}{m_file.suffix.lower()}"
            target_path = script_asset_dir / target_name
            if m_file.name != target_name:
                m_file.rename(target_path)
            assets_list.append({
                "source": "manual_input",
                "type": "image",
                "filename": target_name,
                "web_path": f"assets/{slug}/{target_name}",
                "readme_path": f"docs/assets/{slug}/{target_name}",
                "caption": f"{nb_path.stem} — Visualisasi #{counter:02d}",
            })
            counter += 1

        for map_file in manual_map_files:
            clean_caption = re.sub(r"^\d+_", "", map_file.stem).replace("_", " ").strip()
            assets_list.append({
                "source": "manual_input",
                "type": "map",
                "filename": map_file.name,
                "web_path": f"assets/{slug}/{map_file.name}",
                "readme_path": f"docs/assets/{slug}/{map_file.name}",
                "caption": clean_caption or f"{nb_path.stem} — Peta Interaktif #{counter:02d}",
            })
            counter += 1

        # Coba baca & ekstrak isi serta output dari .ipynb (dengan perlindungan anti-crash)
        clean_cells = []
        nb_read_error = None
        try:
            nb = nbformat.read(nb_path, as_version=4)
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
                            "source": "notebook_output",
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
                            "source": "notebook_output",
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
                                "source": "notebook_output",
                                "type": "map",
                                "filename": out_name,
                                "web_path": f"assets/{slug}/{out_name}",
                                "readme_path": f"docs/assets/{slug}/{out_name}",
                                "caption": f"{nb_path.stem} — Peta Interaktif #{counter:02d}",
                            })
                            counter += 1
        except Exception as e:
            nb_read_error = str(e)
            print(f"PERINGATAN: Notebook {nb_path.name} bermasalah/tidak terbaca ({e}). Beralih ke input manual di {user_input_dir}/.")

        gitkeep = script_asset_dir / ".gitkeep"
        if not assets_list:
            gitkeep.write_text("", encoding="utf-8")
        elif gitkeep.exists():
            gitkeep.unlink()

        full_text = "\n\n".join(clean_cells)[:9000]
        is_fallback = bool(nb_read_error or (not full_text and manual_report_text))

        meta = {
            "slug": slug,
            "filename": nb_path.name,
            "github_url": github_url,
            "colab_url": colab_url,
            "input_folder": user_input_dir.as_posix(),
            "is_fallback": is_fallback,
            "nb_read_error": nb_read_error,
            "manual_report": manual_report_text,
            "assets": assets_list,
        }
        nb_map[slug] = meta
        ai_payload.append({**meta, "content": full_text})

    return ai_payload, nb_map


def main():
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / "projects").mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")

    ai_payload, nb_map = collect_notebooks_and_assets(config)
    ai_result = generate_ai_content(config, ai_payload)

    Path("README.md").write_text(ai_result["readme_md"].strip() + "\n", encoding="utf-8")

    projects = ai_result["projects"]
    active_slugs = set()
    docs_images = DOCS_DIR / "assets" / "images"
    for proj in projects:
        slug = proj["slug"]
        if slug in nb_map:
            active_slugs.add(slug)
            cover = generate_cover_image_if_missing(
                slug=slug,
                title=proj.get("title", slug),
                theme=proj.get("theme") or {},
                summary=proj.get("summary", ""),
                images_dir=IMAGES_SRC_DIR,
            )
            if cover:
                src_file = IMAGES_SRC_DIR / Path(cover).name
                if src_file.exists():
                    docs_images.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src_file, docs_images / src_file.name)
                nb_map[slug]["cover_image"] = cover
            else:
                nb_map[slug]["cover_image"] = "assets/images/hero_forestry.jpg"

            detail_html = render_project_detail_page(config, proj, nb_map[slug])
            (DOCS_DIR / "projects" / f"{slug}.html").write_text(detail_html, encoding="utf-8")

    # Bersihkan halaman detail proyek lama yang notebook-nya sudah dihapus
    for old_html in (DOCS_DIR / "projects").glob("*.html"):
        if old_html.stem not in active_slugs:
            old_html.unlink()

    home_html = render_home_page(config, projects, nb_map)
    (DOCS_DIR / "index.html").write_text(home_html, encoding="utf-8")

    validate_generated_site()


if __name__ == "__main__":
    main()
