#!/usr/bin/env python3
import json, pathlib, sys, hashlib
base, donor, out = map(pathlib.Path, sys.argv[1:4])
out.mkdir(parents=True, exist_ok=True)

def inventory(root):
    result = {}
    for folder in ("res", "smali", "smali_classes2", "smali_classes3", "smali_classes4", "smali_classes5", "assets", "lib"):
        p = root / folder
        if p.exists():
            result[folder] = sorted(str(x.relative_to(root)) for x in p.rglob("*") if x.is_file())
    return result

a, b = inventory(base), inventory(donor)
lines = ["# One UI Home APK comparison", "", "This is an inventory, not a claim that donor features have been ported.", ""]
for section in sorted(set(a) | set(b)):
    aa, bb = set(a.get(section, [])), set(b.get(section, []))
    lines += [f"## {section}", f"- Base files: {len(aa)}", f"- Donor files: {len(bb)}", f"- Shared paths: {len(aa & bb)}", f"- Donor-only paths: {len(bb-aa)}", ""]
    if bb-aa:
        lines += ["### Donor-only paths", *[f"- `{x}`" for x in sorted(bb-aa)[:500]], ""]
for name, root in (("base", base), ("donor", donor)):
    manifest = root / "AndroidManifest.xml"
    if manifest.exists():
        (out / f"{name}-manifest.xml").write_text(manifest.read_text(errors="replace"))
(out / "inventory.json").write_text(json.dumps({"base":a,"donor":b}, indent=2))
(out / "comparison.md").write_text("\n".join(lines) + "\n")
