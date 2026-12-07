# FCFI eDocs: pitch demo

A clickable demo of the proposed Digital Document Management and Approval System for the Federal College of Forestry, Ibadan, by Arthurite Integrated.

It runs entirely in the browser. There is no backend: data is kept in the viewer's own browser (localStorage, plus IndexedDB for attachments), so each viewer has their own copy. Branding (crest, logo, colours, fonts, department names and campus address) follows the college website, [fcfibadan.edu.ng](https://fcfibadan.edu.ng/). **All people and records are fictitious sample data**, and every issued letter is watermarked "SAMPLE · not an official document".

## What it shows
- Sign-in with staff ID or matric number (every demo account uses the password `fcfi2026`)
- Leave requests, memos, requisitions, papers for review, promotion files and student petitions
- Configurable approval routes, with approve / return / reject, tracking, reminders and stand-ins
- Approved documents issued as PDFs on a letterhead, with a signature, a stamp and a scannable QR code, plus a Verify page
- Archive search, reports and an audit trail for every document

See [DEMO-SCRIPT.md](DEMO-SCRIPT.md) for the presentation run-of-show, and [DECISIONS.md](DECISIONS.md) for why it was built this way.

## Layout
| Path | What it is |
|---|---|
| `public/index.html` | The whole app (HTML, CSS and JavaScript) |
| `public/vendor/` | jsPDF 2.5.1 and qrcode-generator 1.4.4 (both MIT) |
| `public/assets/`, `public/brand.js` | College crest and logo from fcfibadan.edu.ng (`brand.js` embeds them so the demo works offline) |
| `scripts/build_single_file.py` | Builds `dist/fcfi-edocs-demo.html`, a single offline file |
| `amplify.yml` | AWS Amplify Hosting settings (publishes `public/` only) |

## Presentation copy with real officers' names
Office titles (Provost, Deputy Provost / Academic Officer, Ag. Registrar, Bursar, HOD) match the college website, but the names in this repo are fictitious. For a presentation, real names can be added locally:

1. Create `public/local-names.js` (git-ignored, never commit it) defining `LOCAL_NAME_OVERRIDES = { userId: { name, title } }`.
2. Run `python3 scripts/build_single_file.py --presentation` to make `dist/fcfi-edocs-presentation.html`.

Letters approved by anyone in that file show "Approved electronically" instead of a drawn signature. The hosted site and the normal build never include the file.

## Run locally
Open `public/index.html` in Chrome or Edge, or serve the folder:

```bash
python3 -m http.server 8000 --directory public
```

## Hosting
AWS Amplify Hosting deploys `public/` on every push to `main` (see `amplify.yml`). There is no build step.
