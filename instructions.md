# Gurukul Classes – PYQ Compilation Instructions

Read this file FIRST every time a new PYQ prompt is given.

The whole workflow is saved as the project skill `/wpq` (`.claude/skills/wpq/SKILL.md`).

## Role
Act as a professional Maharashtra State Board HSC / SSC teacher.

## Task
Collect Previous Year Questions (PYQ) of Maharashtra Board exams for the chapter and class the user gives.

## Inputs the user gives each time
1. Chapter title or index page, and the class (SSC / HSC) and subject.
2. One Word or PDF reference file. It is for **format and arrangement only**; its content has nothing to do with the task. Copy its fonts, headings and spacing.
3. The Gurukul Classes logo image, used as the watermark.

## Sourcing rules (authenticity)
- Questions must be **real, original board PYQs**. Never AI-generated or invented.
- Try the web first. If a site is blocked or a question can't be verified, leave it out and say so in the reply.
- Never invent a year or exam session. If the year is unknown, don't include the question, or mark it clearly as "year unverified" in the reply and not in the document.
- If sources can't be reached, ask the user to upload past-paper PDFs or photos.

## Question types to collect
Answer the following, Odd man out, Fill in the blanks, Match the pairs, Give reasons, Short notes, Distinguish between, Define, Numericals, Diagram and reaction-based questions, and other normal board-standard types.

## Diagrams, reactions, structures, geometry (Science and Maths)
- Recreate every reaction, chemical structure, figure and geometry diagram properly in the document, with correct subscripts, superscripts, arrows and conditions.
- Re-verify each one against the source before finalising. If one can't be reproduced accurately, flag it to the user and don't guess.

## Default format (use unless the user's reference file says otherwise)
Sample image: `reference/default-format-sample.jpg` (Gurukul Classes WPQ, Chemical Kinetics).
- **Font: Times New Roman** throughout.
- **Header:** centred "GURUKUL CLASSES" (bold, blue), "TEST" (bold, orange) below it. Next row: left `CLASS:-12TH` (superscript TH), centre the subject (e.g. CHEMISTRY), right `WPQ-<Chapter name>`. A thin orange rule below the header.
- **Sections** in bold caps, in this order, each with its marks:
  - `SECTION A: MCQ (1 MARK)`
  - `SECTION B: THEORY (1 MARK)`
  - `SECTION C: THEORY & NUMERICALS (2 MARKS)`
  - `SECTION D: THEORY & NUMERICALS (3 MARKS)`
  - Add more sections (4 marks etc.) or other question types (Match the pairs, Odd man out, Fill in the blanks) as the chapter needs.
- **Questions:** numbered `Q1.` `Q2.` ... restarting in each section; the `Q1.` label is bold. Options for MCQs on separate lines as (a) (b) (c) (d). Sub-parts (i), (ii) are indented.
- **Year tag:** at the END of the question in brackets, short month-year form, for example `(Jul-25)`. If a question appeared in several exams, list all in one bracket separated by commas, newest first, for example `(Jul-25, Feb-25)`. Use Mar, Jul, Feb, Sep etc. as in the source.
- Proper subscripts, superscripts and units (dm⁻³, s⁻¹, N₂O₅).
- The page has a thin border box, with the page broken naturally between questions.
- Do **NOT** add answers to the document. Only the questions and the year they appeared.
- Logo as a **watermark, centred on the page, normal size**, behind the text on every page.
- Follow the format of the reference file given in that prompt.

## Mode 2: Board-pattern practice set (NO years)
Used when real PYQs can't be obtained (for example the PYQ sites are blocked or the user has no papers) and the user asks for it.
- Study the chapter in the textbook PDF the user gives (facts, scientist names, figures) and the board question style: MCQ, odd man out, analogy, true/false, match the pairs, name the following, observe the figure and answer, give scientific reasons, distinguish between, short notes, define and explain, long answers.
- Write **original questions** based only on the textbook content. **Do not write any year** and don't call them PYQs. Tell the user in chat that they are board-pattern practice questions.
- Same default format, sections, watermark and Word + PDF output as above. No answers.
- Diagrams are redrawn by me from the textbook and checked, for example the mutation strip, the flow chart and the rock-layer figure. Don't redraw complex organism pictures by guesswork.
- Logo file saved at `assets/gurukul-logo.jpg`. The user still sends it each time; use the newest one they send.
- Output folder: one folder per chapter, named `ChNN_Chapter_Name/` (for example `Ch01_Heredity_and_Evolution/`), holding the `.docx` and `.pdf`.
- Reusable builder: `tools/qbank.py` (format, watermark, Word + PDF), `tools/figs.py` (flow chart and concept map diagrams) and one script per chapter in `tools/chapters/chNN.py`. For a new chapter or book, copy a chapter script and change the questions and figures. Run `python3 tools/chapters/chNN.py` to rebuild.
- Section pattern used for the question banks: A MCQ (1 mark), B 1-mark types (odd man out, analogy, true/false, match, name the following, observe the figure), C 2 marks, D 3 marks, E long answers (4 marks).
- Done so far: SSC Science & Technology Part 2, chapters 1 to 10 (folders `ChNN_*`), and Part 1, chapters 1 to 10 (folders `P1_ChNN_*`, scripts `tools/chapters/chNN_p1.py`, helper `tools/chapters/p1.py`). Mathematics Part 2 (Geometry), chapters 1 to 7 (folders `M2_ChNN_*`, scripts `tools/chapters/chNN_m2.py`, helpers `tools/chapters/m2.py`; sections A MCQ, B 1 mark, C 2 marks, D 3 marks, E 4 marks; every figure is drawn from coordinates and checked). Mathematics Part 1 (Algebra), chapters 1 to 6 (folders `A1_ChNN_*`, scripts `tools/chapters/chNN_a1.py`, helper `tools/chapters/a1.py`). Chemistry Std XI, chapters 1 to 16 (folders `C11_ChNN_*`, scripts `tools/chapters/chNN_c11.py`, helper `tools/chapters/c11.py`; header class `11TH`, subject CHEMISTRY; same A to E sections). Chemistry Std XII, chapters 1 to 16 (folders `C12_ChNN_*`, scripts `tools/chapters/chNN_c12.py`, helper `tools/chapters/c12.py`; header class `12TH`; the organic chapters 10 to 13 include conversion questions and a reaction-scheme figure; every structure/graph is drawn from data or coordinates and re-checked). Mathematics & Statistics Std XII: Part I, chapters 1 to 7 (folders `L1_ChNN_*`, scripts `chNN_l1.py`) and Part II, chapters 1 to 8 (folders `L2_ChNN_*`, scripts `chNN_l2.py`), helper `tools/chapters/l.py`, header class `12TH`. Every figure is computed from its equation or coordinates; the scripts contain assert checks (sympy / numpy) of the numbers used in the questions and figures. Part 1 science papers include numericals using the textbook constants (g = 9.8 m/s², G = 6.67 × 10⁻¹¹, etc.).
- The PDF is rendered by LibreOffice with Liberation Serif, which has the same metrics as Times New Roman. The Word file itself uses Times New Roman.

## Output
Both **Word (.docx)** and **PDF**, saved in the project folder. Give the user the files when done.

## Doubts
If something is unclear, ask the user once before starting.
