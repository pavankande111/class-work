"""Shared helpers for Science & Technology Part 1 (Std 10) question banks."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qbank import Paper, ROOT
import figs
import matplotlib.pyplot as plt
T = tempfile.mkdtemp()
SUBJ = "SCIENCE & TECHNOLOGY – I"

def new(chapter): return Paper(SUBJ, chapter)

def done(P, folder, title):
    print(P.save(os.path.join(ROOT, folder, folder + "_Question_Bank.docx"), title + " – Question Bank"))

def fig(name, w, h):
    f, ax = plt.subplots(figsize=(w, h), dpi=200); return f, ax, f"{T}/{name}.png"

def finish(f, path):
    f.savefig(path, bbox_inches="tight", pad_inches=0.05); plt.close(f); return path
