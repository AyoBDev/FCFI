# Decisions

## 2026-12-06: FCFI eDocs pitch demo (build vs adopt)

**Need:** a demo of the Arthurite × FCFI document approval system that looks like the real app, for a client presentation.

**Options considered:**
- **Frappe Framework + Frappe HR / Education** (large, active open-source ecosystem): already has leave workflows with department approvers, letterheads on printed PDFs, role permissions and a student portal. Rejected for the pitch because it looks like a generic ERP, needs a heavy server (Python, MariaDB, Redis), and would take a lot of work to make look like a product built for FCFI. Still a candidate for the production build.
- **Workflow engines / DMS** (Loonflow, Validly, OpenKM, LogicalDOC): cover approval routing only. They have no letterhead output or student portal, so they save little over building.
- **Custom MVP** (Next.js + Postgres on AWS): the best long-term fit, but needs days of work plus hosting.
- **Realistic offline front-end demo** (chosen): hours of work and no risk of failing on stage.

**Choice:** the offline front-end demo, using two small MIT-licensed libraries instead of writing these parts by hand: **jsPDF 2.5.1** for real PDF downloads and **qrcode-generator 1.4.4** for scannable QR codes.

**Why:** the client chose the option that is fast and safe to present. The demo looks and behaves like the real app (sign-in, page URLs, real attachments, real PDFs) without needing a backend.
