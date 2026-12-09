from pathlib import Path
from html.parser import HTMLParser
import re,sys
ROOT=Path(__file__).resolve().parents[1];SITE=ROOT/"docs";errors=[]
class Check(HTMLParser):
 def __init__(self):super().__init__();self.stack=[]
 def handle_starttag(self,t,a):
  if t not in {"area","base","br","col","embed","hr","img","input","link","meta","param","source","track","wbr"}:self.stack.append(t)
 def handle_endtag(self,t):
  if t in self.stack:self.stack=self.stack[:len(self.stack)-1-self.stack[::-1].index(t)]
if not (SITE/"index.html").is_file():errors.append("Missing docs/index.html")
for f in SITE.rglob("*.html"):
 s=f.read_text().strip()
 if not s:errors.append("Empty HTML: "+str(f));continue
 p=Check()
 try:p.feed(s);p.close()
 except Exception as e:errors.append(f"HTML parse error {f}: {e}")
 if p.stack:errors.append(f"Unclosed HTML tags {f}: {p.stack[-5:]}")
 for ref in re.findall(r'(?:src|href)=[\"\']([^\"\']+)',s):
  if ref.startswith(("https://","http://","mailto:","#","data:")):continue
  target=(f.parent/ref.split("#")[0]).resolve()
  if not target.exists():errors.append(f"Broken local reference {f}: {ref}")
css=list(SITE.rglob("*.css"))
if not css:errors.append("No CSS file")
for f in css:
 s=f.read_text().strip()
 if not s:errors.append("Empty CSS: "+str(f))
 if s.count("{")!=s.count("}"):errors.append("Unbalanced CSS braces: "+str(f))
if errors:
 print("\n".join("ERROR: "+e for e in errors));sys.exit(1)
print(f"Validation passed: {len(list(SITE.rglob('*.html')))} HTML page(s), {len(css)} CSS file(s).")
