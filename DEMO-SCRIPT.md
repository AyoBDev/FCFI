# FCFI eDocs: demo run-of-show (about 12 minutes)

Open **`fcfi-edocs-presentation.html`** (real officers' names, keep it on the presenting laptop only) or **`fcfi-edocs-demo.html`** (fictitious names, safe to share) in Chrome or Edge. It is one file and works offline. All people and records are fictitious.

**Demo controls** are hidden in the small **Demo** pill at the bottom-left (or press the **`** key). From there you can sign in as anyone in one click, turn on phone view, simulate a weak network, open the Before / After overview, and reset the data. To the audience, everything else looks like the real product.

**Demo accounts:** every account uses the password **`fcfi2026`**. The staff IDs below are the same in both copies; in the presentation copy the Provost, Deputy Provost, Ag. Registrar, Bursar and HOD accounts show the real officers' names. The sign-in page has a "Demo accounts" list that fills in the form for you.

| Person | Role | Staff ID / matric no. |
|---|---|---|
| Mrs. Adebola Ogunleye | Staff (Lecturer II) | FCFI/STF/0412 |
| Dr. Kunle Adeyemi | Head of Department | FCFI/STF/0118 |
| Mr. Tunde Alabi | Ag. Registrar | FCFI/STF/0057 |
| Mrs. Ngozi Eze | Bursar | FCFI/STF/0031 |
| Dr. Funmilayo Bakare | Provost | FCFI/STF/0001 |
| Mr. Femi Oladipo | Level Adviser | FCFI/STF/0386 |
| Chinedu Okafor | Student, ND II | FCFI/ND/24/0137 |
| Mr. Segun Ajayi | ICT Administrator | FCFI/STF/0501 |

**Before you start:** Demo → **Reset demo data**. Set the browser zoom so it fills the projector. Turn Wi-Fi off once to confirm it still works.

| # | Time | Who | Do this | Say this |
|---|------|-----|---------|----------|
| 1 | 1:30 | (Demo → Before / After) | Show the two columns, then **Open FCFI eDocs**. | "Today a leave request is printed and carried to three offices and back. Here is the same request in eDocs." |
| 2 | 0:30 | Mrs. Ogunleye | Type her staff ID and password and **Sign in**. | "Every staff member signs in with their staff ID. Students use their matric number." |
| 3 | 2:00 | Mrs. Ogunleye | **New request → Leave Request**. Point at the balance and working days. **Attach a sample file** (it drops and resumes), or attach a real file from the laptop. **Submit**. | "Her balance is shown and weekends are excluded. On a weak connection, uploads pick up where they stopped." |
| 4 | 1:30 | Dr. Adeyemi (HOD) | In the message "…has been notified by email", click **Sign in as Dr. Kunle**. Open the attachment to preview it. **Approve**. | "The HOD is notified at once. He can open the attachment right here." |
| 5 | 1:00 | Mr. Alabi (Registry) | **Sign in as…** again. Point at the leave-record check. **Approve**. | "Registry sees the leave balance without pulling a file." |
| 6 | 1:30 | Dr. Bakare (Provost) | Turn on Demo → **Phone view**. **Approve**, then **View letter** → **Download PDF**. Open the PDF. | "Final approval. A real PDF on the letterhead, signed and stamped, and the document is locked." |
| 7 | 1:00 | (anyone) | Scan the letter's QR code with a phone. Then click the user menu → **Verify a document** and enter the reference. | "Anyone outside the college can check the letter is genuine." |
| 8 | 1:30 | Chinedu (Student) | In phone view, sign in with the matric number. **Submit a petition**, then open it to show the tracker. | "Students submit from their phones and can see who has their petition." |
| 9 | 1:00 | Mr. Ajayi (ICT Admin) | Phone view off. **Routes & settings** → add **Bursary** to a route, or create **Vehicle Request**. | "Routes are settings. Your ICT team changes them, with no new software." |
| 10 | 0:30 | Mr. Alabi (Registry) | **Archive & search** → type *Olokemeji*. Then **Reports**. | "Any approved document in seconds, and management can see where documents wait." |

**Optional extras if asked:**
- *"What if the HOD is away?"* As the HOD, set **Out of office** to Mr. Adekunle on the home page. Signed in as him, he now has the HOD's queue, marked "for Dr. Kunle Adeyemi".
- *"Who can see promotion files?"* As the HOD, open the promotion file: it is marked Restricted. Registry cannot open it until it reaches Registry's step.
- *"Paper review?"* As Mrs. Ogunleye, open **Seed pre-treatment…**: the HOD's comments are highlighted on the draft. Resubmit to create v2.
- *"Is it auditable?"* Every document has an audit trail that cannot be edited.
- *"Refresh / Back button?"* Both work, and every page has its own address.

**Backup:** record a screen capture of steps 2–6 the day before.

**Before the real presentation:** the crest, colours and department names already follow fcfibadan.edu.ng. Ask the ICT Center to confirm the real approval chains and letterhead layout, then adjust the routes (`seedDocTypes`) in `public/index.html`, and run `python3 scripts/build_single_file.py` to rebuild the one-file version (written to `dist/`). The "Today" figures on the Before / After screen are illustrative.

**About the QR code:** when the demo runs from a file on the laptop, scanning the code shows the reference, recipient and issue date as text. Once the app is hosted on a web address, the code will also link straight to that document's Verify page.
