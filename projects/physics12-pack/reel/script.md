# Physics 2027 Board Exams Pack: sales reel script (v1, 9 Dec 2026)

**Idea (one sentence):** Physics boards mein marks har step pe milte hain, aur ye pack har derivation ko examiner ke steps aur marks ke saath sikhata hai.
**Goal:** sales (comments → DM → landing page) + shares ("Physics wale dost ko bhejo"). Reach is secondary.
**Length:** ~34 s at 2.8–3 words/s (98 words). Voice: Suraj's clone (same as the Physics sheet reel). Look: same chalkboard world as the cover (green board, chalk, red examiner pen).

| Time | Spoken (Hinglish) | On screen | Capture / asset |
|---|---|---|---|
| 0–3 s | **Answer bilkul sahi tha. Phir bhi 5 mein se sirf 3 marks?** | An answer sheet slams in; the final answer has a red ✓, but a red circle stamps **3/5**. | Code animation: ruled answer sheet, red-pen stamp SFX |
| 3–9 s | Kyunki Physics boards mein marks answer pe nahi, **har step pe** milte hain. Do steps chhoote, do marks gaye. | Camera pans up the sheet: two empty gaps between lines; red "−1", "−1" written in the margin. Text: **MARKS = STEPS** | Same sheet, red pen draw-on |
| 9–15 s | Isliye humne poori Class 12 Physics waise likhi hai, jaise examiner check karta hai. | The sheet flips into the real **cover** of the pack on the chalkboard; title "PHYSICS 2027 · BOARD EXAMS PACK" glows. | `Physics_Pack_Cover.jpg` |
| 15–22 s | 56 derivations, har step ke saath uske marks. 45 board questions, examiner ki marking ke saath. | Real page (derivation p. 74) zooms in; the ½ mark badges pop one by one, counter **56 DERIVATIONS**. Then a board-question page (p. 116), counter **45 BOARD QUESTIONS**. | `preview_3_derivation.jpg`, `preview_5_board_questions.jpg` |
| 22–26 s | 160 practice questions answer key ke saath, aur saare 14 chapters, deleted topics hata ke. | Fast flip of real pages (practice sheet, answer key, contents); chips pop: **160 PRACTICE · 14 CHAPTERS · 2026-27 SYLLABUS** | `preview_6_practice_answer_key.jpg`, `preview_2_contents.jpg` |
| 26–31 s | **Har derivation. Har step. Har mark.** Launch price ₹149, sirf 31 December tak. Comment karo "PHYSICS", free sample aur link DM mein. | Chalk text writes itself: HAR DERIVATION · HAR STEP · HAR MARK. Price card: **₹149** ~~₹249~~ "till 31 Dec". End card: **COMMENT "PHYSICS" ↓** with DM card showing two buttons: Free Sample · Full Pack ₹149. | Code animation |

**Payoff check:** the hook's promise ("why 3/5 when the answer was right?") is answered at 3–9 s and resolved by the product at 15–22 s with the ½-mark badges on a real page.

## SFX plan (per the SFX-variety rule)
- 0 s stamp "3/5": `cut_hit` / stamp take 1
- red "−1" marks: pen scribble (draw-on), 2 different takes
- sheet → cover flip: `swish` (page fan)
- ½ badges popping: `ui_pop` rotated across 3 pitches
- counters (56 / 45 / 160): `knock` ticks, varied
- chalk writing of the punch line: chalk draw-on texture
- price card reveal: `mallet` single note; end card: `whoosh_fast` in

## Alternative hooks (each with its own second sentence)
1. **"Physics mein 70 mein se 70 kaise aate hain? Answer se nahi, steps se."** → "Examiner har derivation mein har step ke ½ ya 1 mark deta hai."
2. **"Derivation yaad thi, phir bhi marks kat gaye?"** → "Kyunki ek step chhoota, aur us step ke marks gaye."
3. **"16 February ko Physics ka paper hai. Aur marks steps pe milte hain."** → "Ye pack har derivation ko examiner ke steps aur marks ke saath sikhata hai."

## Draft Instagram caption (no creator name, no YouTube mention)
Answer sahi, phir bhi marks kat gaye? 😶 Physics boards mein marks har STEP pe milte hain.

Physics 2027 Board Exams Pack (CBSE Class 12):
✅ 14 chapters, 2026-27 syllabus (deleted topics hata ke)
✅ 56 derivations, har step ke marks ke saath
✅ 45 board questions, examiner ki marking ke saath
✅ 160 practice questions + answer key
🎁 Bonus: Last 10 Minute Sheet

Launch price ₹149, sirf 31 December tak (phir ₹249).
📩 Comment "PHYSICS": free sample (Chapter 14) aur link DM mein.

Physics wale dost ko bhejo 👇
#cbse #class12 #physics #boardexam2027 #cbseclass12 #physicsnotes #boards2027 #studygram

## Claims to verify before posting
- 56 derivations, 69 solved examples, 45 board questions, 160 practice, 133 pages, 14 chapters: counted from the pack's source files by script (build_pack.py / counts on 9 Dec). OK.
- "Marks are given step by step": CBSE marking schemes award step marks for derivations and numericals (each chapter's "How marks are given" box). OK as a general statement; the 3/5 sheet is an illustration, not a real student's paper.
- ₹149 till 31 Dec, then ₹249: Suraj's pricing decision; must match the landing page and checkout.
- Board paper 16 Feb 2027: as stated by Suraj; re-check when CBSE publishes the date sheet (not said in this script's voice, only in alternative hook 3).
- The DM automation must exist before posting: comment "PHYSICS" → buttons "Free Sample (Ch 14)" + "Full Pack ₹149" (landing page link on Prime Picker).
