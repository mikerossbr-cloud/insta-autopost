"""Apaga as mídias dos posts já publicados (mantém o post.json como histórico).
Só apaga quando status == "publicado" (todas as contas saíram)."""
import json
from pathlib import Path

POSTS = Path(__file__).resolve().parent / "posts"
EXT = {".jpg", ".jpeg", ".png", ".mp4", ".mov", ".webp"}
n = 0
for pj in POSTS.glob("*/post.json"):
    try:
        post = json.loads(pj.read_text())
    except Exception:
        continue
    if post.get("status") != "publicado":
        continue
    for f in pj.parent.iterdir():
        if f.suffix.lower() in EXT:
            f.unlink(); n += 1
    if not post.get("midia_apagada"):
        post["midia_apagada"] = True
        pj.write_text(json.dumps(post, ensure_ascii=False, indent=2))
print(f"mídias apagadas: {n}")
