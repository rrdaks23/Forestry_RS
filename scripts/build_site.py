from pathlib import Path
import base64, html, json, re, sys, shutil
from datetime import datetime, timezone
import nbformat, yaml, markdown, bleach

ROOT=Path(__file__).resolve().parents[1]
CFG=yaml.safe_load((ROOT/"config/site.yml").read_text())
SITE=ROOT/CFG["build"].get("output_dir","site")
ASSET=SITE/"assets"/"notebooks"
SAFE_TAGS=set(bleach.sanitizer.ALLOWED_TAGS)|{"p","pre","code","h1","h2","h3","h4","table","thead","tbody","tr","th","td","img","hr","blockquote"}
SAFE_ATTRS={**bleach.sanitizer.ALLOWED_ATTRIBUTES,"img":["src","alt","title"],"a":["href","title","rel"],"code":["class"]}
MIMES={"image/png":".png","image/jpeg":".jpg","image/gif":".gif","image/webp":".webp"}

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
    if not any(x.startswith(".") or x in {"site",".venv"} for x in rel.parts): found[str(rel)]=f
 return [(k,found[k]) for k in sorted(found)]

def title_of(nb,path):
 for c in nb.cells:
  if c.cell_type=="markdown":
   m=re.search(r"^#\s+(.+)$",src(c),re.M)
   if m:return re.sub(r"[*_`]","",m.group(1)).strip()
 return Path(path).stem.replace("_"," ").replace("-"," ").title()

def main():
 for p in [SITE/"projects",ASSET,SITE/"assets"/"css",SITE/"assets"/"js",ROOT/"reports"]:p.mkdir(parents=True,exist_ok=True)\n for folder in ["css","js"]:\n  source=ROOT/"assets"/folder\n  if source.exists():shutil.copytree(source,SITE/"assets"/folder,dirs_exist_ok=True)
 projects=[];errors=[]
 from ai_generator import summarize
 for rel,path in discover():
  try:
   nb=nbformat.read(path,as_version=4); title=title_of(nb,rel); slugid=slug(Path(rel).stem)
   sections=[]; evidence=[]; images=[]; nimg=0
   for i,c in enumerate(nb.cells):
    if c.cell_type=="markdown":
     raw=src(c); evidence.append(raw)
     rendered=markdown.markdown(raw,extensions=["tables","fenced_code"])
     sections.append(bleach.clean(rendered,tags=SAFE_TAGS,attributes=SAFE_ATTRS,protocols=["http","https","mailto"],strip=True))
    elif c.cell_type=="code":
     for o in c.get("outputs",[]):
      data=o.get("data",{})
      txt=o.get("text","")
      if isinstance(txt,list):txt="".join(txt)
      if txt: sections.append("<details class='output'><summary>Notebook output</summary><pre>"+html.escape(txt[:4500])+"</pre></details>");evidence.append(txt[:2500])
      for mime,ext in MIMES.items():
       if mime not in data or nimg>=int(CFG["build"].get("max_images_per_notebook",24)):continue
       raw=data[mime];raw="".join(raw) if isinstance(raw,list) else raw
       try:blob=base64.b64decode(raw)
       except Exception:continue
       if not blob or len(blob)>8_000_000:continue
       nimg+=1;name=f"{slugid}-{i}-{nimg}{ext}";(ASSET/name).write_bytes(blob)
       relimg=f"../assets/notebooks/{name}";images.append("assets/notebooks/"+name)
       sections.append(f'<figure><img loading="lazy" src="{relimg}" alt="Saved notebook output"><figcaption>Saved notebook visual output</figcaption></figure>')
   summary=summarize(title,"\\n\\n".join(evidence),len(nb.cells)) or ("Research workflow generated from "+rel+". The page presents saved notebook documentation and visual outputs; open the source notebook for the complete reproducible workflow.")
   page=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)} · Forestry_RS</title><link rel="stylesheet" href="../assets/css/style.css"><script defer src="../assets/js/main.js"></script></head><body><header><a class="brand" href="../index.html">🌿 Forestry_RS</a><nav><a href="../index.html">Home</a><button data-lang-toggle>EN / ID</button></nav></header><main class="container project"><a href="../index.html">← Home</a><p class="eyebrow">NOTEBOOK PROJECT</p><h1>{html.escape(title)}</h1><p>{html.escape(summary)}</p><p><a class="button" href="https://github.com/rrdaks23/Forestry_RS/blob/main/{rel}">Source notebook ↗</a> <a class="button secondary" href="https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/{rel}">Open in Colab ↗</a></p><article>{''.join(sections)}</article></main><footer>Forestry_RS · Research and reproducible geospatial workflows</footer></body></html>"""
   (SITE/"projects"/(slugid+".html")).write_text(page,encoding="utf8")
   projects.append({"title":title,"slug":slugid,"source":rel,"page":"projects/"+slugid+".html","images":images,"cells":len(nb.cells)})
   print("Built",rel)
  except Exception as e:
   errors.append({"path":rel,"error":str(e)});print("Skipped invalid notebook",rel,e)
 manifest={"generated_at":datetime.now(timezone.utc).isoformat(),"projects":projects,"errors":errors}
 (SITE/"projects.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
 (ROOT/"reports/notebook_errors.json").write_text(json.dumps(errors,indent=2))
 if not projects:print("No valid notebooks discovered");return 1
 return 0
if __name__=="__main__":sys.exit(main())
