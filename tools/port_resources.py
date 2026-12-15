#!/usr/bin/env python3
"""Conservative visual-resource port: replace only identically named drawable/mipmap
resources already present in the Android 12 base. Never imports donor code or manifest.
"""
from pathlib import Path
import shutil, sys, json

base, donor = map(Path, sys.argv[1:3])
report = {"copied": [], "skipped_new": [], "errors": []}
for kind in ("drawable", "drawable-hdpi", "drawable-xhdpi", "drawable-xxhdpi",
             "drawable-xxxhdpi", "drawable-nodpi", "mipmap", "mipmap-hdpi",
             "mipmap-xhdpi", "mipmap-xxhdpi", "mipmap-xxxhdpi"):
    dst_root, src_root = base / "res" / kind, donor / "res" / kind
    if not src_root.is_dir():
        continue
    existing = {p.name: p for p in dst_root.iterdir() if p.is_file()} if dst_root.is_dir() else {}
    for src in src_root.iterdir():
        if not src.is_file():
            continue
        if src.name not in existing:
            report["skipped_new"].append(f"res/{kind}/{src.name}")
            continue
        dst = existing[src.name]
        if src.suffix.lower() not in (".png", ".webp", ".jpg", ".jpeg", ".xml", ".9.png"):
            continue
        try:
            shutil.copy2(src, dst)
            report["copied"].append(f"res/{kind}/{src.name}")
        except Exception as e:
            report["errors"].append(f"{src}: {e}")
Path("port-report.json").write_text(json.dumps(report, indent=2))
print(f"Copied {len(report['copied'])} matching resource files; skipped {len(report['skipped_new'])} donor-only files.")
if report["errors"]:
    raise SystemExit("Resource copy errors occurred.")
