"""Builds dist/fcfi-edocs-demo.html: public/index.html with the vendor libraries inlined,
so the whole demo is one file that can be emailed or double-clicked offline."""
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "public"
OUTPUT = HERE.parent / "dist" / "fcfi-edocs-demo.html"
VENDOR_SCRIPTS = ["vendor/qrcode.js", "vendor/jspdf.umd.min.js"]

html = (HERE / "index.html").read_text()
for src in VENDOR_SCRIPTS:
    code = (HERE / src).read_text()
    # A literal closing script tag inside the library would end the inline block early.
    code = code.replace("</script", "<\\/script")
    tag = f'<script src="{src}"></script>'
    assert tag in html, f"missing {tag}"
    html = html.replace(tag, f"<script>/* {src} */\n{code}\n</script>")
OUTPUT.parent.mkdir(exist_ok=True)
OUTPUT.write_text(html)
print(f"Wrote {OUTPUT.name} ({OUTPUT.stat().st_size // 1024} KB)")
