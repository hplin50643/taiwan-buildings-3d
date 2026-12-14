"""Validate current five-view display and the school/campus home card roles."""
from pathlib import Path
from hashlib import sha256
import json, re

R = Path(__file__).resolve().parent
README = R / "README.md"
VIEWS = ("front", "rear", "left", "right", "top")
PREVIEW = R / "previews"
DISPLAY = PREVIEW / "display-webp"
PROOF = json.loads((DISPLAY / "preview-proof.json").read_text())["views"]
LINKED = re.compile(r"\[!\[([^\]\n]+)\]\(([^)\n]+)\)\]\(([^)\n]+)\)<br>")
def digest(f):
    return sha256(f.read_bytes()).hexdigest()
def require(condition, context):
    if not condition:
        raise ValueError(context)
current = README.read_text().split("## 模型預覽", 1)[1].split("## 建物與時間範圍", 1)[0]
table = [line for line in current.splitlines() if line.startswith("|")]
require(len(table) == 4 and all(line.count("|") == 4 for line in table), "Expected one three-column current preview table")
rows = []
for row, names in zip(table[2:], (VIEWS[:3], VIEWS[3:])):
    links = LINKED.findall(row)
    require(len(links) == len(names), "Unexpected display row")
    for (_, src, target), name in zip(links, names):
        spec = PROOF[name]
        img = DISPLAY / f"{name}-640.webp"
        png = PREVIEW / f"{name}.png"
        require(src == str(img.relative_to(R)) and target == str(png.relative_to(R))+"?raw=true", name)
        require(digest(img) == spec["webp_sha256"] and digest(png) == spec["source_sha256"], name)
        require(img.read_bytes()[:4] == b"RIFF" and img.read_bytes()[8:12] == b"WEBP", name)
        require(png.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n", name)
        rows.append({"view": name, "webp": src, "original": target, "webp_sha256": digest(img), "original_sha256": digest(png)})
for parent in (R.parents[1], R.parents[2]):
    rel = R.relative_to(parent).as_posix()
    front = rel+"/previews/display-webp/front-640.webp"
    gallery = rel+"/previews/display-webp/README.md"
    main = rel+"/README.md"
    link = re.compile(r"\[!\[[^\]]+\]\("+re.escape(front)+r"\)\]\("+re.escape(gallery)+r"\)<br>\*\*\[圖書資訊綜合大樓\]\("+re.escape(main)+r"\)\*\*")
    require(len(link.findall((parent/"README.md").read_text()))==1 and (parent/gallery).is_file() and (parent/main).is_file(), str(parent))
    rows.append({"readme": str((parent/"README.md").relative_to(R.parents[2])), "cover": front, "cover_destination": gallery, "details": main})
report = {"passed": True, "checks": {"one_image_first_three_column_table": True, "five_webps_and_original_pngs_match_proof": True, "school_and_campus_card_destinations_preserved": True}, "rows": rows}
(R/"readme-view-check.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n")
print("PASS current model preview views and parent card roles")
