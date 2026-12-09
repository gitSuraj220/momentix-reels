# Physics 2027 Board Exams Pack: launch handoff

You (the new chat) are putting this paid PDF product live for Suraj (Momentix).
The **landing page is hosted on our own domain, Prime Picker**. Everything below is ready; do not rewrite the product.
Ask Suraj before changing the price, the wording or publishing anything.

---

## 1. Files (all in `~/Downloads/Physics_Pack/` on Suraj's Mac)

| File | What it is |
|---|---|
| `Physics_Complete_Board_Pack.pdf` | **The paid product.** 133 pages, A4, 5 MB. Deliver only after payment. Never put it on the website or a public link. |
| `Physics_Pack_Cover.jpg` | Product cover (2382 × 3369). Use as product image on the payment page. |
| `listing/Physics_Pack_Landing_Site.zip` | **The landing page, ready to upload** (index.html + img/ + free sample PDF). Details in section 4. |
| `listing/Physics_Pack_Free_Sample.pdf` | Free 10-page sample (cover, how-to, contents, all of Chapter 14). Public; OK to link anywhere. |
| `listing/preview_1_cover.jpg` … `preview_7_bonus_sheet.jpg` | Page previews for the payment page gallery or posts. |

---

## 2. Price

**₹149 launch price until 31 Dec 2026, 11:59 PM IST. ₹249 from 1 Jan 2027.**

- Students in India buy study PDFs on impulse under ₹200; above that they ask parents.
- Market check (Dec 2026): an 18-page Class 12 physics formula PDF sells for ₹30 on Topmate; printed 4-subject handwritten notes sell for ₹359 on the PW store. Ours is a complete 133-page Physics pack, so ₹149–249 is fair and still cheap.
- The ₹249 strike-through is real (the price really goes up on 1 Jan). Never show a fake "MRP ₹999, 85% off".
- On 1 Jan: change the price to ₹249 on the payment page AND on the landing page (section 4, "Price change on 1 Jan").

---

## 3. Punch line

**Main:** **Har derivation. Har step. Har mark.**
**Headline:** Physics 2027 Board Exams Pack: all chapters covered, every step with marks.
**Hook (reels, ads, first line of captions):** Answer aata hai, phir bhi marks kat-te hain?

Alternates to A/B test:
1. "Physics mein marks steps se milte hain. Ye pack wahi steps sikhata hai."
2. "133 pages. 14 chapters. Ek bhi derivation adhoora nahi."
3. "16 Feb se pehle poori Physics, examiner ki nazar se."

---

## 4. Landing page on Prime Picker

### What is in the zip
```
index.html                     the whole page (HTML + CSS + a small script, no build step)
img/cover.jpg                  hero cover
img/og-cover.jpg               share preview image (WhatsApp/Instagram link preview)
img/p2_contents.jpg … p7_bonus_sheet.jpg   gallery pages
Physics_Pack_Free_Sample.pdf   free sample, linked from the price section
```
It is a plain static page: upload the folder as it is. Fonts load from Google Fonts; nothing else is external.

### Suggested URL
`https://<primepicker domain>/physics-2027/` (upload the unzipped folder to a `physics-2027` folder). Any path works; keep the files together because links are relative.

### Must-do before going live
1. **Checkout link.** Create the product on the payment platform first (SuperProfile digital product, ₹149, deliverable = `Physics_Complete_Board_Pack.pdf`). Then open `index.html`, find this line near the bottom:
   ```js
   const BUY_URL = ''; // <-- PASTE THE CHECKOUT LINK HERE ...
   ```
   and paste the checkout link between the quotes. While it is empty, the buy button shows "Checkout opens soon" and does nothing (safe default).
2. **Share image.** In `<head>`, change `content="img/og-cover.jpg"` of `og:image` to the full URL, e.g. `https://<domain>/physics-2027/img/og-cover.jpg`, so WhatsApp and Instagram show the cover when the link is shared.
3. **Check on a phone**: buy button opens checkout, gallery arrows scroll, free sample opens, countdown shows days left to 31 Dec, no sideways scroll.
4. Show Suraj the live page before sharing it anywhere.

### Price change on 1 Jan (or end the offer)
In `index.html` replace the launch texts: `₹149` → `₹249`, remove `<s>₹249</s>`, and change the "Launch price till 31 December" section heading and line under it (e.g. "Price ₹249"). The countdown hides nothing by itself; after 31 Dec it shows 00, so remove the `<div class="timer">` block too. Change the payment page price at the same time.

### Page sections (for reference)
Sticky top bar with "Get the pack" → hero (cover, "Physics 2027 / Board Exams Pack", punch line, ₹149 ~~₹249~~ button) → "Answer aata hai, phir bhi marks kat-te hain?" with an answer sheet marked in red pen (½ per step, 2/2) → what's inside (14 chapters, 56 derivations, 69 solved examples, 45 board questions, 160 practice questions, 55 quick checks) → gallery of 6 real pages → all 14 chapters with page numbers and unit marks → 3-pass plan to 16 Feb → price card with countdown and free sample link → FAQ → final call to action → footer ("Independent study material. Not affiliated with CBSE or NCERT.") → sticky buy bar on phones.

No testimonials on purpose. Add only real student messages later, with their permission.

---

## 5. Payment page copy (SuperProfile or any checkout)

**Product name:** Physics 2027 Board Exams Pack (CBSE Class 12)

**Short description:** Complete CBSE Class 12 Physics for the 2027 board exam: all 14 chapters, every derivation in numbered steps with the marks each step earns, solved board questions and a practice sheet with answers. Instant PDF download.

**What's inside:**
- All 14 chapters of the 2026-27 CBSE syllabus (NCERT order), 133 pages
- 56 derivations in numbered steps with marks on every step
- 69 solved examples, including "common trap" examples
- 45 board-style questions solved the way examiners mark them
- 160 practice questions with a full answer key
- 55 one-mark quick checks with answers and reasons
- "How marks are given", "Board tip" and "Common mistake" boxes in every chapter
- One-page chapter summary for every chapter
- Deleted topics left out (built for 2026-27)
- Bonus: Last 10 Minute Sheet (15 pages)
- Clickable chapter bookmarks; reads on phone, prints on A4

**FAQ (honest answers):**
- *Printed book?* No, a PDF, delivered instantly after payment. You can print it.
- *Latest syllabus?* Yes, CBSE 2026-27 with deleted topics removed. Match doubts with your NCERT textbook.
- *Guaranteed marks?* No guarantee. It shows exactly what examiners look for; the practice is up to you.
- *Share it?* Personal use only; please don't forward or upload it.
- *Hindi?* Notes are in simple English.
- *How do I get it?* Download link right after payment and on the email entered at checkout.

---

## 6. Launch flow

1. Payment product live as a **draft** → Suraj checks → publish.
2. Paste the checkout link in `index.html` → upload to Prime Picker → Suraj checks on phone.
3. Instagram reel with the hook line → comment "PHYSICS" → auto-DM with two buttons: "Free Sample (Ch 14)" (sample PDF link on the site) and "Full Pack ₹149" (landing page link). Follow gate on, 30 s delay, same style as the existing automations.
4. People who already got the free Last 10 Min Sheet are warm leads: one story/DM pointing to the landing page.
5. Bio link → landing page.

---

## 7. Rules

- Instagram captions never name Suraj or the YouTube channel.
- No fake discounts, fake reviews, fake "1000+ students bought", invented testimonials or marks guarantees.
- Never type passwords or payment details; Suraj logs in himself. Domain/hosting logins are Suraj's to enter.
- Drafts first; publish, price changes and payouts only with Suraj's OK.
- Board date "16 Feb 2027" is as stated by Suraj; re-check against the official CBSE date sheet when it is out and update the page if it changes.
- The full PDF is never uploaded to the website or shared by a public link.

---

## 8. Quick facts

| | |
|---|---|
| Pages | 133 (cover, how-to, contents, chapters pp. 4–117, bonus pp. 118–133) |
| Chapters | 14 · Derivations 56 · Solved examples 69 · Board questions 45 · Practice 160 + key · Quick checks 55 |
| Bonus | Last 10 Minute Sheet, 15 pages |
| Format | PDF, A4, 5 MB, chapter bookmarks |
| Syllabus | CBSE 2026-27, deleted topics removed |
| Price | ₹149 till 31 Dec 2026 → ₹249 |
