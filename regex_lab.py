#!/usr/bin/env python3
"""Python Regex Studio CLI — Programmer Mortada / المبرمج مرتضى.

Real regex work with the standard library only:
  find / extract matches (with groups) from text or a file,
  substitute with re.sub syntax, validate values with fullmatch,
  run should/shouldn't-match test cases, and benchmark a pattern.

Examples:
  python3 regex_lab.py --pattern '[\\w.]+@[\\w-]+\\.[a-z]{2,}' --file notes.txt
  python3 regex_lab.py --pattern '(?P<user>[\\w.]+)@(?P<host>[\\w.]+)' --text 'a@b.com' --json out.json
  python3 regex_lab.py --pattern '\\d+' --text 'a1 b22' --replace '<\\g<0>>'
  python3 regex_lab.py --pattern '07[3-9]\\d{8}' --validate 07701234567
  python3 regex_lab.py --pattern '\\d{4}-\\d{2}-\\d{2}' --should 2026-12-17 --shouldnt 17-12-2026
  python3 regex_lab.py --sample

Exit codes: 0 = ok / all checks passed, 1 = a validation or test failed,
2 = usage or pattern error.
"""
import argparse
import csv
import io
import json
import re
import sys
import time

FLAG_MAP = {
    "i": re.IGNORECASE,
    "m": re.MULTILINE,
    "s": re.DOTALL,
    "x": re.VERBOSE,
    "u": re.UNICODE,
    "a": re.ASCII,
}


def compile_pattern(pattern, flags):
    value = 0
    for ch in flags or "":
        if ch not in FLAG_MAP:
            raise ValueError(f"unknown flag: {ch!r} (use i, m, s, x, u, a)")
        value |= FLAG_MAP[ch]
    return re.compile(pattern, value)


def read_input(args):
    if args.file:
        with open(args.file, encoding="utf-8", errors="replace") as fh:
            return fh.read()
    if args.text is not None:
        return args.text
    if not sys.stdin.isatty():
        return sys.stdin.read()
    return ""


def find_matches(rx, text):
    return [
        {
            "match": m.group(0),
            "index": m.start(),
            "span": list(m.span()),
            "groups": list(m.groups()),
            "named": m.groupdict(),
        }
        for m in rx.finditer(text)
    ]


def main(argv=None):
    ap = argparse.ArgumentParser(description="Python Regex Studio CLI — Programmer Mortada")
    ap.add_argument("--pattern", help="Python regex pattern")
    ap.add_argument("--flags", default="", help="flags from i,m,s,x,u,a (e.g. im)")
    ap.add_argument("--text", help="text to search")
    ap.add_argument("--file", help="UTF-8 file to search")
    ap.add_argument("--replace", help="replacement (Python syntax: \\1, \\g<name>)")
    ap.add_argument("--validate", action="append", default=[], metavar="VALUE",
                    help="fullmatch-validate a value (repeatable)")
    ap.add_argument("--should", action="append", default=[], metavar="VALUE",
                    help="value that must fullmatch (repeatable)")
    ap.add_argument("--shouldnt", action="append", default=[], metavar="VALUE",
                    help="value that must NOT fullmatch (repeatable)")
    ap.add_argument("--json", metavar="PATH", help="write matches as JSON to PATH")
    ap.add_argument("--csv", metavar="PATH", help="write matches as CSV to PATH")
    ap.add_argument("--benchmark", type=int, default=0, metavar="N",
                    help="run the search N times and report median ms")
    ap.add_argument("--sample", action="store_true", help="run a built-in real sample")
    args = ap.parse_args(argv)

    if args.benchmark < 0:
        ap.error("--benchmark must be >= 0")
    if args.sample:
        if args.pattern or args.text:
            print("Note: --sample overrides --pattern/--text", file=sys.stderr)
        args.pattern = r"(?P<user>[\w.]+)@(?P<domain>[\w-]+)\.(?P<tld>[a-z]{2,})"
        args.text = "Contact mortada.dev@gmail.com or support@company.iq — not-an-email@"
        print("Sample pattern:", args.pattern)
        print("Sample text:  ", args.text)

    if args.pattern is None:
        ap.error("--pattern is required (or use --sample)")

    try:
        rx = compile_pattern(args.pattern, args.flags)
    except (re.error, ValueError) as exc:
        print(f"Pattern error: {exc}", file=sys.stderr)
        return 2

    exit_code = 0

    for value in args.validate:
        ok = rx.fullmatch(value) is not None
        print(f"{'✅' if ok else '✕'} fullmatch {value!r}: {ok}")
        if not ok:
            exit_code = 1

    for value in args.should:
        ok = rx.fullmatch(value) is not None
        print(f"{'✅' if ok else '✕'} should match {value!r}")
        if not ok:
            exit_code = 1
    for value in args.shouldnt:
        ok = rx.fullmatch(value) is None
        print(f"{'✅' if ok else '✕'} should not match {value!r}")
        if not ok:
            exit_code = 1

    needs_text = not (args.validate or args.should or args.shouldnt) or args.replace is not None \
        or args.text is not None or args.file or args.benchmark \
        or ((args.json or args.csv) and (args.text is not None or args.file or args.sample))
    if needs_text:
        try:
            text = read_input(args)
        except OSError as exc:
            print(f"Read error: {exc}", file=sys.stderr)
            return 2

        started = time.perf_counter()
        matches = find_matches(rx, text)
        elapsed_ms = (time.perf_counter() - started) * 1000
        covered = sum(len(m["match"]) for m in matches)
        coverage = (covered / len(text) * 100) if text else 0.0
        print(f"Matches: {len(matches)} | coverage: {coverage:.1f}% | "
              f"groups: {rx.groups} | time: {elapsed_ms:.2f} ms")
        for i, m in enumerate(matches[:50], 1):
            extra = f" groups={m['groups']}" if m["groups"] else ""
            named = f" named={m['named']}" if m["named"] else ""
            print(f"  #{i} @{m['index']} {m['match']!r}{extra}{named}")
        if len(matches) > 50:
            print(f"  … and {len(matches) - 50} more (use --json/--csv for all)")

        if args.replace is not None:
            try:
                result, count = rx.subn(args.replace, text)
            except (re.error, IndexError) as exc:
                print(f"Replacement error: {exc}", file=sys.stderr)
                return 2
            print(f"Substitutions: {count}")
            print("--- result ---")
            print(result)

        if args.json:
            try:
                with open(args.json, "w", encoding="utf-8") as fh:
                    json.dump(matches, fh, ensure_ascii=False, indent=2)
            except OSError as exc:
                print(f"Write error: {exc}", file=sys.stderr)
                return 2
            print(f"Wrote {len(matches)} matches to {args.json}")

        if args.csv:
            group_names = [None] * rx.groups
            for name, idx in rx.groupindex.items():
                group_names[idx - 1] = name
            header = ["index", "match"] + [
                f"(?P<{n}>)" if n else f"group{i + 1}" for i, n in enumerate(group_names)
            ]
            buf = io.StringIO()
            writer = csv.writer(buf)
            writer.writerow(header)
            def safe(v):
                v = "" if v is None else str(v)
                return "'" + v if v[:1] in ("=", "+", "-", "@", "\t", "\r") else v
            for m in matches:
                writer.writerow([m["index"], safe(m["match"])] + [safe(g) for g in m["groups"]])
            try:
                with open(args.csv, "w", encoding="utf-8-sig", newline="") as fh:
                    fh.write(buf.getvalue())
            except OSError as exc:
                print(f"Write error: {exc}", file=sys.stderr)
                return 2
            print(f"Wrote {len(matches)} matches to {args.csv}")

        if args.benchmark > 0:
            times = []
            for _ in range(args.benchmark):
                t0 = time.perf_counter()
                list(rx.finditer(text))
                times.append((time.perf_counter() - t0) * 1000)
            times.sort()
            median = times[len(times) // 2]
            print(f"Benchmark ×{args.benchmark}: median {median:.2f} ms, "
                  f"min {times[0]:.2f} ms, max {times[-1]:.2f} ms")

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
