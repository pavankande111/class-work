---
name: notes
description: Build Gurukul Classes complete chapter NOTES (Word + PDF) for a Maharashtra State Board textbook (SSC/HSC), board + CET/NEET/JEE oriented, with self-drawn verified diagrams. Use when the user gives a textbook PDF / ebalbharati link and asks for notes of a chapter or of every chapter. Invoked as /notes.
---

# /notes: Gurukul Classes chapter notes

Act as an expert Maharashtra State Board teacher. For each chapter, write notes so complete that **a student or teacher who reads only these notes can explain the entire chapter**. Board-first, with CET / NEET / JEE foundation points.

Always read `instructions.md` first, and `NOTES/PROGRESS.md` (which chapters are done, which is next).

## Quality bar (the user's explicit demands)
- **Miss nothing from the book.** Every heading and subheading of the chapter becomes a section. Cover every definition, law, principle, reaction (balanced), derivation (step by step), formula, table, solved example, activity (what is done → observation → conclusion), "Do you know / Use your brain power / Think about it" point, and every figure of the book (redrawn by us).
- **Explain, don't just list.** Each concept gets: what it is → why/how it happens → example → exam angle.
- **Derivations**: every step, with reasons; use `N.derivation()` and `N.eqn()` (rendered mathtext).
- **Numericals**: the book's solved examples plus a few more, solved step by step; verify each answer with `assert` in the script.
- **Chemistry**: every equation through `nf.eq()` which asserts atom and charge balance (it already caught textbook misprints). Note textbook misprints in a "Textbook corrections" box.
- **Diagrams**: draw every book figure that matters (apparatus, structures, ray diagrams, graphs, cycles, flow charts) with matplotlib from coordinates/equations; render, **look at it**, fix overlaps and errors, re-check. Never copy images from the book.
- **Coverage check**: end every script with `N.coverage([...])` listing the chapter's key terms/headings taken from the book text (20–60 terms). The build fails if any is missing.
- **Exercise**: a "Textbook exercise – answer points" section answering every exercise question briefly (notes may contain answers; question banks may not).
- Then: quick-revision table, board tips, NEET/CET/JEE corner boxes, 10–15 practice MCQs with answer key.
- No unfinished text (`grep -n '\.\.\.'` on the script finds nothing in content). Typical length 12–25 pages.
- Same branding as /wpq: Gurukul header with **NOTES** and `NOTES-ChN`, logo watermark, border, Times New Roman.

## Toolkit
- `tools/notes.py` – `Notes(subject, "ChN", class_label)` (subclass of qbank.Paper): `title, h1, h2, para, bullets, numbered, box(kind, heading, lines)` with kinds `key, def, board, exam, remember, ex, act, deriv`; `table(rows, widths)` + `shade_header()`; `figure(path, width_cm, caption)`; `eqn(tex)`; `derivation(title, steps)` (str lines or `('eq', tex)`); `example(q, steps, ans)`; `activity(title, lines)`; `mcqs([(q, opts, ans)])` + `answer_key()`; `coverage(keywords)`; `save(docx)` → also PDF.
- Inline markup everywhere: `<b> <i> <sub> <sup>` (nesting allowed).
- `tools/chapters/nf.py` – `save, box, arr, mt` for figures; `eq(lhs, rhs, cond, note)` balanced-equation formatter; `rich(formula)`.
- **Physics / maths-heavy chapters:** `tools/chapters/pn.py` (`PNotes`, `finish()`; best templates `np12_13.py`, `np12_15.py`) and `tools/chapters/pf.py` (vectors, circuits, axes, magnets; `test_all()` makes contact sheets with `python3 npXX_NN_figs.py OUTDIR`). A raw line is rendered as an equation only if it contains a backslash (add `\,`). Multi-letter subscripts need braces. `dot()` radius is in points.
- LibreOffice cannot run twice at the same time: build one chapter after another (use `flock`).
- Check a suspected book misprint on the page image, not only in the extracted text.
- Older figure helpers worth reusing: `c12.py` (`mol`, `scheme`), `l.py` (`axes`, `dot`), `figs.py`.

## Files
- Script `tools/chapters/nNN_<prefix>.py` and figures `tools/chapters/nNN_<prefix>_figs.py` (dict `ALL`).
- Output `NOTES/<PREFIX>_ChNN_<Name>/<PREFIX>_ChNN_<Name>_Notes.docx/.pdf`.
- Prefixes: `S1` Std 10 Science 1, `S2` Std 10 Science 2, `A1` Std 10 Algebra, `M2` Std 10 Geometry, `C11` Chemistry XI, `C12` Chemistry XII, `P11` Physics XI, `P12` Physics XII (scripts `np11_NN.py`, `np12_NN.py`), `S9` Std 9 Science.

## Per-chapter workflow
1. Locate the chapter in the extracted text (`pdftotext -layout`), read **all** of it including boxes and exercise.
2. Write the heading list + key-term list (this becomes the coverage list).
3. Draw figures; render a contact sheet; view; fix.
4. Write the notes script; build; check `pdfinfo` pages; render pages (`pdftoppm -r 60`), view all pages as contact sheets; fix layout/tag/overflow issues.
5. Update `NOTES/PROGRESS.md`, commit + push (attribution lines from the system reminder), send PDF + DOCX with SendUserFile, then continue with the next chapter without waiting.
