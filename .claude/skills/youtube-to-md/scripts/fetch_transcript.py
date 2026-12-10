#!/usr/bin/env python3
"""Fetch a YouTube video's metadata + transcript and print a raw, timestamped dump.

Usage: python3 fetch_transcript.py <youtube-url> [--lang LANG] [--out FILE]

Needs `uvx` (uv) on PATH; yt-dlp is run through it, nothing is installed globally.
The output is raw material for writing a note, not the final note.
"""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

PREFERRED = ["vi", "en", "ko"]  # tie-breakers when the video's own language is unknown


def yt_dlp(*args: str) -> subprocess.CompletedProcess:
    cmd = ["uvx", "yt-dlp", "--no-warnings", *args]
    return subprocess.run(cmd, capture_output=True, text=True)


def pick_track(info: dict, want: str | None) -> tuple[str, str] | None:
    """Return (lang_key, kind) where kind is 'manual' or 'auto'."""
    manual = info.get("subtitles") or {}
    manual = {k: v for k, v in manual.items() if k != "live_chat"}
    auto = info.get("automatic_captions") or {}
    orig = info.get("language")

    def match(keys, lang):
        if not lang:
            return None
        for k in keys:
            if k == lang or k.split("-")[0] == lang.split("-")[0]:
                return k
        return None

    if want:
        for keys, kind in ((manual, "manual"), (auto, "auto")):
            k = match(keys, want)
            if k:
                return k, kind
        return None

    # 1. human subtitles in the video's own language, 2. any human subtitles,
    # 3. auto captions of the original audio, 4. auto captions in a preferred language.
    k = match(manual, orig)
    if k:
        return k, "manual"
    for lang in PREFERRED:
        k = match(manual, lang)
        if k:
            return k, "manual"
    if manual:
        return next(iter(manual)), "manual"
    origs = [k for k in auto if k.endswith("-orig")]
    if origs:
        return origs[0], "auto"
    for lang in [orig, *PREFERRED]:
        if lang and lang in auto:
            return lang, "auto"
    return None


def ts(ms: int) -> str:
    s = ms // 1000
    h, m, s = s // 3600, s % 3600 // 60, s % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def parse_json3(path: Path) -> list[tuple[int, int, str]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    out = []
    for ev in data.get("events", []):
        segs = ev.get("segs")
        if not segs:
            continue
        text = "".join(s.get("utf8", "") for s in segs).replace("\n", " ").strip()
        if text:
            start = ev.get("tStartMs", 0)
            out.append((start, start + ev.get("dDurationMs", 0), " ".join(text.split())))
    return out


def paragraphs(cues, chapters, max_span_ms=60_000, min_span_ms=20_000, gap_ms=1_500):
    """Group cues into paragraphs; break at a chapter start, past max span,
    or at a pause once the paragraph is at least min span long."""
    starts = sorted(int(c["start_time"] * 1000) for c in chapters or [])
    paras, cur, cur_start, last_end = [], [], None, None
    for t, end, text in cues:
        crosses_chapter = cur_start is not None and any(cur_start < s <= t for s in starts)
        span = t - cur_start if cur_start is not None else 0
        pause = last_end is not None and t - last_end > gap_ms
        if cur and (crosses_chapter or span > max_span_ms or (pause and span > min_span_ms)):
            paras.append((cur_start, " ".join(cur)))
            cur, cur_start = [], None
        if cur_start is None:
            cur_start = t
        cur.append(text)
        last_end = max(end, last_end or 0)
    if cur:
        paras.append((cur_start, " ".join(cur)))
    return paras


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--lang", help="subtitle language to use, e.g. en, vi, ko")
    ap.add_argument("--out", help="write the dump here instead of stdout")
    a = ap.parse_args()

    r = yt_dlp("-J", "--skip-download", "--no-playlist", a.url)
    if r.returncode != 0:
        sys.exit(f"yt-dlp could not read the video:\n{r.stderr.strip()}")
    info = json.loads(r.stdout)

    track = pick_track(info, a.lang)
    cues = []
    if track:
        lang, kind = track
        with tempfile.TemporaryDirectory() as d:
            flag = "--write-subs" if kind == "manual" else "--write-auto-subs"
            r = yt_dlp("--skip-download", "--no-playlist", flag, "--sub-langs", lang,
                       "--sub-format", "json3", "-o", f"{d}/sub", a.url)
            files = list(Path(d).glob("*.json3"))
            if files:
                cues = parse_json3(files[0])
            else:
                print(f"WARNING: subtitle download failed: {r.stderr.strip()}", file=sys.stderr)

    chapters = info.get("chapters") or []
    vid = info.get("id")
    lines = [
        "# RAW TRANSCRIPT DUMP",
        f"title: {info.get('title')}",
        f"url: https://www.youtube.com/watch?v={vid}",
        f"id: {vid}",
        f"channel: {info.get('channel') or info.get('uploader')}",
        f"upload_date: {info.get('upload_date')}",
        f"duration: {ts(int((info.get('duration') or 0) * 1000))}",
        f"video_language: {info.get('language')}",
        f"transcript_track: {f'{track[0]} ({track[1]})' if track else 'NONE'}",
        "",
        "## description",
        (info.get("description") or "").strip(),
        "",
        "## chapters",
        *[f"[{ts(int(c['start_time'] * 1000))}] {c.get('title')}" for c in chapters],
        "",
        "## transcript",
    ]
    if not cues:
        lines.append("(no transcript available for this video)")
    for start, text in paragraphs(cues, chapters):
        lines.append(f"[{ts(start)}|{start // 1000}s] {text}")
    dump = "\n".join(lines) + "\n"

    if a.out:
        Path(a.out).write_text(dump, encoding="utf-8")
        print(f"wrote {a.out} ({len(cues)} cues, track={track})")
    else:
        sys.stdout.write(dump)


if __name__ == "__main__":
    main()
