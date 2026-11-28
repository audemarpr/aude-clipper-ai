"""Lightweight local Aude Clipper update checker. Does not require third-party packages."""
from pathlib import Path
import hashlib, json, os, shutil, tempfile, urllib.error, urllib.request, zipfile, ast

ROOT = Path(__file__).resolve().parent.parent
REPO = "audemarpr/aude-clipper-ai"
VERSION = ROOT / "version.txt"
FILES = ("app.py", "README.txt", "version.txt")

def version(v):
    parts = v.lower().lstrip("v").split(".")
    if not (1 <= len(parts) <= 4) or not all(x.isdigit() for x in parts):
        raise ValueError("Bad version")
    return tuple(map(int, parts + ["0"] * (4 - len(parts))))

def fetch(url, accept=None):
    headers = {"User-Agent":"AudeClipper/1.3"}
    if accept: headers["Accept"] = accept
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=20) as r:
        result = bytearray()
        while chunk := r.read(65536):
            result.extend(chunk)
            if len(result) > 8 * 1024 * 1024: raise ValueError("Update download too large")
        return bytes(result)

def main():
    current = VERSION.read_text().strip() if VERSION.exists() else "1.3.0"
    print("Aude Clipper: checking for updates (installed", current + ")")
    try:
        release = json.loads(fetch("https://api.github.com/repos/"+REPO+"/releases/latest", "application/vnd.github+json"))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print("Private repository releases are not accessible without authentication. Skipping updates.")
        else: print("Update check unavailable:", e)
        return
    except Exception as e:
        print("Update check unavailable; starting installed version:", e)
        return
    tag = release.get("tag_name", "")
    try:
        if version(tag) <= version(current):
            print("Up to date.")
            return
    except ValueError:
        print("Invalid remote version; skipping.")
        return
    assets = {a["name"]:a["browser_download_url"] for a in release.get("assets", [])}
    if "aude-clipper-update.zip" not in assets or "aude-clipper-update.sha256" not in assets:
        print("Release lacks verified assets; skipping.")
        return
    try:
        binary = fetch(assets["aude-clipper-update.zip"])
        checksum = fetch(assets["aude-clipper-update.sha256"]).decode("ascii").split()[0].lower()
        if len(checksum) != 64 or any(c not in "0123456789abcdef" for c in checksum):
            raise ValueError("Malformed checksum")
        if hashlib.sha256(binary).hexdigest() != checksum: raise ValueError("Checksum mismatch")
        with tempfile.TemporaryDirectory() as d:
            zpath = Path(d)/"update.zip"
            zpath.write_bytes(binary)
            with zipfile.ZipFile(zpath) as z:
                if sorted(z.namelist()) != sorted(FILES): raise ValueError("Unexpected update files")
                new = {name:z.read(name) for name in FILES}
            if new["version.txt"].decode().strip().lstrip("v") != tag.lstrip("v"):
                raise ValueError("Version mismatch")
            ast.parse(new["app.py"].decode("utf8"))
            backup = ROOT/"_update_backup"
            backup.mkdir(exist_ok=True)
            for name in FILES:
                if (ROOT/name).exists(): shutil.copy2(ROOT/name, backup/name)
            changed = []
            try:
                for name,content in new.items():
                    temp = ROOT/(name+".tmpupdate")
                    temp.write_bytes(content)
                    os.replace(temp, ROOT/name)
                    changed.append(name)
            except Exception:
                for name in changed:
                    if (backup/name).exists(): shutil.copy2(backup/name,ROOT/name)
                raise
        print("Installed", tag)
    except Exception as e:
        print("Update skipped safely:",e)

if __name__ == "__main__": main()
