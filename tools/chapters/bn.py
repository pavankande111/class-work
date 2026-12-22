"""Biology notes builder: PNotes + a genuine NEET previous-year question section (text taken from the question pool by id)."""
import json, os
from pn import *
import pn
SCR = "/tmp/claude-0/s/789641386426/scratchpad/bio"; pn.SCR = SCR
HERE = os.path.dirname(os.path.abspath(__file__)); PSEL = os.path.join(HERE, "pyq_sel")
PACK = "/home/user/awwsheeshh-ui/sheesh-s-phone/store/question-packs/neet-biology-pyq-2005-2026.json"


def brk(q):
    """statements A. B. C. / (a) (b) (c) / Statement I, II / Assertion, Reason / Choose ... on separate lines"""
    if "\n" in q: return q
    for pat in (r" (?={}[.)] )", r" (?=\({}\) ?)"):
        for seq in ("ABCDE", "abcdef"):
            k = [re.search(pat.replace("{}", c), " " + q) for c in seq]
            if all(k[:3]) and [m.start() for m in k[:3]] == sorted(m.start() for m in k[:3]):
                for c in seq: q = re.sub(pat.replace("{}", c), "\n", " " + q, count=1).lstrip(" ")
                break
    q = re.sub(r"\s+(?=(Statement II?|Assertion|Reason)\s*(\([AR]\)\s*)?:|In the light of|Choose the (correct|most)|Select the correct option|The (two )?correct (statement|answer))", "\n", q)
    if q.count("\n") >= 3: h, t = q.rsplit("\n", 1); q = h + "\n" + re.sub(r"\s+(?=(Identify|Arrange|Select|Choose|Which of|How many) )", "\n", t, count=1)
    return re.sub(r"\n+", "\n", q).strip()


def _pool():
    d = {}
    if os.path.exists(SCR + "/pyq/pool.json"):
        for x in json.load(open(SCR + "/pyq/pool.json")): d[f"{x['y']}-{x['n']}"] = dict(y=x["y"], q=x["q"], o=x["o"], a=x["a"])
    if os.path.exists(PACK):
        for i, p in enumerate(json.load(open(PACK))["questions"]): d[f"P{i}"] = dict(y="", q=p["question"], o=[o["text"] for o in p["options"]], a=str("ABCD".index(p["correct_answers"][0]) + 1))
    return d


class BNotes(PNotes):
    def pyqs(self, tag, items, n=20):
        """items: (id, answer 1-4, explanation[, dict(q=, o=, m=[(left,right),..], after=)]) ; m draws a List I / List II table"""
        os.makedirs(PSEL, exist_ok=True); fn = f"{PSEL}/{tag}.json"; sel = json.load(open(fn)) if os.path.exists(fn) else {}; pool = _pool(); used = {}
        assert len(items) == n and len({i[0] for i in items}) == n, (len(items), "PYQs")
        self.h1(f"NEET Previous Year Questions ({n})")
        self.para("These are actual NEET / AIPMT questions. The year is printed only where the source paper gives it. “NEET / AIPMT” alone means that the year could not be confirmed. Solve all of them first, then check the answers below.")
        key = []
        for k, it in enumerate(items, 1):
            i, a, why, ov = (*it, {})[:4]; x = pool.get(i) or sel[i]; used[i] = x
            if str(x["a"]) != str(a): print(f"   PYQ {k} {i}: source key {x['a']} / used {a} : {x['q'][:70]!r}")
            q = ov.get("q", re.sub(r"\s*\n\s*", " ", x["q"])); q = brk(re.sub(r"_{2,}", "……", re.sub(r"\bW (?=h(ich|at|en|ere|o)\b)", "W", q)).strip()); o = [re.sub(r"_{2,}", "……", re.sub(r"\s*www\.\S+.*$", "", z)).strip() for z in ov.get("o", x["o"])]; assert len(o) == 4 and all(o), i
            y = {"2026": "NEET 2026 re-exam"}.get(x["y"], "NEET " + x["y"]) if x["y"] else "NEET / AIPMT"
            self.para(f"<b>{k}.</b> {q}  <b>[{y}]</b>", before=5, after=1, keep=True)
            if "m" in ov: self.tbl(ov["m"], ov.get("w", [8, 8])); self.para("", after=0, size=4)
            if "after" in ov: self.para(ov["after"], after=1, keep=True)
            p = self.doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.6); p.paragraph_format.space_after = Pt(2); lb = [f"({j + 1}) {z}" for j, z in enumerate(o)]; mx = max(map(len, o))
            if mx <= 17:
                for t in (4.8, 9.0, 13.2): p.paragraph_format.tab_stops.add_tab_stop(Cm(t))
                self.rich(p, "\t".join(lb))
            elif mx <= 40:
                p.paragraph_format.tab_stops.add_tab_stop(Cm(9.0)); self.rich(p, lb[0] + "\t" + lb[1]); p.add_run().add_break(); self.rich(p, lb[2] + "\t" + lb[3])
            else:
                for j, z in enumerate(lb):
                    self.rich(p, z)
                    if j < 3: p.add_run().add_break()
            key.append([str(k), f"({a})", why])
        self.h2("Answers with reasons"); self.tbl([["Q", "Ans", "Reason"]] + key, [1.1, 1.3, 14.6])
        json.dump(used, open(fn, "w"), ensure_ascii=False, indent=1)
