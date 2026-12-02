#!/usr/bin/env python3
"""Log a device debug UART and summarise REQ-554 PASS/FAIL lines.

Owner: test-engineer (WP-012). Standard library only; pyserial is imported only for --port.

Examples
    python3 -I test/tools/uart_log.py --port /dev/ttyUSB0 --baud 115200 --duration 30 \
        --rev protoA-r0 --board mcu-devkit --expect display buttons sdcard
    python3 -I test/tools/uart_log.py --input saved.log --rev protoA-r0 --board mcu-devkit

Accepted result lines (case-sensitive PASS and FAIL), for example:
    display: PASS          [boot] sdcard ... FAIL          PASS buttons          FAIL - imu
The exact firmware format is not fixed yet (WP-020); adjust RESULT_PATTERNS when it is.

Writes, under test/results/<rev>/ (relative to the repo root, or --out):
    <date>-<board>-uart.log        every line with a host timestamp
    <date>-<board>-uart-summary.md PASS/FAIL table
Exit code: 0 all expected subsystems PASS and none FAIL; 1 any FAIL or missing expected; 2 no data.
"""
import argparse
import datetime as dt
import re
import sys
import time
from pathlib import Path

RESULT_PATTERNS = [
    re.compile(r"^(?:\[[^\]]*\]\s*)?(?P<name>[A-Za-z0-9_./ \-]+?)\s*(?::|=|\.\.\.|-)\s*(?P<res>PASS|FAIL)\b"),
    re.compile(r"^(?:\[[^\]]*\]\s*)?(?P<res>PASS|FAIL)\b\s*[:\-]?\s*(?P<name>[A-Za-z0-9_./ \-]+)"),
]


def parse_line(line):
    for pat in RESULT_PATTERNS:
        m = pat.search(line.strip())
        if m:
            return m.group("name").strip().lower(), m.group("res")
    return None


def read_lines(args):
    if args.input:
        with open(args.input, encoding="utf-8", errors="replace") as fh:
            for ln in fh:
                yield ln.rstrip("\r\n")
        return
    try:
        import serial  # pyserial, only needed here
    except ImportError:
        sys.exit("pyserial is not installed (pip install pyserial) and no --input file was given")
    end = time.time() + args.duration
    with serial.Serial(args.port, args.baud, timeout=0.5) as port:
        buf = b""
        while time.time() < end:
            chunk = port.read(256)
            if not chunk:
                continue
            buf += chunk
            while b"\n" in buf:
                raw, buf = buf.split(b"\n", 1)
                yield raw.decode("utf-8", errors="replace").rstrip("\r")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--port")
    src.add_argument("--input")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--duration", type=float, default=30.0, help="seconds to read from --port")
    ap.add_argument("--rev", required=True, help="board revision folder name under test/results/")
    ap.add_argument("--board", required=True)
    ap.add_argument("--expect", nargs="*", default=[], help="subsystem names that must report PASS")
    ap.add_argument("--out", default=str(Path(__file__).resolve().parents[1] / "results"))
    args = ap.parse_args()

    folder = Path(args.out) / args.rev
    folder.mkdir(parents=True, exist_ok=True)
    stamp = dt.date.today().isoformat()
    log_path = folder / ("%s-%s-uart.log" % (stamp, args.board))
    results = {}
    n = 0
    with log_path.open("w", encoding="utf-8") as log:
        for line in read_lines(args):
            n += 1
            log.write("%s %s\n" % (dt.datetime.now().isoformat(timespec="milliseconds"), line))
            r = parse_line(line)
            if r:
                results[r[0]] = r[1]  # the last report for a subsystem wins
    missing = [e.lower() for e in args.expect if results.get(e.lower()) != "PASS"]
    fails = [k for k, v in results.items() if v == "FAIL"]
    summ = folder / ("%s-%s-uart-summary.md" % (stamp, args.board))
    with summ.open("w", encoding="utf-8") as fh:
        fh.write("# UART summary: %s, %s, %s\n\n" % (args.board, args.rev, stamp))
        fh.write("Lines read: %d. Log: `%s`.\n\n| Subsystem | Result |\n|---|---|\n" % (n, log_path.name))
        for k in sorted(results):
            fh.write("| %s | %s |\n" % (k, results[k]))
        if missing:
            fh.write("\nExpected but not PASS: %s\n" % ", ".join(missing))
    print("lines=%d pass=%d fail=%d missing_expected=%d -> %s" % (
        n, sum(1 for v in results.values() if v == "PASS"), len(fails), len(missing), summ))
    if n == 0:
        sys.exit(2)
    sys.exit(1 if (fails or missing) else 0)


if __name__ == "__main__":
    main()
