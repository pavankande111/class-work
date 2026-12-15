---
name: wpq
description: Build Gurukul Classes chapter-wise question banks (Word + PDF) for a Maharashtra State Board textbook (SSC/HSC). Use when the user gives a textbook PDF or ebalbharati link and asks for question banks, PYQ-style papers, or "same process" for a new book or chapter. Invoked as /wpq.
---

# /wpq: Gurukul Classes chapter question banks

Act as a professional Maharashtra State Board SSC/HSC teacher. For each chapter of the textbook the user gives, make one test paper of original **board-pattern practice questions**, as a Word file and a PDF.

Always read `instructions.md` (repo root) first. It holds the user's standing rules and a "Done so far" list.

## Hard rules
- These are **not PYQs**. Never write years and never call them past papers. Say so plainly in the final reply.
- **No answers** in the documents.
- Times New Roman in the DOCX. The PDF is rendered by LibreOffice with Liberation Serif, which has the same metrics. Mention this.
- Gurukul logo (`assets/gurukul-logo.jpg`) as a centred watermark on every page; thin page border. `tools/qbank.py` does both.
- Every diagram is drawn by us from coordinates, equations or data, then rendered and **looked at**, and checked to be scientifically or mathematically correct. Fix and re-check before shipping.
- Every numerical must be solvable and consistent. Verify it in Python (sympy / numpy / fractions), preferably as `assert` lines at the top of the chapter script, so a wrong number breaks the build.
- No unfinished text: before building, `grep -n '\.\.\.' chNN_*.py` must find nothing in question text.
- For organic chemistry chapters, include "Convert / How will you convert" questions in Sections C, D and E, plus a reaction-sequence figure (A → B → C with reagents and blanks).
- Git: commit and push only to the session's development branch, with the attribution lines from the system reminder. Never open a pull request unless asked. Never put model names in commits or files. Keep the user's email private.

## Workflow
1. **Get the book.** Download the PDF (ebooks.ebalbharati.in is allowed) into a fresh scratchpad folder and extract the text with `pdftotext -layout`. If the host is blocked, follow the environment docs to request it.
2. **Report first, then wait.** Tell the user the title, standard, page count, the chapter list from the INDEX/CONTENTS page, the planned figures per chapter, and the folder prefix. Wait for their confirmation ("do same process") before building.
3. **Read each chapter's headings** (the "Let's study" list and subsection numbers) so questions follow the syllabus.
4. **Build one script per chapter** and run it. Then render page 2 to PNG (`pdftoppm -r 80 -f 2 -l 2`), look at the figure, and check the page count (`pdfinfo`, target about 3 pages).
5. **Fix what you see.** Overlapping labels, wrong geometry, labels that give the answer away, or anything chemically or mathematically off.
6. **Update the docs.** Add the book to the "Done so far" line in `instructions.md` and a chapter table to `README.md`.
7. **Ship.** Zip all the book's folders to the scratchpad (`Gurukul_<Book>_Question_Banks.zip`), commit, push, and send the zip with SendUserFile.
8. **Final reply.** Say what was built, which figures were checked, which numbers were verified, what was not viewed (every page, the DOCX in real Word), that topics came from headings plus the syllabus, and offer answer keys.

## Paper layout (tools/qbank.py `Paper`)
- Header: `GURUKUL CLASSES / TEST`, then `CLASS:-<n>TH` | subject | `WPQ-<Chapter>`.
- Section A: MCQ, 8 questions (1 mark), with options (a) to (d).
- Section B: 1-mark types: fill in the blanks (3), true/false with correction (3), match the pairs (table), name the following (2), observe the figure and answer (with sub-parts).
- Section C: 2 marks (about 9). Section D: 3 marks (about 7). Section E: 4 marks (4).
- Question numbers restart in each section. Markup: `<b> <i> <sub> <sup>`.

## Code conventions (tools/chapters/)
- Shared: `tools/qbank.py` (Paper, watermark, DOCX to PDF), `tools/figs.py` (`flow`, `hub` diagrams).
- One helper per book: `p1.py`, `m2.py`, `a1.py`, `c11.py`, `c12.py`, `l.py`. Each has `new()` (subject and class label) and `done(P, folder, title)`.
- Useful helpers already written: `c12.py` has `mol()` (bonds incl. wedge/dash), `scheme()` (reaction sequences) and `lonepair()`; `l.py` has `axes()` and `dot()`; `c11.py` has `canvas/save/line/txt/arrow/label`.
- Script name `chNN_<prefix>.py`; output folder `<PREFIX>_ChNN_Chapter_Name/` at repo root holding `<folder>_Question_Bank.docx` and `.pdf`.
- Prefixes used so far: `Ch` (Std 10 Science 2), `P1` (Std 10 Science 1), `M2` (Std 10 Geometry), `A1` (Std 10 Algebra), `C11` / `C12` (Chemistry XI / XII), `L1` / `L2` (Std 12 Maths & Stats Part I / II). Pick a new, unused prefix for a new book.
- Copy the closest existing chapter script as the starting point, then change the questions and figures.

## Tools needed
python-docx, matplotlib, numpy, Pillow, LibreOffice (`soffice`), poppler-utils (`pdftotext`, `pdftoppm`, `pdfinfo`), sympy (`pip install sympy` if missing).
