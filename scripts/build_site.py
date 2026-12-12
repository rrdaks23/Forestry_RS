from pathlib import Path
import base64, html, json, re, sys, shutil
from datetime import datetime, timezone
import nbformat, yaml, markdown, bleach
ROOT=Path(__file__).resolve().parents[1]
CFG=yaml.safe_load((ROOT/"config/site.yml").read_text())
SITE=ROOT/CFG["build"].get("output_dir","site")
ASSET=SITE/"assets"/"notebooks"
PROJECT_ASSETS=ROOT/"assets"/"projects"
SAFE_TAGS=set(bleach.sanitizer.ALLOWED_TAGS)|{"p","pre","code","h1","h2","h3","h4","table","thead","tbody","tr","th","td","img","hr","blockquote"}
SAFE_ATTRS={**bleach.sanitizer.ALLOWED_ATTRIBUTES,"img":["src","alt","title"],"a":["href","title","rel"],"code":["class"]}
MIMES={"image/png":".png","image/jpeg":".jpg","image/gif":".gif","image/webp":".webp"}
IMAGE_EXTS={".png",".jpg",".jpeg",".gif",".webp"}
def src(cell):
 s=cell.get("source","")
 return "".join(s) if isinstance(s,list) else str(s)
def slug(s):
 return re.sub(r"[^a-z0-9]+","-",s.lower()).strip("-")[:70] or "project"
def discover():
 found={}
 for root in CFG["build"].get("notebook_roots",[".","notebooks"]):
  p=ROOT/root
  if p.exists():
   for f in p.rglob("*.ipynb"):
    rel=f.relative_to(ROOT)
    if not any(x.startswith(".") or x in {"site",".venv"} for x in rel.parts):found[str(rel)]=f
 return [(k,found[k]) for k in sorted(found)]
def title_of(nb,path):
 for c in nb.cells:
  if c.cell_type=="markdown":
   m=re.search(r"^#\\s+(.+)$",src(c),re.M)
   if m:return re.sub(r"[*_\\x60]","",m.group(1)).strip()
 return Path(path).stem.replace("_"," ").replace("-"," ").title()
def collect_project_assets(slugid):
 source=PROJECT_ASSETS/slugid;target=SITE/"assets"/"projects"/slugid
 gallery=[];geojson=[]
 if not source.exists():return gallery,geojson
 for category in ["images","maps","charts"]:
  folder=source/category
  if not folder.exists():continue
  dest=target/category;dest.mkdir(parents=True,exist_ok=True)
  for file in sorted(folder.iterdir()):
   if not file.is_file() or file.name.startswith("."):continue
   if file.suffix.lower()==".geojson" and category=="maps":
    shutil.copy2(file,dest/file.name);geojson.append(f"../assets/projects/{slugid}/maps/{file.name}")
   elif file.suffix.lower() in IMAGE_EXTS:
    shutil.copy2(file,dest/file.name)
    gallery.append({"category":category,"src":f"../assets/projects/{slugid}/{category}/{file.name}","alt":file.stem.replace("_"," ").replace("-"," ")})
 return gallery,geojson
def main():
 for p in [SITE/"projects",ASSET,SITE/"assets"/"css",SITE/"assets"/"js",ROOT/"reports"]:p.mkdir(parents=True,exist_ok=True)
 for folder in ["css","js"]:
  source=ROOT/"assets"/folder
  if source.exists():shutil.copytree(source,SITE/"assets"/folder,dirs_exist_ok=True)
 projects=[];errors=[]
 from ai_generator import summarize
 for rel,path in discover():
  try:
   nb=nbformat.read(path,as_version=4);title=title_of(nb,rel);slugid=slug(Path(rel).stem)
   sections=[];evidence=[];images=[];nimg=0
   for i,c in enumerate(nb.cells):
    if c.cell_type=="markdown":
     raw=src(c);evidence.append(raw)
     rendered=markdown.markdown(raw,extensions=["tables","fenced_code"])
     sections.append(bleach.clean(rendered,tags=SAFE_TAGS,attributes=SAFE_ATTRS,protocols=["http","https","mailto"],strip=True))
    elif c.cell_type=="code":
     for o in c.get("outputs",[]):
      data=o.get("data",{});txt=o.get("text","")
      if isinstance(txt,list):txt="".join(txt)
      if txt:
       sections.append("<details class='output'><summary>Notebook output</summary><pre>"+html.escape(txt[:4500])+"</pre></details>")
       evidence.append(txt[:2500])
      for mime,ext in MIMES.items():
       if mime not in data or nimg>=int(CFG["build"].get("max_images_per_notebook",24)):continue
       raw=data[mime];raw="".join(raw) if isinstance(raw,list) else raw
       try:blob=base64.b64decode(raw)
       except Exception:continue
       if not blob or len(blob)>8_000_000:continue
       nimg+=1;name=f"{slugid}-{i}-{nimg}{ext}";(ASSET/name).write_bytes(blob)
       relimg=f"../assets/notebooks/{name}";images.append("assets/notebooks/"+name)
       sections.append(f'<figure><img loading="lazy" src="{relimg}" alt="Saved notebook output"><figcaption>Saved notebook visual output</figcaption></figure>')
   manual_assets,geojson=collect_project_assets(slugid)
   groups=[]
   for category in ["images","maps","charts"]:
    items=[x for x in manual_assets if x["category"]==category]
    if items:
     heading={"images":"Images / Gambar","maps":"Maps / Peta","charts":"Charts / Grafik"}[category]
     imgs="".join(f'<figure class="asset-figure"><img loading="lazy" src="{html.escape(x["src"])}" alt="{html.escape(x["alt"])}"><figcaption>{html.escape(x["alt"])}</figcaption></figure>' for x in items)
     groups.append(f"<h3>{heading}</h3><div class='asset-gallery'>{imgs}</div>")
   gallery_html="<section class='manual-assets'><h2>Project assets / Aset proyek</h2>"+"".join(groups)+"</section>" if groups else ""
   geojson_json=html.escape(json.dumps(geojson))
   summary=summarize(title,"\\n\\n".join(evidence),len(nb.cells)) or ("Research workflow generated from "+rel+". This page presents saved notebook documentation and visual outputs; open the source notebook for the complete reproducible workflow.")
   page=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)} · Forestry_RS</title><link rel="stylesheet" href="../assets/css/style.css"><link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"><script defer src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script><script defer src="../assets/js/main.js"></script><script defer src="../assets/js/maps.js"></script></head><body><header><a class="brand" href="../index.html">🌿 Forestry_RS</a><nav><a href="../index.html">Home</a><button data-lang-toggle>EN / ID</button></nav></header><main class="container project"><a href="../index.html">← Home</a><p class="eyebrow">NOTEBOOK PROJECT</p><h1>{html.escape(title)}</h1><p>{html.escape(summary)}</p><p><a class="button" href="https://github.com/rrdaks23/Forestry_RS/blob/main/{rel}">Source notebook ↗</a> <a class="button secondary" href="https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/{rel}">Open in Colab ↗</a></p><section class="map-section"><p class="eyebrow">SATELLITE BASEMAP</p><h2>Explore the area / Jelajahi wilayah</h2><p class="map-note">Basemap imagery is a geographic reference, not an analysis result. Add a GeoJSON boundary to this project's maps folder to display it as an overlay.</p><div class="satellite-map" data-lat="-2.5" data-lon="118" data-zoom="4" data-geojson="{geojson_json}"></div><p class="map-attribution">Imagery: Esri World Imagery. Map data: OpenStreetMap contributors. Attribution is also available in the layer control.</p></section>{gallery_html}<article>{''.join(sections)}</article></main><footer>Forestry_RS · Research and reproducible geospatial workflows</footer></body></html>"""
   (SITE/"projects"/(slugid+".html")).write_text(page,encoding="utf8")
   projects.append({"title":title,"slug":slugid,"source":rel,"page":"projects/"+slugid+".html","images":images,"manual_assets":manual_assets,"geojson":geojson,"cells":len(nb.cells)})
   print("Built",rel)
  except Exception as e:
   errors.append({"path":rel,"error":f"{type(e).__name__}: {e}"});print("Skipped invalid notebook",rel,e)
 manifest={"generated_at":datetime.now(timezone.utc).isoformat(),"projects":projects,"errors":errors}
 (SITE/"projects.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
 (ROOT/"reports/notebook_errors.json").write_text(json.dumps(errors,indent=2))
 if not projects:
  print("No valid notebooks discovered; preserving the static site and publishing an empty project manifest.")
 return 0
if __name__=="__main__":sys.exit(main())
