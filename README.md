# FCFI eDocs: pitch demo

A clickable demo of the proposed Digital Document Management and Approval System for the Federal College of Forestry, Ibadan, by Arthurite Integrated.

It runs entirely in the browser. There is no backend: data is kept in the viewer's own browser (localStorage, plus IndexedDB for attachments), so each viewer has their own copy. **All people and records are fictitious sample data**, and the letterhead, crest and stamp are placeholders.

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
| `scripts/build_single_file.py` | Builds `dist/fcfi-edocs-demo.html`, a single offline file |
| `amplify.yml` | AWS Amplify Hosting settings (publishes `public/` only) |

## Run locally
Open `public/index.html` in Chrome or Edge, or serve the folder:

```bash
python3 -m http.server 8000 --directory public
```

## Hosting
AWS Amplify Hosting deploys `public/` on every push to `main` (see `amplify.yml`). There is no build step.
