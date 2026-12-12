import sys
from pathlib import Path


def validate_generated_site():
    required_files = [
        Path("README.md"),
        Path("docs/.nojekyll"),
        Path("docs/index.html"),
        Path("docs/assets/css/webgis.css"),
        Path("docs/assets/js/webgis.js"),
    ]

    for f in required_files:
        if not f.exists():
            print(f"ERROR VALIDASI: File wajib tidak ditemukan -> {f}")
            sys.exit(1)
        if f.name != ".nojekyll" and f.stat().st_size == 0:
            print(f"ERROR VALIDASI: File kosong -> {f}")
            sys.exit(1)

    project_pages = list(Path("docs/projects").glob("*.html"))
    if not project_pages:
        print("PERINGATAN: Tidak ada file .ipynb yang ditemukan untuk dibuat halaman proyeknya.")

    print(f"Validasi sukses! Terverifikasi {len(required_files)} file inti dan {len(project_pages)} halaman detail proyek.")


if __name__ == "__main__":
    validate_generated_site()
