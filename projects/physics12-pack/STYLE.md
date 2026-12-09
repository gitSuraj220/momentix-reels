# Physics Complete Board Pack — style guide

This is the rulebook for every chapter of the Momentix **Class 12 Physics Complete Board Pack** (CBSE 2026-27, board paper on 16 Feb 2027).
Two reference files show the approved look — copy from them, never invent a new style:

- `kit/sample.html` — chapter opener + notes pages (Chapter 1, pages 1–2). **Approved by Suraj, 9 Dec 2026.**
- `kit/template.html` — end-of-chapter pages: summary table, board questions, practice sheet, answer key.
- `kit/ch01.html`, `kit/ch02.html` — the two finished reference chapters (9 and 10 pages). When in doubt, do what these do.

All styles live in `kit/pack.css`. Do not add inline colours or new fonts. If a new component is truly needed, add it to `pack.css` and note it at the bottom of this file.

## 1. Build and check

```
pip install playwright && python3 -m playwright install chromium   # once, if needed
python3 mk.py ch03.html final/ch03.pdf
```

`mk.py` prints `[[page, spare_px], ...]` and the KaTeX error count.

- Every page's spare px must be **0 or more**. A negative number means the content runs under the footer: cut words, never shrink the type.
- Aim for **0–60 px spare** on notes pages (a page that is half-empty looks unfinished). The last page of a section may have more.
- KaTeX errors must be **0**.
- Open the PDF and look at every page before you hand it over.

## 2. Page and type

| Thing | Rule |
|---|---|
| Page | A4, one `<div class="pg">` per page. Each page has `.rh` (running header), `.edge` (teal tab), `.ft` (footer with page number). |
| Body font | Poppins (`P`), 9.2 pt, line-height 1.45. Do not change these per page. |
| Colours | navy `#12264d` (headings, formula boxes), teal `#0e8f7e` (section numbers, tips, figure +), amber `#b7791f` (marks, exam boxes), red `#c53030` (mistakes, − charges). |
| Maths | KaTeX, inline `$...$`. Use `\dfrac` for fractions in formulas. Use `\lt` / `\gt` instead of `<` / `>` inside maths. Use `{}^nP` not `^nP`. |
| Units | Upright text outside maths: `N m² C⁻²`, `N/C`, `C m`. |
| Language | Simple, clear **English**, short sentences. Class 12 student level. No Hinglish in the PDF. |

## 3. Chapter structure (in this order)

1. **Opener** (`.op`, page 1 only): `CHAPTER 0N · UNIT X NAME`, title on two lines, three chips:
   - `.chip.hot` = the unit-group weightage (see CHAPTER_PLAN.md), e.g. "Units III–IV carry 17 marks"
   - `NCERT Ch N`
   - `Board 2027 · Paper on 16 Feb`
   - The faint background SVG (`svg.bg`) should be a simple line drawing for the chapter (field lines, a lens, a coil…).
2. **Two cards** (`.grid2`): "In this chapter" (numbered topic list, 4–6 items) and "Most asked in boards" (4 items).
3. **Sections** `h2` with `<span class="sn">N.M</span>`, numbered like NCERT topics. Inside a section:
   - 2–4 lines of theory, then the formula in a `.fbox` (label on the left, formula on the right).
   - Key words in `<span class="k">`.
   - Lists of properties in `ul.pts` (max 4–5 points).
   - Diagrams as inline SVG with a `figcaption` "Fig N.M · ...".
4. **Derivations** in an `.ex` box with header `DERIVATION · NAME` and `<span>3 marks · most asked</span>` (or the real marks):
   - Numbered `ol.steps`, each step ends with a `.mk` badge (½, 1…). **Badges must add up to the marks in the header.**
   - Diagram on the right (`.split` with `grid-template-columns:1fr 225px`).
   - Final `.fbox` labelled RESULT, with direction if it is a vector.
   - Follow it with a `.call.exam` "How marks are given" box for the most-asked derivations.
5. **Solved examples** in `.ex` with header `SOLVED EXAMPLE N.M` + marks. One line of question, the working, and the answer in `.ans`. Aim for 2–4 per chapter; a 5th is fine when it covers a common trap (e.g. a negative Kirchhoff current).
6. **Call-out boxes** — use each where it helps, not on every page:
   - `.call.tip` "Board tip" — a 1-mark "why" or a shortcut.
   - `.call.warn` "Common mistake" — what students actually get wrong.
   - `.call.exam` "How marks are given" — step marking for derivations.
7. **Quick check** `.card` with `h4` "Quick check · 1 mark", a 4-option `.mcq`, and the answer with a one-line reason.
8. **End pages** (copy from `template.html`):
   - `CHAPTER SUMMARY` table (`table.sum`): every formula in the chapter, one row each.
   - `BOARD QUESTIONS`: 3–5 questions in `.pyq` boxes, each solved in marked steps.
   - `PRACTICE SHEET`: 10–12 questions (mix of 1, 2, 3 and one 5-mark), marks on the right.
   - `ANSWER KEY`: short working for every practice question.

## 4. Content rules (very important)

- **Syllabus:** CBSE 2026-27 / NCERT rationalised. Never include deleted topics (list in CHAPTER_PLAN.md).
- **Correctness first.** Check every formula, sign, unit and number. Work out every numerical answer yourself and check it twice.
- **Original writing.** Do not copy NCERT text, NCERT examples or any other book or website. Explain in your own words and make your own numbers.
- **Board questions:** label them `BOARD-STYLE · N MARKS`. Only write a year (e.g. `CBSE 2024 · 3 MARKS`) when Suraj gives you that exact question from an official CBSE paper. Never guess a year. Always write your own solution.
- **"Most asked" claims** must be things that really come up often (derivations NCERT lists, standard Gauss's-law cases, etc.). Do not make up statistics.
- No brand logos, no photos of real people. Diagrams are drawn in SVG by code.

## 5. Diagrams (SVG)

- Width 200–260 px for side figures, up to the full column for big ones. Use `viewBox`.
- Colours: + charge teal circle, − charge red circle, vectors as thick lines with a marker arrowhead, construction lines `#c9d1e0` dashed, labels `#6b7385` 9–12 px Poppins 700.
- Vector symbols in SVG: italic `KaTeX_Math` font (e.g. the dipole's *p*).
- Every `<marker>` needs a unique id within the page (`ah`, `b`, `r`, `g`, `o` are used in Chapter 1 — pick new ids per figure).
- Every figure gets a caption: `Fig chapter.number · what it shows`.

## 6. Page count per chapter

8–10 pages (heavy chapters up to 12): about 6–7 notes pages, 1 summary + board-questions page, 1 practice + answer-key page. Page numbers in `.ft .pn` run through the whole pack (Suraj will renumber when merging if needed — keep them per chapter starting at 1 if unsure).

## 7. Hand-over checklist (for every chapter)

- [ ] `mk.py` shows spare ≥ 0 on every page, KaTeX errors 0
- [ ] Looked at every page in the PDF: nothing cut off, no overlaps, no empty half pages
- [ ] No deleted topics; all NCERT-listed derivations for the chapter are present
- [ ] Every derivation: marks badges add up to the header marks; result boxed with direction
- [ ] Every numerical answer worked out and checked twice
- [ ] Opener chip shows the correct unit weightage
- [ ] Summary table has every formula of the chapter
- [ ] Board questions labelled BOARD-STYLE (no invented years)
- [ ] Practice sheet 10–12 questions, all in the answer key
- [ ] Hand over `chNN.html` + `final/chNN.pdf`

## Added components log

- 9 Dec 2026: `.pyq`, `.sec-banner`, `ol.prac`, `.key`, `table.sum` (end pages).
