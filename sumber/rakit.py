"""Merakit index.html dari sumber/denah.html dan three.min.js.
Jalankan dari mana saja: python3 sumber/rakit.py"""
from pathlib import Path

s = Path(__file__).resolve().parent
html = (s / "denah.html").read_text(encoding="utf-8")
assert html.count("/*THREE*/") == 1, "penanda /*THREE*/ harus ada tepat satu"
hasil = html.replace("/*THREE*/", (s / "three.min.js").read_text(encoding="utf-8"))
(s.parent / "index.html").write_text(hasil, encoding="utf-8")
print("index.html selesai dirakit,", len(hasil.encode()), "byte")
