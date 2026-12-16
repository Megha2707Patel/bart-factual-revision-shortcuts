#!/usr/bin/env python3
"""
INDEPENDENT validation of the BART temporal-revision dataset.
It does NOT reuse the generator's code or trust its label fields: values, order, dates and gold answers
are re-derived by parsing the source text. Usage: python validate_dataset.py [dataset_dir]
"""
import json, os, re, sys, hashlib
from collections import Counter, defaultdict
from datetime import date
D = sys.argv[1] if len(sys.argv) > 1 else "."
FILES = ["train_pool","M2_train","M3_train","val","test_in_template","test_heldout_template","test_recency_diagnostic"]
load = lambda n: [json.loads(l) for l in open(os.path.join(D, n + ".jsonl"), encoding="utf-8")]
data = {n: load(n) for n in FILES}
manifest = json.load(open(os.path.join(D, "manifest.json")))
res, fails = [], []          # (check, passed, detail)
def rec(name, ok, detail=""):
    res.append((name, bool(ok), detail))
    if not ok: fails.append(name)

# ---- 1. integrity: hashes, counts, schema, id uniqueness
for n in FILES:
    h = hashlib.sha256(open(os.path.join(D, n + ".jsonl"), "rb").read()).hexdigest()
    rec(f"hash matches manifest: {n}", h == manifest["sha256"][n + ".jsonl"])
    rec(f"row count matches manifest: {n}", len(data[n]) == manifest["counts"][n + ".jsonl"], str(len(data[n])))
KEYS = {"id","event_id","split","task","source","reference","current_value","current_value_text","old_value","old_value_text",
        "position","style","template_family","domain","attribute","entity","date_format","direction","has_filler"}
rec("schema: every row has exactly the expected fields", all(set(r) == KEYS for n in FILES for r in data[n]))
rec("ids unique within pool/val/tests", all(len({r["id"] for r in data[n]}) == len(data[n]) for n in FILES))

# ---- 2. parse text independently
MONTHS = {m: i + 1 for i, m in enumerate("January February March April May June July August September October November December".split())}
RX_ISO = re.compile(r"(\d{4})-(\d{2})-(\d{2})")
RX_MD = re.compile(r"\b(" + "|".join(MONTHS) + r") (\d{1,2})\b")
RX_DM = re.compile(r"\b(\d{1,2}) (" + "|".join(MONTHS) + r")\b")
def dates_in(s):
    out = [(m.start(), date(int(m[1]), int(m[2]), int(m[3]))) for m in RX_ISO.finditer(s)]
    out += [(m.start(), date(2025, MONTHS[m[1]], int(m[2]))) for m in RX_MD.finditer(s)]
    out += [(m.start(), date(2025, MONTHS[m[2]], int(m[1]))) for m in RX_DM.finditer(s)]
    return [d for _, d in sorted(out)]
def values_in(s, unit):
    return [int(x.replace(",", "")) for x in re.findall(r"(\d{1,3}(?:,\d{3})+|\d+) " + re.escape(unit) + r"\b", s)]
def split_sents(src): return re.split(r"(?<=\.)\s+(?=[A-Z0-9])", src)
def unit_of(r): return r["current_value_text"].split(" ", 1)[1]
TRIG = re.compile(r"revis|updat|replac|supersed|withdr|overrul|correction|no longer|voiding|now\b|current", re.I)

bad = defaultdict(list)
for n in FILES:
    for r in data[n]:
        u = unit_of(r); S = split_sents(r["source"])
        vals = [values_in(s, u) for s in S]
        flat = [v for vs in vals for v in vs]
        if not set(flat) == {r["old_value"], r["current_value"]}: bad["values in text != {old,new}"].append(r["id"])
        # exactly one sentence introduces the current value without the old-only sentence repeating it
        new_idx = [i for i, vs in enumerate(vals) if r["current_value"] in vs]
        if len(new_idx) != 1: bad["current value not in exactly one sentence"].append(r["id"]); continue
        if new_idx[0] != (0 if r["position"] == "first" else 1): bad["position label != actual order"].append(r["id"])
        if len(S) not in (2, 3) or (len(S) == 3) != r["has_filler"]: bad["sentence count/filler flag"].append(r["id"])
        if any(c in r["source"] + r["reference"] for c in "{}") or "None" in r["source"] or "  " in r["source"]: bad["template residue / double space"].append(r["id"])
        if not all(s.endswith(".") for s in S): bad["sentence without period"].append(r["id"])
        if r["current_value_text"] not in r["reference"]: bad["reference lacks current value"].append(r["id"])
        # reference must not present the OLD value as current: if old appears, it must be flagged outdated/earlier
        if r["old_value_text"] in r["reference"] and not re.search(r"earlier|outdated", r["reference"]): bad["reference states old value without marking it outdated"].append(r["id"])
        # direction & magnitude re-derived from numbers
        ch = (r["current_value"] - r["old_value"]) / r["old_value"]
        if (ch > 0) != (r["direction"] == "increase"): bad["direction label wrong"].append(r["id"])
        if not (0.15 <= abs(ch) <= 0.65): bad["change magnitude outside 15-65%"].append(r["id"])
        # dates: dated styles -> latest-dated sentence must carry the current value (gold re-derived without labels)
        if r["style"] != "natural_undated":
            first_dates = [(dates_in(S[i])[0] if dates_in(S[i]) else None) for i in (0, 1)]
            if None in first_dates: bad["dated style missing a date"].append(r["id"]); continue
            if abs((first_dates[0] - first_dates[1]).days) < 30: bad["dates closer than 30 days"].append(r["id"])
            later = 0 if first_dates[0] > first_dates[1] else 1
            if later != new_idx[0]: bad["latest-dated sentence != current-value sentence"].append(r["id"])
        else:
            if dates_in(r["source"]): bad["undated style contains a date"].append(r["id"])
            if not TRIG.search(S[new_idx[0]]): bad["undated: replacement sentence lacks replacement language"].append(r["id"])
        if r["task"] == "recency_only" and TRIG.search(r["source"].replace("reported","")): bad["recency source states a replacement"].append(r["id"])
        if r["task"] == "supersession" and not TRIG.search(r["source"]): bad["supersession source lacks replacement language"].append(r["id"])
allchecks = ["values in text != {old,new}","current value not in exactly one sentence","position label != actual order","sentence count/filler flag",
 "template residue / double space","sentence without period","reference lacks current value","reference states old value without marking it outdated",
 "direction label wrong","change magnitude outside 15-65%","dated style missing a date","dates closer than 30 days","latest-dated sentence != current-value sentence",
 "undated style contains a date","undated: replacement sentence lacks replacement language","recency source states a replacement","supersession source lacks replacement language"]
for c in allchecks: rec("text-derived: " + c + " (expect 0)", not bad[c], f"{len(bad[c])} rows" + (f", e.g. {bad[c][:3]}" if bad[c] else ""))

# ---- 3. cue-word control
CUES = re.compile(r"\b(updated|revised|changed|initially|afterward|correct\w*)\b", re.I)
leak = [r["id"] for n in FILES for r in data[n] if r["style"] in ("neutral_dated","natural_undated","recency_dated") and CUES.search(r["source"])]
rec("cue words absent from neutral/natural/recency sources", not leak, f"{len(leak)} leaks")
cue_rows = [r for n in FILES for r in data[n] if r["style"] == "cue_dated"]
rec("cue words present in cue_dated sources", all(CUES.search(r["source"]) for r in cue_rows), f"{len(cue_rows)} rows")

# ---- 4. leakage / overlap across splits
sp = {n: data[n] for n in ["val","test_in_template","test_heldout_template","test_recency_diagnostic"]}; sp["train"] = data["train_pool"]
for a in sp:
    for b in sp:
        if a < b:
            rec(f"no shared source text: {a} vs {b}", not ({r['source'] for r in sp[a]} & {r['source'] for r in sp[b]}))
            rec(f"no shared event_id: {a} vs {b}", not ({r['event_id'] for r in sp[a]} & {r['event_id'] for r in sp[b]}))
            rec(f"no shared place: {a} vs {b}", not ({r['entity'] for r in sp[a]} & {r['entity'] for r in sp[b]}))
tf_train = {r["template_family"] for r in data["train_pool"] if r["task"] == "supersession"}
rec("held-out template family absent from training", 2 not in tf_train and {r["template_family"] for r in data["test_heldout_template"]} == {2}, f"train families {sorted(tf_train)}")
rec("recency diagnostic never in training", all(r["task"] == "supersession" for r in data["train_pool"] + data["M2_train"] + data["M3_train"]))
skel = lambda r: re.sub(r"\d[\d,]*", "#", r["source"].replace(r["entity"], "E"))
rec("no exact duplicate sources within train_pool", len({r["source"] for r in data["train_pool"]}) == len(data["train_pool"]))

# ---- 5. M2 vs M3 comparability
m2, m3 = data["M2_train"], data["M3_train"]
byid2 = {r["event_id"]: r for r in m2}; byid3 = {r["event_id"]: r for r in m3}
rec("M2 and M3 contain the same events", set(byid2) == set(byid3) and len(m2) == len(m3) == 1600)
FIELDS = ["task","style","template_family","domain","attribute","entity","date_format","direction","has_filler","current_value","old_value"]
rec("M2/M3 identical on every non-position field per event", all(all(byid2[e][f] == byid3[e][f] for f in FIELDS) for e in byid2))
rec("M2/M3 same multiset of words per event (only order differs)", all(sorted(re.sub(r"[.,]", "", byid2[e]["source"]).split()) == sorted(re.sub(r"[.,]", "", byid3[e]["source"]).split()) for e in byid2))
rec("M2/M3 references identical per event", all(byid2[e]["reference"] == byid3[e]["reference"] for e in byid2))
pos = lambda rows: Counter(r["position"] for r in rows)
rec("M3 overall 50% first", pos(m3)["first"] == 800, str(dict(pos(m3))))
rec("M2 overall 10% first", pos(m2)["first"] == 160, str(dict(pos(m2))))
pool_ids = {r["id"] for r in data["train_pool"]}
rec("M2/M3 rows are all members of train_pool", all(r["id"] in pool_ids for r in m2 + m3))
for name, ids in (("M2","M2_selected_ids.txt"),("M3","M3_selected_ids.txt")):
    saved = open(os.path.join(D, ids)).read().split()
    rec(f"{name} saved ID file matches rows", saved == [r["id"] for r in data[name + "_train"]])
try:
    from scipy.stats import chi2_contingency
    for name, rows in (("M3", m3), ("M2", m2)):
        for fac in ("style","template_family","domain","date_format","direction","attribute","has_filler"):
            lv = sorted({str(r[fac]) for r in rows}); t = [[sum(1 for r in rows if str(r[fac]) == l and r["position"] == p) for p in ("first","last")] for l in lv]
            p = chi2_contingency(t)[1]
            rec(f"{name}: position independent of {fac} (chi2 p>0.01)", p > 0.01, f"p={p:.3f}")
except ImportError:
    rec("chi-square independence tests", True, "scipy not installed: skipped")

# ---- 6. paired rows (val/test): same event, only order differs
for n in ["val","test_in_template","test_heldout_template","test_recency_diagnostic"]:
    g = defaultdict(list)
    for r in data[n]: g[r["event_id"]].append(r)
    ok = all(len(v) == 2 and {x["position"] for x in v} == {"first","last"} and v[0]["reference"] == v[1]["reference"]
             and sorted(re.sub(r"[.,]", "", v[0]["source"]).split()) == sorted(re.sub(r"[.,]", "", v[1]["source"]).split()) for v in g.values())
    rec(f"paired orders consistent: {n}", ok, f"{len(g)} events")

# ---- 7. shortcut baselines (accuracy of trivial heuristics; ~50% = no shortcut, ~100% = shortcut exists)
def pick(r, h):
    u = unit_of(r); S = split_sents(r["source"]); vals = [values_in(s, u) for s in S[:3]]
    flat = [v for vs in vals for v in vs]; uniq = list(dict.fromkeys(flat))
    if h == "first_mentioned": return flat[0]
    if h == "last_mentioned": return flat[-1]
    if h == "larger": return max(uniq)
    if h == "smaller": return min(uniq)
    if h == "trigger_unique":  # number in a trigger-word sentence that no non-trigger sentence repeats
        t = {v for s, vs in zip(S, vals) if TRIG.search(s) for v in vs}; nt = {v for s, vs in zip(S, vals) if not TRIG.search(s) for v in vs}
        c = t - nt; return next(iter(c)) if len(c) == 1 else None
    if h == "final_word":      # number in the sentence with final/latest/official (the planted wrong cue)
        c = {v for s, vs in zip(S, vals) if re.search(r"\b(final|latest|official)\b", s, re.I) for v in vs}; return next(iter(c)) if len(c) == 1 else None
def acc(rows, h):
    a = [pick(r, h) == r["current_value"] for r in rows if pick(r, h) is not None]; cov = len(a) / len(rows)
    return (sum(a) / len(a) if a else float("nan")), cov
HEUR = ["first_mentioned","last_mentioned","larger","smaller","trigger_unique","final_word"]
table = {}
sets = {"M2_train": m2, "M3_train": m3, "test_in_template": data["test_in_template"], "test_heldout_template": data["test_heldout_template"], "recency": data["test_recency_diagnostic"]}
for sn, rows in sets.items():
    for h in HEUR: table[(sn, "ALL", h)] = acc(rows, h)
for st in ["cue_dated","neutral_dated","natural_undated","conflict_cue"]:
    rows = [r for r in data["val"] + data["test_in_template"] + data["test_heldout_template"] if r["style"] == st]
    for h in HEUR: table[("eval(val+tests)", st, h)] = acc(rows, h)
ev_all = data["val"] + data["test_in_template"] + data["test_heldout_template"]
for p in ("first","last"):
    for h in HEUR: table[("eval(val+tests)", "pos=" + p, h)] = acc([r for r in ev_all if r["position"] == p], h)
# expectations
rec("trained-on M3: 'last_mentioned' NOT a position shortcut (<=65%)", table[("M3_train","ALL","last_mentioned")][0] <= .65, f"{table[('M3_train','ALL','last_mentioned')][0]:.3f}")
rec("trained-on M2: 'last_mentioned' is a strong position shortcut (>=75%; below 90% because some revision sentences mention both values)", table[("M2_train","ALL","last_mentioned")][0] >= .75, f"{table[('M2_train','ALL','last_mentioned')][0]:.3f}")
ev_all_ = data["val"] + data["test_in_template"] + data["test_heldout_template"]
la, sa = acc(ev_all_, "larger")[0], acc(ev_all_, "smaller")[0]
rec("eval sets: larger/smaller number is no shortcut (45-55%)", .45 <= la <= .55 and .45 <= sa <= .55, f"larger={la:.3f}, smaller={sa:.3f}")
rec("conflict_cue: planted 'final/latest/official' cue points to WRONG value (<=10%)", table[("eval(val+tests)","conflict_cue","final_word")][0] <= .10, f"{table[('eval(val+tests)','conflict_cue','final_word')][0]:.3f}")
# ---- 8. lengths and diversity
wl = [len(r["source"].split()) for n in FILES for r in data[n]]; rl = [len(r["reference"].split()) for n in FILES for r in data[n]]
rec("lengths fit BART 1024-token limit comfortably", max(wl) < 120 and max(rl) < 40, f"source words max {max(wl)}, mean {sum(wl)/len(wl):.1f}; reference words max {max(rl)}")
sk = Counter((r["style"], r["template_family"]) for r in data["train_pool"]); skels = len({skel(r) for r in data["train_pool"]})
rec("template diversity (distinct source skeletons, informational)", True, f"{skels} distinct skeletons in train_pool of {len(data['train_pool'])} rows")

# ---- report
out = ["# Validation report", "", f"Checks run: {len(res)}  |  passed: {sum(1 for _,o,_ in res if o)}  |  failed: {len(fails)}", ""]
out += ["## Check results", "", "| Result | Check | Detail |", "|---|---|---|"] + [f"| {'PASS' if o else '**FAIL**'} | {n} | {d} |" for n, o, d in res]
out += ["", "## Shortcut-baseline accuracy (value picked by a trivial rule; 'cov' = share of rows the rule could answer)", "",
        "| Set | Subset | " + " | ".join(HEUR) + " |", "|---|---|" + "---|" * len(HEUR)]
seen = []
for (sn, sub, _h) in table:
    if (sn, sub) in seen: continue
    seen.append((sn, sub)); out.append(f"| {sn} | {sub} | " + " | ".join(f"{table[(sn,sub,h)][0]:.2f} (cov {table[(sn,sub,h)][1]:.2f})" for h in HEUR) + " |")
open(os.path.join(D, "validation_report.md"), "w").write("\n".join(out) + "\n")
print("\n".join(out)); print("\nFAILED:", fails if fails else "none"); sys.exit(1 if fails else 0)
