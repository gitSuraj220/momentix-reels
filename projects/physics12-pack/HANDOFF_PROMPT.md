# Prompt for the second Claude account

Upload `Physics_Pack_Kit.zip` to the chat, then paste everything below the line. Change only the chapter number and name in the first line.

---

Make **Chapter 3: Current Electricity** of my *Class 12 Physics Complete Board Pack* (CBSE 2026-27, paper on 16 Feb 2027). It's a paid PDF for students, so quality and correctness matter more than speed.

The attached zip has everything:
- `STYLE.md` — the full rulebook. Read it first and follow it exactly.
- `CHAPTER_PLAN.md` — the chip text, page target and the deleted topics for every chapter.
- `kit/sample.html` — the approved design (Chapter 1 opener + notes pages). Copy its structure.
- `kit/template.html` — the end-of-chapter pages (summary, board questions, practice sheet, answer key).
- `kit/pack.css` — all styles. Don't add new colours or fonts.
- `mk.py` — builds the PDF and reports overflow per page.

Steps:
1. Unzip, read `STYLE.md` and `CHAPTER_PLAN.md`, and open `sample.html` + `template.html` to see the design.
2. Send me the chapter outline first (sections, every derivation, solved examples, board questions) and wait for my OK.
3. Build `kit/ch03.html` by copying the structure of the reference files. Draw all diagrams as SVG in code.
4. Run `python3 mk.py ch03.html final/ch03.pdf`. Fix every page until spare px ≥ 0 and KaTeX errors = 0. Cut words instead of shrinking text.
5. Look at every page of the PDF yourself, then go through the checklist in `STYLE.md` §7.
6. Give me `ch03.html` and `ch03.pdf`.

Rules that matter most:
- Original writing only: don't copy NCERT or any other book/website text or examples.
- No deleted topics (list in `CHAPTER_PLAN.md`).
- Work out every numerical answer yourself and check it twice.
- Label board questions `BOARD-STYLE · N MARKS`. Never invent a year.
