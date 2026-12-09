"""Optional private Google Drive file fetcher; files explicitly listed are copied into the public site.
IMPORTANT: a file copied into GitHub Pages becomes publicly accessible. Do not list confidential files.
Secret: GOOGLE_SERVICE_ACCOUNT_JSON (raw or base64-encoded service-account JSON).
"""
import os,json,base64,io
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    manifest=ROOT/"config"/"drive_assets.json"
    items=json.loads(manifest.read_text()).get("assets",[]) if manifest.exists() else []
    if not items:
        print("No Drive asset IDs configured; skipping.")
        return
    raw=os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON","").strip()
    if not raw: raise RuntimeError("Drive assets are listed but GOOGLE_SERVICE_ACCOUNT_JSON is missing.")
    try: info=json.loads(raw)
    except json.JSONDecodeError: info=json.loads(base64.b64decode(raw))
    from google.oauth2.service_account import Credentials
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaIoBaseDownload
    service=build("drive","v3",credentials=Credentials.from_service_account_info(info,scopes=["https://www.googleapis.com/auth/drive.readonly"]),cache_discovery=False)
    out=ROOT/"site"/"assets"/"drive";out.mkdir(parents=True,exist_ok=True)
    for item in items:
        name=Path(item["name"]).name
        if not item.get("id") or not name: raise ValueError(f"Invalid Drive entry: {item}")
        req=service.files().get_media(fileId=item["id"]);buf=io.BytesIO();dl=MediaIoBaseDownload(buf,req);done=False
        while not done: _,done=dl.next_chunk()
        (out/name).write_bytes(buf.getvalue());print("Downloaded",name)
if __name__=="__main__":main()
