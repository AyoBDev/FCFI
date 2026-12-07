"""Builds dist/fcfi-edocs-demo.html: public/index.html with the vendor libraries inlined,
so the whole demo is one file that can be emailed or double-clicked offline.

With --presentation it also inlines public/local-names.js (real officers' names, git-ignored)
and writes dist/fcfi-edocs-presentation.html. Use that copy only on the presenting laptop."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "public"
PRESENTATION = "--presentation" in sys.argv
OUTPUT = HERE.parent / "dist" / ("fcfi-edocs-presentation.html" if PRESENTATION else "fcfi-edocs-demo.html")
LOCAL_NAMES_TAG = '<script src="local-names.js"></script>'
VENDOR_SCRIPTS = ["vendor/qrcode.js", "vendor/jspdf.umd.min.js", "brand.js"]

html = (HERE / "index.html").read_text()
assert LOCAL_NAMES_TAG in html, "missing local-names.js tag"
if PRESENTATION:
    VENDOR_SCRIPTS = VENDOR_SCRIPTS + ["local-names.js"]
else:
    # The public copy never carries real names, even if the local file exists.
    html = html.replace(LOCAL_NAMES_TAG, "")
for src in VENDOR_SCRIPTS:
    code = (HERE / src).read_text()
    # A literal closing script tag inside the library would end the inline block early.
    code = code.replace("</script", "<\\/script")
    tag = f'<script src="{src}"></script>'
    assert tag in html, f"missing {tag}"
    html = html.replace(tag, f"<script>/* {src} */\n{code}\n</script>")
# The favicon is a separate file when hosted; inline it so the single file stays self-contained.
import base64
crest = base64.b64encode((HERE / "assets" / "crest.png").read_bytes()).decode()
html = html.replace('href="assets/crest.png"', f'href="data:image/png;base64,{crest}"')
OUTPUT.parent.mkdir(exist_ok=True)
OUTPUT.write_text(html)
print(f"Wrote {OUTPUT.name} ({OUTPUT.stat().st_size // 1024} KB)")
