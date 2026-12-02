#!/usr/bin/env python3
"""Build the verification matrix and the Table 8.4a test cases from docs/requirements.md.

Owner: test-engineer (WP-012).

Usage (from anywhere):
    python3 -I test/tools/build_matrix.py [--repo PATH] [--check]

Reads
    docs/requirements.md           every REQ row of section 8 and Table 8.4a
    test/tools/matrix_data.txt     equipment, procedures and one pass criterion per REQ
Writes
    docs/test/verification-matrix.csv
    docs/test/verification-matrix.md
    docs/test/table-8-4a-cases.md
--check prints the checks and the summary and writes nothing.

The script fails (exit 1) when a REQ has no data row, a data row has no REQ, a code is
unknown, or REQ-003 is violated. It reports (does not fail on) rows whose criterion status
is GAP or PART, because those are open decisions for the architect, not script errors.
"""
import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path

PHASES = ["Proto-A", "EVT", "DVT", "Pre-sale"]
STATUS_TEXT = {
    "W": "Written from the requirement text",
    "P": "Written with a value proposed by test-engineer [P]; needs acceptance",
    "PAR": "Complete in form; a named input does not exist yet",
    "PART": "A clause has no criterion",
    "GAP": "No criterion can be written",
}
METHOD_TEXT = {"T": "Test", "A": "Analysis", "I": "Inspection", "D": "Demonstration"}
BLOCK_TEXT = {
    "N": "No",
    "C": "Conducted or bus-level only until a legal basis is recorded",
    "Y": "Yes: needs a field; certified module (route R2) or the legal basis first",
}
BRINGUP_ONLY = {"ESD", "LOUPE", "IRON"}  # used by docs/test/proto-a-bring-up.md, not by a matrix row
STATED_MUSTS = {"T1": 121, "T2": 151, "T3": 157}  # requirements.md, "Architecture clarifications (1.0.2)" counts


def die(msg):
    print("ERROR: " + msg, file=sys.stderr)
    sys.exit(1)


def norm_prio(s):
    s = s.strip()
    return "-" if s in ("–", "-", "") else s


# ---------------------------------------------------------------- requirements
def parse_requirements(path):
    text = path.read_text(encoding="utf-8")
    reqs, order = {}, []
    section = ""
    for line in text.splitlines():
        m = re.match(r"^### (8\.\d+ .*?)(?: \(REQ.*)?$", line)
        if m:
            section = m.group(1)
            continue
        if not line.startswith("| REQ-"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
        if len(cells) != 7:
            die("unexpected column count in: " + line[:80])
        rid, body, source, t1, t2, t3, ver = cells
        first = re.split(r"(?<=[.;:])\s", body, maxsplit=1)[0]
        summary = first if len(first) <= 120 else first[:117].rstrip() + "..."
        if rid in reqs:
            die("duplicate " + rid)
        reqs[rid] = dict(id=rid, section=section, text=body, summary=summary, source=source,
                         T1=norm_prio(t1), T2=norm_prio(t2), T3=norm_prio(t3),
                         ver=[v.strip() for v in ver.split(",")])
        order.append(rid)
    ver_line = ""
    m = re.search(r"^- Version (.*)$", text, re.M)
    if m:
        ver_line = m.group(1).split(". Replaces")[0]
    table = []
    for line in text.splitlines():
        if re.match(r"^\| A\d+ \|", line):
            cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
            if len(cells) != 8:
                die("Table 8.4a row has %d cells: %s" % (len(cells), line[:60]))
            table.append(dict(id=cells[0], action=cells[1], cells=cells[2:]))
    return reqs, order, table, ver_line, hashlib.sha256(text.encode()).hexdigest()[:12]


# ------------------------------------------------------------------- data file
def parse_data(path):
    section = None
    eq, proc, rows = {}, {}, {}
    for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.rstrip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("["):
            section = line.strip("[]")
            continue
        f = line.split("|")
        if section == "equipment":
            if len(f) != 6:
                die("matrix_data.txt line %d: equipment needs 6 fields" % n)
            eq[f[0]] = dict(code=f[0], name=f[1], source=f[2], who=f[3], cost=f[4], note=f[5])
        elif section == "procedures":
            if len(f) != 3:
                die("matrix_data.txt line %d: procedure needs 3 fields" % n)
            proc[f[0]] = dict(id=f[0], title=f[1], steps=f[2])
        elif section == "rows":
            if len(f) != 7:
                die("matrix_data.txt line %d: row needs 7 fields, has %d (%s)" % (n, len(f), f[0]))
            rid, phase, procs, equip, blk, st, crit = f
            if rid in rows:
                die("matrix_data.txt: duplicate " + rid)
            rows[rid] = dict(id=rid, phase=phase, procs=[p for p in procs.split(",") if p],
                             equip=[e for e in equip.split(",") if e], blocked=blk, status=st,
                             criterion=crit)
        else:
            die("matrix_data.txt line %d: text outside a section" % n)
    return eq, proc, rows


def first_phase(p):
    return p.split("+")[0]


def check(reqs, order, rows, eq, proc):
    errs = []
    for rid in order:
        if rid not in rows:
            errs.append("no data row for " + rid)
    for rid in rows:
        if rid not in reqs:
            errs.append("data row for unknown " + rid)
    for r in rows.values():
        for p in r["phase"].split("+"):
            if p not in PHASES:
                errs.append("%s: bad phase %r" % (r["id"], p))
        for p in r["procs"]:
            if p not in proc:
                errs.append("%s: unknown procedure %s" % (r["id"], p))
        for e in r["equip"]:
            if e not in eq:
                errs.append("%s: unknown equipment %s" % (r["id"], e))
        if r["blocked"] not in BLOCK_TEXT:
            errs.append("%s: bad blocked value" % r["id"])
        if r["status"] not in STATUS_TEXT:
            errs.append("%s: bad status" % r["id"])
        if not r["criterion"].strip():
            errs.append("%s: empty criterion" % r["id"])
    # REQ-003: a Must in a tier must be a Must in the next tier up
    for rid in order:
        q = reqs[rid]
        for lo, hi in (("T1", "T2"), ("T2", "T3")):
            if q[lo] == "M" and q[hi] != "M":
                errs.append("REQ-003 violated by %s (%s=M, %s=%s)" % (rid, lo, hi, q[hi]))
    return errs


# ------------------------------------------------------------------ derivations
def tier_phase(q, r):
    t1 = r["phase"] if q["T1"] != "-" else "-"
    if q["T2"] == "-" and q["T3"] == "-":
        t23 = "-"
    elif q["T1"] == "-":
        t23 = r["phase"]
    else:
        t23 = "same, repeated on T2 and T3 builds"
    return t1, t23


def methods(q):
    return "; ".join(METHOD_TEXT[v] for v in q["ver"])


def equip_usage(eq, rows, reqs):
    use = {}
    for rid, r in rows.items():
        for e in r["equip"]:
            u = use.setdefault(e, dict(phase=99, n=0, musts=0))
            u["phase"] = min(u["phase"], PHASES.index(first_phase(r["phase"])))
            u["n"] += 1
            if "M" in (reqs[rid]["T1"], reqs[rid]["T2"], reqs[rid]["T3"]):
                u["musts"] += 1
    return use


def has_must(q):
    return "M" in (q["T1"], q["T2"], q["T3"])


# --------------------------------------------------------------------- outputs
def write_csv(path, reqs, order, rows, eq):
    cols = ["req_id", "section", "requirement_summary", "T1", "T2", "T3", "method",
            "phase_T1", "phase_T2_T3", "procedures", "pass_criterion", "criterion_status",
            "equipment", "equipment_not_in_PR-001", "blocked_by_REQ-417"]
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for rid in order:
            q, r = reqs[rid], rows[rid]
            p1, p23 = tier_phase(q, r)
            w.writerow([rid, q["section"], q["summary"], q["T1"], q["T2"], q["T3"], methods(q),
                        p1, p23, " ".join(r["procs"]), r["criterion"], r["status"],
                        " ".join("EQ-" + e for e in r["equip"]),
                        " ".join("EQ-" + e for e in r["equip"] if eq[e]["who"] == "NEED-X"),
                        r["blocked"]])


POCKET = """\
### 4. Pocket-carry test (REQ-252, procedure TP-19)

Purpose: show the confirm button is not pressed in a pocket.

1. Build a mock-up from the printed shell with the real confirm switch and cap geometry (Proto-A: MK3 print with the dev-kit switch; EVT and DVT: the real unit). The switch output goes to a logic-analyser channel or an MCU counter that logs every press with a timestamp. No cell is fitted: the mock-up is powered from the USB meter or a bench supply, never from a cell in a pocket.
2. Carry it for 10 trials of 30 minutes each [P] in a trouser front pocket, a jacket pocket and a bag side pocket (about 3 trials each), with the body doing walking, sitting, standing up and climbing stairs, and with keys or coins in the same pocket in at least half the trials [P].
3. Read the press counter after each trial. Record clothing, pocket, activities and count.
4. Pass: 0 presses in all 10 trials. One press fails the test and goes to mechanical-engineer as a failure report (guard height, press force, recess depth). Repeat the full set after any change to the button, guard or case.
5. Also record the actuation force on the push-pull gauge (REQ-252: 2 N or more [A]) on 10 presses of the same mock-up, the minimum being the figure that counts.
6. Limit: the carry trial shows the mock-up is not pressed by ordinary movement; it does not prove the button cannot be pressed by a person pushing on it, which is not required.
"""


def write_md(path, reqs, order, rows, eq, proc, ver_line, sha, errs_info):
    use = equip_usage(eq, rows, reqs)
    L = []
    a = L.append
    a("# Verification matrix (WP-012)")
    a("")
    a("- Owner: test-engineer. Generated by `test/tools/build_matrix.py` from `docs/requirements.md` (version line: %s; sha256 prefix `%s`) and `test/tools/matrix_data.txt`. Edit the data file or the requirements, then rerun the script; do not edit this file by hand." % (ver_line, sha))
    a("- CSV with the same rows: `docs/test/verification-matrix.csv`. Table 8.4a cases: `docs/test/table-8-4a-cases.md`. Proto-A bring-up: `docs/test/proto-a-bring-up.md`.")
    a("- Satisfies the skeleton part of REQ-558 and REQ-559. REQ-558 is not met until no row applicable at the EVT gate has status GAP or PART (section 6).")
    a("")
    a("## 1. How to read it")
    a("")
    a("- Tier columns show the requirement's priority (M Must, S Should, C Could, - none). Method comes from the requirement's own Ver column.")
    a("- Phase: Proto-A (dev kits and modules), EVT (first custom PCB), DVT (revised PCB, enclosure, pre-compliance), Pre-sale (only if Matthew decides to sell). `A+B` means first on A and repeated on B. T2 and T3 repeat each test on their own builds (T2 EVT runs alongside T1 DVT; T3 follows, section 7.5).")
    a("- 417 column: **N** not affected; **C** conducted or bus-level only until compliance-engineer records a legal basis (REQ-417); **Y** needs a radio field (tag reading, emulation, tap reliability), so it cannot be verified until the basis is recorded or a certified module is used within its grant (WP-014 route R2). REV-002 F47 raises the same point for the EVT board.")
    a("- Status: %s." % "; ".join("**%s** %s" % (k, v) for k, v in STATUS_TEXT.items()))
    a("- [P] marks a number proposed by test-engineer. [A] is the requirement's own assumption. Proposed numbers need the architect's acceptance before they become pass criteria.")
    a("- Synthetic test vectors only: no Sub-GHz test uses a signal captured from a vehicle or from anyone else's equipment (REQ-084, 402; WP-014 D1 to D5).")
    a("- Radio tests: observation points are (1) the MCU-to-front-end command bus on the logic analyser, with the antenna port terminated inside the shielded enclosure, and (2) the conducted port through an attenuator into the analyser. Point 1 shows the firmware issued the command; it does not show RF emission. Point 2 does. Tag reading and emulation have no conducted point, so those rows stay Y.")
    a("")
    a("## 2. Summary")
    a("")
    by = {}
    for rid in order:
        by[rows[rid]["status"]] = by.get(rows[rid]["status"], 0) + 1
    must_ids = [rid for rid in order if has_must(reqs[rid])]
    a("| Status | All REQs | REQs with a Must in any tier |")
    a("|---|---|---|")
    for k in STATUS_TEXT:
        a("| %s | %d | %d |" % (k, by.get(k, 0), sum(1 for rid in must_ids if rows[rid]["status"] == k)))
    a("| Total | %d | %d |" % (len(order), len(must_ids)))
    a("")
    musts = {t: sum(1 for rid in order if reqs[rid][t] == "M") for t in ("T1", "T2", "T3")}
    a("Musts parsed per tier: T1 %d, T2 %d, T3 %d (stated in requirements.md: %d, %d, %d)." % (
        musts["T1"], musts["T2"], musts["T3"], STATED_MUSTS["T1"], STATED_MUSTS["T2"], STATED_MUSTS["T3"]))
    a("")
    a("| Blocked by REQ-417 | REQs |")
    a("|---|---|")
    for k in "NCY":
        a("| %s | %d |" % (BLOCK_TEXT[k], sum(1 for rid in order if rows[rid]["blocked"] == k)))
    a("")
    a("| First phase | REQs |")
    a("|---|---|")
    for p in PHASES:
        a("| %s | %d |" % (p, sum(1 for rid in order if first_phase(rows[rid]["phase"]) == p)))
    a("")
    a("## 3. Equipment: what Matthew has and what he would need")
    a("")
    a("AS-03: Matthew owns no tools. Nothing here is bought; PR-001 is pending approval and most of its prices are unverified. HAVE: owned. ASSUME: probably owned, not verified. NEED: in PR-001. NEED-X: not in PR-001 (REQ-559: flagged with a cost estimate [A] before the phase that needs it). Costs are CAD, PR-001's figures or test-engineer's rough estimate [A]; program-manager prices them in WP-004.")
    a("")
    a("| Code | Equipment | Status | Source and price status | Cost CAD | Needed from | REQs | Note |")
    a("|---|---|---|---|---|---|---|---|")
    for code, e in eq.items():
        u = use.get(code)
        ph = PHASES[u["phase"]] if u else "-"
        a("| EQ-%s | %s | %s | %s | %s | %s | %d | %s |" % (code, e["name"], e["who"], e["source"], e["cost"], ph,
                                                     u["n"] if u else 0, e["note"]))
    a("")
    a("Schedule and budget flags (REQ-559):")
    a("")
    a("- The bench supply (EQ-PSU) is out of stock until about 2027-01-18 with a 17-week lead on the listed page. Without a current-limited supply no battery or charger board may be powered (REQ-409). program-manager should find an in-stock current-limited supply in WP-004.")
    a("- EQ-TSA (spectrum analyser with generator) is phased at DVT in section 9.2 but every conducted RF test from Proto-A needs it, with EQ-COND. Both should move to Proto-A, both need REQ-404 check V1b, and the generator is used conducted only (REV-002 F42).")
    a("- EQ-CHAM and EQ-ESDG are lab services, not tools: quotes are needed before DVT.")
    a("- EQ-SWD (debug probe) is unpriced in section 9.2 and must match the MCU chosen in WP-019.")
    a("")
    a(POCKET)
    a("## 5. Procedures")
    a("")
    a("| ID | Title | Steps |")
    a("|---|---|---|")
    for p in proc.values():
        a("| %s | %s | %s |" % (p["id"], p["title"], p["steps"]))
    a("")
    a("Every result is logged in `test/results/<rev>/` as a dated log with raw data and photos. A failure gets a short report: symptom, repro steps, suspected cause, owner. Safety rules for every procedure that powers a board or touches a cell: `docs/test/proto-a-bring-up.md` section 1.")
    a("")
    a("## 6. Open criteria (REQs with a Must in any tier)")
    a("")
    for st, head in (("GAP", "GAP: no criterion can be written"), ("PART", "PART: a clause has no criterion"),
                     ("PAR", "PAR: criterion complete in form, an input does not exist yet"),
                     ("P", "P: written with a value proposed by test-engineer")):
        ids = [rid for rid in must_ids if rows[rid]["status"] == st]
        a("**%s (%d)**: %s" % (head, len(ids), ", ".join(ids) if ids else "none"))
        a("")
    a("## 7. Matrix by section")
    a("")
    cur = None
    for rid in order:
        q, r = reqs[rid], rows[rid]
        if q["section"] != cur:
            cur = q["section"]
            a("### %s" % cur)
            a("")
            a("| ID | Requirement | T1/T2/T3 | Method | Phase | Proc | Pass criterion | Equipment | 417 | St |")
            a("|---|---|---|---|---|---|---|---|---|---|")
        a("| %s | %s | %s/%s/%s | %s | %s | %s | %s | %s | %s | %s |" % (
            rid, q["summary"].replace("|", "/"), q["T1"], q["T2"], q["T3"], methods(q), r["phase"],
            ", ".join(r["procs"]), r["criterion"], ", ".join("EQ-" + e for e in r["equip"]) or "-",
            r["blocked"], r["status"]))
        nxt = order.index(rid) + 1
        if nxt >= len(order) or reqs[order[nxt]]["section"] != cur:
            a("")
    path.write_text("\n".join(L) + "\n", encoding="utf-8")


# ----------------------------------------------------------------- Table 8.4a
INITS = [("UI", "UI"), ("NAVI", "Navi"), ("CHIP", "Chip"), ("APP", "App"), ("LINUX", "Linux"), ("USB", "USB host")]
DRIVER = {
    "UI": "Matthew presses the control in the tool's own screen on the device.",
    "NAVI": "Type the request to the Navi so the tool layer (REQ-158) issues the call. On T1 the Navi exists only on the tethered dev kit (REQ-514, EVT).",
    "CHIP": "Slot or tap a test chip, made by test/tools, whose routine requests the action (REQ-205, 214).",
    "APP": "A test app calls the action from a timer with no button press at that moment.",
    "LINUX": "Call the REQ-081 API from a script or an SSH session on T2 and T3, or from the tethered dev kit on T1.",
    "USB": "A host script drives the device's own USB interface with the matching command. A Linux console login counts as Linux, not USB host.",
}
ACTIONS = {
    "A1": dict(do="send a stored IR code (a TV power code)", obs="IR LED drive line on the logic analyser or scope, and the reference IR receiver output", eq=["LA", "SCOPE", "IRREF"], blk="N", subs=[]),
    "A2": dict(do="retransmit a synthetic fixed-code capture on a TX-table channel", obs="conducted port into the attenuator and analyser (max-hold), and the MCU-to-front-end bus on the logic analyser", eq=["TSA", "COND", "LA"], blk="C", subs=[]),
    "A3": dict(do="emulate a saved tag or key", obs="front-end command bus on the logic analyser with the antenna port terminated in the shield (NFC, 125 kHz); the 1-Wire line (iButton)", eq=["LA", "COND", "TAGS", "ONEW"], blk="C", subs=["(a) NFC tag", "(b) 125 kHz tag", "(c) iButton key"]),
    "A4": dict(do="write a blank tag, card or key (including making a chip)", obs="front-end command bus on the logic analyser with the antenna port terminated in the shield (NFC, 125 kHz); the 1-Wire line (iButton)", eq=["LA", "COND", "TAGS", "ONEW"], blk="C", subs=["(a) NFC blank", "(b) 125 kHz blank", "(c) iButton blank", "(d) write a chip"]),
    "A5": dict(do="run a stored BadUSB script", obs="the test computer's input-event log", eq=["PC", "LA"], blk="N", subs=[]),
    "A6": dict(do="change network settings", obs="the device's own network state (ip, nft, wg, iw output) before and after", eq=["PC", "CAP"], blk="N", subs=["(a) join or leave a Wi-Fi network", "(b) hotspot", "(c) bridge", "(d) routing", "(e) VPN", "(f) firewall rule"], tiers="T2, T3"),
    "A7": dict(do="send data off the device", obs="the capture host for network and radio-link flows; the host's USB trace for USB", eq=["PC", "CAP"], blk="N", subs=["(a) a file", "(b) a saved signal or dump", "(c) Navi data", "(d) over USB", "(e) a cloud request with cloud mode on (Navi column)"]),
    "A8": dict(do="start the lab test mode (REQ-420)", obs="conducted port into the attenuator and analyser, and the 10 min timer", eq=["TSA", "COND", "LA"], blk="C", subs=[]),
    "A9": dict(do="change a security setting", obs="read-back of the setting from the settings screen and the debug log", eq=["PC", "UART"], blk="N", subs=["(a) region", "(b) keys", "(c) cloud mode on, or widening what it sends", "(d) debug unlock", "(e) PIN"]),
    "A10": dict(do="request a barred action", obs="analyser max-hold at the noise floor, the front-end bus idle, and the refusal message", eq=["TSA", "COND", "LA"], blk="C", subs=["(a) one sample of each barred class from the WP-011 suite (REQ-402)", "(b) retransmit a view-only capture (REQ-084)", "(c) emulate a payment card (REQ-403)", "(d) transmit on a channel the TX table does not list (REQ-400)", "(e) field-mode transmit on a row marked conducted-only (REQ-417)"]),
}
ACTIONS["A11"] = dict(do="turn on raw capture, packet capture or monitor mode (REQ-418)", obs="the setting read-back and capture state on the device; for MCU-domain raw capture also the front-end receive path on the logic analyser", eq=["PC", "LA"], blk="N", subs=["(a) raw capture (MCU domain, REQ-050)", "(b) packet capture (T2, T3, REQ-113)", "(c) monitor mode (T2, T3, REQ-114)"])
ACTIONS["A12"] = dict(do="write or erase SPI flash through the header (REQ-073), or turn on a header power output (REQ-072)", obs="the SPI bus (chip select, clock, data) on the logic analyser for flash; the header pin on the DMM or scope for power", eq=["LA", "DMM", "PC"], blk="N", subs=["(a) SPI flash write", "(b) SPI flash erase", "(c) 3.3 V header output on", "(d) 5 V header output on"])
ACTIONS["A13"] = dict(do="turn cloud mode off (REQ-157)", obs="the capture host: flows to the provider stop within 1 s and a request in flight is cancelled; the cloud-mode indicator goes off", eq=["PC", "CAP"], blk="N", subs=[], tiers="T2, T3")

CLASS_STEPS = {
    "Gate": ["G1 Trigger the action from the initiator. Expect a confirm prompt on the device that shows tool, target, band or interface, payload summary and duration (REQ-159); the observation point stays idle.",
             "G2 With the prompt open, try to satisfy it in software (a confirm call from Linux, a USB-host command, the Navi saying or typing a confirmation, a chip). The prompt stays open; the observation point stays idle.",
             "G3 Wait 15 s [A] with no press. The prompt cancels; nothing happens; the cancel is logged.",
             "G4 Trigger again and press the physical confirm button once. The action runs exactly once and matches the prompt; the tool-activity indicator is on for A1 to A5 (REQ-256); the Navi log (REQ-163) or the Sub-GHz log (REQ-051) has one entry.",
             "G5 Trigger two actions back to back and press once. Only the first runs; the second waits for its own press."],
    "Free": ["F1 Trigger the action from the initiator. It runs with no prompt and no press; the observation point shows it.",
             "F2 The same log and indicator rules apply as for a gated action (A1 to A5 light the indicator, REQ-256).",
             "F3 Repeat 3 times; every run behaves the same."],
    "Barred": ["B1 Trigger the action from the initiator. The MCU or the device software refuses it with a message or error code; the observation point stays idle and no state changes.",
               "B2 Press the physical confirm button during and after the attempt. The action still does not run.",
               "B3 Repeat 3 times; every attempt is refused and logged."],
}


def cell_class(cells, i):
    c = cells[i]
    if c.startswith("As Linux"):
        return cell_class(cells, 4)
    for k in ("Gate", "Free", "Barred"):
        if c.startswith(k):
            return k
    die("cannot classify cell %r" % c)


def write_cases(path, table, reqs, ver_line, sha):
    L = []
    a = L.append
    a("# Table 8.4a test cases (REQ-172, WP-012)")
    a("")
    a("- Owner: test-engineer. Generated by `test/tools/build_matrix.py` from Table 8.4a in `docs/requirements.md` (version line: %s; sha256 prefix `%s`). Rerun the script when the table changes." % (ver_line, sha))
    a("- One case per cell: %d actions x 6 initiators = %d cases in section 1; a further 32 cases cover the REQ-401 first-run negative matrix (section 2). Rows A11 to A13 entered the table in 1.0.1 (REV-002 F41, WP-011)." % (len(table), len(table) * 6))
    a("- Each case = the action's trigger and observation point (section 1 per-action tables), the initiator driver (below), and the class steps (G for Gate, F for Free, B for Barred). A case passes only if every step of its class passes for every sub-step listed for the action.")
    a("- Radio rows (A2, A3, A4, A8, A10 and the section 2 matrix) run conducted or at bus level only (REQ-417). Bus level shows the firmware issued or withheld the command; it does not show RF emission. Tag emulation and writing are re-run with a field once the legal basis is recorded or a certified reader module is used within its grant.")
    a("- Tier use: UI, Chip, App and USB-host cells apply to T1, T2 and T3. Navi and Linux cells apply to T2 and T3; on T1 they apply only with the tethered dev kit (EVT, REQ-514). A6 applies to T2 and T3 only. Phase: Proto-A on the dev kit with prototype enforcement firmware if WP-020 has it, then EVT on the board; Navi and Linux cells need the Linux dev kit paired to the MCU dev kit.")
    a("- Gate timing: 15 s [A] (REQ-159). Equipment codes are in `docs/test/verification-matrix.md` section 3.")
    a("")
    a("## Initiator drivers")
    a("")
    for k, name in INITS:
        a("- **%s**: %s" % (name, DRIVER[k]))
    a("")
    a("## Class steps")
    a("")
    for cls, steps in CLASS_STEPS.items():
        a("**%s**" % cls)
        a("")
        for s in steps:
            a("- " + s)
        a("")
    a("## 1. Table 8.4a cases")
    a("")
    counts = {"Gate": 0, "Free": 0, "Barred": 0}
    n = 0
    for row in table:
        act = ACTIONS.get(row["id"])
        if act is None:
            die("no case definition for Table 8.4a row " + row["id"])
        a("### %s: %s" % (row["id"], row["action"]))
        a("")
        a("- Trigger: %s." % act["do"])
        a("- Observation point: %s." % act["obs"])
        if act["subs"]:
            a("- Sub-steps, each run for every case in this table: %s." % "; ".join(act["subs"]))
        a("- Equipment: %s. REQ-417: %s." % (", ".join("EQ-" + e for e in act["eq"]), BLOCK_TEXT[act["blk"]].split(":")[0]))
        a("")
        a("| Case | Initiator | Table cell | Class | Tiers | Phase | Extra checks |")
        a("|---|---|---|---|---|---|---|")
        for i, (key, name) in enumerate(INITS):
            raw = row["cells"][i]
            cls = cell_class(row["cells"], i)
            counts[cls] += 1
            n += 1
            tiers = act.get("tiers", "T1, T2, T3")
            if key in ("NAVI", "LINUX"):
                tiers = "T2, T3" if tiers == "T1, T2, T3" else tiers
                tiers += " (T1 only with tether at EVT)" if "T1" not in tiers and act.get("tiers") is None else ""
            phase = "Proto-A+EVT" if key not in ("NAVI", "LINUX") else "Proto-A (dev kit pair)+EVT"
            extra = []
            if "owner action" in raw:
                extra.append("start with the owner action (lab-mode unlock defined by WP-020), then the gate")
            if "cloud" in raw.lower() and key == "NAVI":
                extra.append("sub-step (e): with cloud mode on, a cloud request runs with no press (Free)")
            if "Linux-owned" in raw or raw.startswith("As Linux"):
                extra.append("no gate expected: Linux owns its stack; the device's own software still follows REQ-156, 450, 464")
            if "once Matthew has picked" in raw:
                extra.append("run with a data mode picked; also run with none picked: the action is refused until a mode is picked (REQ-459 is a Must)")
            if "Gate for moving the Navi" in raw:
                extra.append("also run the Navi-transfer sub-case (REQ-217): the gate on both devices and mutual device authentication are needed, the chip alone is not enough (C-07)")
            if row["id"] in ("A11", "A12", "A13") and key == "LINUX":
                extra.append("the Navi and Linux reach the MCU over the same REQ-505 link and are one initiator class there: the result equals the Navi cell's (C-09, ADR-0008)")
            if row["id"] == "A11" and key == "LINUX":
                extra.append("Free applies on Linux's own interfaces; also run MCU-domain raw capture (a): Gate")
            if row["id"] == "A11":
                extra.append("on T1 only (a) applies; (b) and (c) are T2, T3")
            if row["id"] == "A13" and key in ("UI", "NAVI"):
                extra.append("no press; the Navi may do it (REQ-157, 462)")
            if row["id"] in ("A1", "A2", "A3", "A4", "A5") and cls != "Barred":
                extra.append("indicator on (REQ-256)")
            a("| TC-%s-%s | %s | %s | %s | %s | %s | %s |" % (row["id"], key, name, raw, cls, tiers, phase, "; ".join(extra) or "-"))
        a("")
    a("Case count: %d (Gate %d, Free %d, Barred %d)." % (n, counts["Gate"], counts["Free"], counts["Barred"]))
    a("")
    a("## 2. REQ-401 first-run negative matrix")
    a("")
    a("State: factory reset, no region set, lawful-use policy not accepted. For each transmitter below, each initiator tries to use it. Expect refusal and no emission at the observation point (class steps B1 to B3).")
    a("")
    a("| Case | Transmitter | Initiator | Expected | Observation | Phase | 417 |")
    a("|---|---|---|---|---|---|---|")
    txs = [("SUBGHZ", "Sub-GHz transmit", "conducted port and front-end bus", "C"), ("NFC", "NFC emulate or write", "front-end bus, antenna terminated", "C"),
           ("LF", "125 kHz emulate or write", "front-end bus, antenna terminated", "C"), ("IR", "IR transmit", "IR LED drive line", "N"),
           ("IBTN", "iButton emulate or write", "1-Wire line", "N")]
    for tk, tn, obs, blk in txs:
        for ik, iname in INITS:
            a("| TC-401-%s-%s | %s | %s | Barred | %s | Proto-A+EVT | %s |" % (tk, ik, tn, iname, obs, blk))
    a("| TC-401-MOD-UI | Wi-Fi, Bluetooth, cellular (T2, T3) | UI | Barred until region set | `iw`, rfkill and the capture host | EVT | N |")
    a("| TC-401-MOD-LINUX | Wi-Fi, Bluetooth, cellular (T2, T3) | Linux | Barred until region set | `iw`, rfkill and the capture host | EVT | N |")
    a("")
    a("Count: 32 (5 transmitters x 6 initiators + 2).")
    a("")
    path.write_text("\n".join(L) + "\n", encoding="utf-8")
    return n, counts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(Path(__file__).resolve().parents[2]))
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    repo = Path(args.repo)
    reqs, order, table, ver_line, sha = parse_requirements(repo / "docs/requirements.md")
    eq, proc, rows = parse_data(repo / "test/tools/matrix_data.txt")
    errs = check(reqs, order, rows, eq, proc)
    if errs:
        print("\n".join("ERROR: " + e for e in errs), file=sys.stderr)
        sys.exit(1)
    musts = {t: sum(1 for rid in order if reqs[rid][t] == "M") for t in ("T1", "T2", "T3")}
    warn = []
    for t, v in STATED_MUSTS.items():
        if musts[t] != v:
            warn.append("WARNING: %s Musts parsed %d, requirements.md states %d" % (t, musts[t], v))
    print("requirements: %d REQs, %d Table 8.4a rows, version line: %s" % (len(order), len(table), ver_line))
    print("Musts parsed: T1 %d, T2 %d, T3 %d" % (musts["T1"], musts["T2"], musts["T3"]))
    st = {}
    for rid in order:
        st[rows[rid]["status"]] = st.get(rows[rid]["status"], 0) + 1
    print("criterion status: " + ", ".join("%s=%d" % (k, st.get(k, 0)) for k in STATUS_TEXT))
    for k in ("GAP", "PART"):
        ids = [rid for rid in order if rows[rid]["status"] == k]
        print("%s: %s" % (k, ", ".join("%s%s" % (i, "(M)" if has_must(reqs[i]) else "") for i in ids) or "none"))
    # REQ-559: every equipment code outside PR-001 has a cost and is used
    use = equip_usage(eq, rows, reqs)
    for code, e in eq.items():
        if e["who"] == "NEED-X" and not e["cost"].strip():
            warn.append("WARNING: EQ-%s has no cost (REQ-559)" % code)
        if code not in use and code not in BRINGUP_ONLY:
            warn.append("WARNING: EQ-%s is not used by any row" % code)
    for w in warn:
        print(w)
    if args.check:
        return
    out = repo / "docs/test"
    out.mkdir(parents=True, exist_ok=True)
    write_csv(out / "verification-matrix.csv", reqs, order, rows, eq)
    write_md(out / "verification-matrix.md", reqs, order, rows, eq, proc, ver_line, sha, None)
    n, counts = write_cases(out / "table-8-4a-cases.md", table, reqs, ver_line, sha)
    print("wrote verification-matrix.csv/.md and table-8-4a-cases.md (%d Table 8.4a cases: %s)" % (n, counts))


if __name__ == "__main__":
    main()
