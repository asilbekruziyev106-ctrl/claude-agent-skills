#!/usr/bin/env python3
"""Validate a YouTube Launch Kit pack (JSON) against YouTube's real upload limits.

Usage:
    python validate_pack.py pack.json            # human-readable report
    python validate_pack.py pack.json --json     # machine-readable report

Standard library only. Reads one JSON file, writes nothing.
Exit code: 0 = READY, 1 = has errors, 2 = bad input.
"""
import json
import re
import sys

TITLE_MAX = 100
TITLE_SEARCH_VISIBLE = 70
DESC_MAX = 5000
DESC_FOLD = 150
TAGS_MAX = 500
HASHTAG_LIMIT = 60
CHAPTER_MIN_COUNT = 3
CHAPTER_MIN_SECONDS = 10
FORBIDDEN = ("<", ">")
TS_RE = re.compile(r"^(?:(\d{1,2}):)?(\d{1,2}):(\d{2})$")


def ts_to_seconds(ts):
    m = TS_RE.match(ts.strip())
    if not m:
        return None
    h, mnt, s = m.groups()
    if int(s) > 59 or (h is not None and int(mnt) > 59):
        return None
    return int(h or 0) * 3600 + int(mnt) * 60 + int(s)


def tags_length(tags):
    # YouTube counts commas between tags, and wraps tags containing spaces in quotes.
    total = 0
    for t in tags:
        total += len(t) + (2 if " " in t else 0)
    total += max(len(tags) - 1, 0)
    return total


def check(pack):
    errors, warnings, info = [], [], []

    titles = pack.get("titles") or []
    if not titles:
        errors.append("No titles given.")
    for i, t in enumerate(titles, 1):
        n = len(t)
        if n > TITLE_MAX:
            errors.append(f"Title {i} is {n} chars (max {TITLE_MAX}): {t!r}")
        elif n > TITLE_SEARCH_VISIBLE:
            warnings.append(f"Title {i} is {n} chars; search results may cut it after ~{TITLE_SEARCH_VISIBLE}.")
        if any(c in t for c in FORBIDDEN):
            errors.append(f"Title {i} contains < or >, which YouTube rejects.")
        if t.isupper() and len(t) > 10:
            warnings.append(f"Title {i} is all caps; it reads as spam.")

    desc = pack.get("description") or ""
    if not desc:
        errors.append("No description given.")
    if len(desc) > DESC_MAX:
        errors.append(f"Description is {len(desc)} chars (max {DESC_MAX}).")
    if any(c in desc for c in FORBIDDEN):
        errors.append("Description contains < or >, which YouTube rejects.")
    first = desc.strip().split("\n", 1)[0] if desc.strip() else ""
    if first and len(first) > DESC_FOLD:
        warnings.append(f"First description line is {len(first)} chars; only ~{DESC_FOLD} show above the fold.")
    info.append(f"Description length: {len(desc)}/{DESC_MAX}")

    duration = pack.get("video_duration")
    dur_s = ts_to_seconds(duration) if isinstance(duration, str) else None
    if duration and dur_s is None:
        errors.append(f"video_duration {duration!r} is not a valid timestamp (use M:SS or H:MM:SS).")

    chapters = pack.get("chapters") or []
    if chapters:
        secs = []
        for c in chapters:
            s = ts_to_seconds(str(c.get("time", "")))
            if s is None:
                errors.append(f"Chapter time {c.get('time')!r} is not a valid timestamp.")
                secs = None
                break
            if not str(c.get("label", "")).strip():
                errors.append(f"Chapter at {c.get('time')} has no label.")
            secs.append(s)
        if secs:
            if secs[0] != 0:
                errors.append("First chapter must start at 0:00, or YouTube ignores all chapters.")
            if len(secs) < CHAPTER_MIN_COUNT:
                errors.append(f"Only {len(secs)} chapters; YouTube needs at least {CHAPTER_MIN_COUNT}.")
            for a, b, c in zip(secs, secs[1:], chapters[1:]):
                if b <= a:
                    errors.append(f"Chapter {c.get('time')} is not after the one before it.")
                elif b - a < CHAPTER_MIN_SECONDS:
                    errors.append(f"Chapter before {c.get('time')} is {b - a}s long (min {CHAPTER_MIN_SECONDS}s).")
            if dur_s is not None:
                if secs[-1] >= dur_s:
                    errors.append("Last chapter starts after the video ends.")
                elif dur_s - secs[-1] < CHAPTER_MIN_SECONDS:
                    errors.append(f"Last chapter is {dur_s - secs[-1]}s long (min {CHAPTER_MIN_SECONDS}s).")
            else:
                warnings.append("No video_duration given, so the last chapter's length was not checked.")
            missing = [c["time"] for c in chapters if str(c.get("time")) not in desc]
            if missing:
                warnings.append(f"These chapter times are not in the description yet: {', '.join(missing)}")

    tags = pack.get("tags") or []
    tl = tags_length(tags)
    if tl > TAGS_MAX:
        errors.append(f"Tags total {tl} chars as YouTube counts them (max {TAGS_MAX}).")
    info.append(f"Tags length: {tl}/{TAGS_MAX}")
    lowered = [t.lower() for t in tags]
    dups = sorted({t for t in lowered if lowered.count(t) > 1})
    if dups:
        warnings.append(f"Duplicate tags: {', '.join(dups)}")

    hashtags = pack.get("hashtags") or []
    for h in hashtags:
        if not h.startswith("#") or " " in h:
            errors.append(f"Hashtag {h!r} must start with # and have no spaces.")
    in_desc = re.findall(r"#\w+", desc)
    if len(in_desc) > HASHTAG_LIMIT:
        errors.append(f"Description has {len(in_desc)} hashtags; over {HASHTAG_LIMIT} makes YouTube ignore all of them.")
    if len(hashtags) > 3:
        warnings.append("Only the first 3 hashtags show above the title.")

    for lang, tr in (pack.get("translations") or {}).items():
        tt = tr.get("title", "")
        td = tr.get("description", "")
        if not tt:
            errors.append(f"[{lang}] translation has no title.")
        if len(tt) > TITLE_MAX:
            errors.append(f"[{lang}] title is {len(tt)} chars (max {TITLE_MAX}).")
        if len(td) > DESC_MAX:
            errors.append(f"[{lang}] description is {len(td)} chars (max {DESC_MAX}).")
        if any(c in tt + td for c in FORBIDDEN):
            errors.append(f"[{lang}] contains < or >.")
        if chapters and td:
            lost = [c["time"] for c in chapters if str(c["time"]) not in td]
            if lost:
                errors.append(f"[{lang}] description is missing chapter times: {', '.join(lost)}")

    verdict = "READY" if not errors else "FIX FIRST"
    return {"verdict": verdict, "errors": errors, "warnings": warnings, "info": info}


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as f:
            pack = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"Cannot read pack: {e}")
        return 2
    report = check(pack)
    if "--json" in argv:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"Verdict: {report['verdict']}")
        for key, label in (("errors", "ERROR"), ("warnings", "WARNING"), ("info", "INFO")):
            for line in report[key]:
                print(f"  [{label}] {line}")
    return 0 if report["verdict"] == "READY" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
