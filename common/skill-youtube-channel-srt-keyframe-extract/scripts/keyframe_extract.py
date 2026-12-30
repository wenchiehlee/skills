#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
keyframe_extract.py — Analyze a FIN.srt transcript for moments that likely show a
chart/diagram/on-screen data (LLM semantic pass), then grab a JPEG video frame at
each timestamp.

Requires `yt-dlp` and `ffmpeg` on PATH, plus the shared `llm` package (sibling repo
`../llm`, editable-installed) for the LLM call — see that repo's README for its
provider fallback chain (codex -> gemini -> mlx) and env vars.

Usage (CLI):
    python scripts/keyframe_extract.py extract some-channel_dQw4w9WgXcQ \
        --srt data/some-channel/some-channel_dQw4w9WgXcQ_FIN.srt \
        --video-url https://www.youtube.com/watch?v=dQw4w9WgXcQ

Usage (module):
    from scripts.keyframe_extract import KeyframeExtractor
    KeyframeExtractor().extract(stem, srt_path, video_url)
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

import sys as _sys
from pathlib import Path as _Path
_sys.path.extend(str(p / "Secret-Deck" / "scripts")
                 for p in [*_Path(__file__).resolve().parents, _Path("/app/projects")])
try:
    from secret_loader import load_from_secret
except ImportError:
    pass
else:
    load_from_secret()
try:
    from dotenv import load_dotenv
    load_dotenv(Path.cwd() / ".env")
except ImportError:
    pass

from PIL import Image

from llm import LLMClient

# yt-dlp only enables the "deno" JS runtime by default; without one it can't run the
# signature-deciphering JS YouTube now requires, silently limiting extraction to the
# legacy 640x360 muxed format (so captured frames come out far below 1080p) and, for
# some videos, failing downloads outright with a plain 403. Node is a much more
# commonly pre-installed runtime than deno, so use it explicitly. --remote-components
# ejs:github fetches yt-dlp's own n/sig challenge-solver script from GitHub instead of
# relying on the one bundled in the current release, which cuts down (but doesn't fully
# eliminate — YouTube's anti-bot behavior is itself flaky) the plain 403s seen without it.
YT_DLP_JS_RUNTIME_ARGS = ["--js-runtimes", "node", "--remote-components", "ejs:github"]


def yt_dlp_cookie_args() -> list[str]:
    cookies_file = os.environ.get("YOUTUBE_COOKIES_FILE")
    if cookies_file:
        return ["--cookies", cookies_file]
    return []

# Despite the ".srt" filename, skill-mlx-api-server-whisper's FIN.srt/GT.srt is NOT
# standard SubRip: an optional "[METADATA]\n...\n---\n" header, then one cue per line
# as "(MM:SS.mmm) text" — no end timestamp, no blank-line separators, no numeric index.
# MM is plain minutes-since-start and can exceed 59 for videos over an hour (it never
# rolls into an HH field), so it must not be parsed as SS.
CUE_RE = re.compile(r"^\((?P<mm>\d+):(?P<ss>\d{2})\.(?P<ms>\d{3})\)\s*(?P<text>.*)$")

SYSTEM_PROMPT = (
    "你正在分析一支財經 YouTube 影片的逐字稿（SRT，含時間碼）。這類影片是講者口述搭配"
    "螢幕上的圖表／簡報／數字切換，話題常常隨著新的一句話開始就跟著換一張畫面，"
    "不一定會明講「看這張圖」。找出逐字稿中「講者開始一個新話題／提出新的數字／"
    "切換到新公司或新圖表」的時刻——只要合理猜測畫面此時很可能切換到新的視覺內容"
    "（圖表／簡報／數字／新聞畫面／個股走勢圖）即可選入，不需要句子裡明確描述畫面。"
    "不要挑選明顯只是延續同一段話、同一個話題的句子（例如同一個數字的補充說明、"
    "語氣詞、承接上一句的細節）。每個時刻回傳字幕的起始時間碼（HH:MM:SS）"
    "與一句話說明預期畫面內容或話題轉折點。"
)

JSON_INSTRUCTION = (
    "請只回傳合法 JSON（不要加 markdown code fence），格式為：\n"
    '{"moments": [{"timestamp": "HH:MM:SS", "reason": "一句話說明預期畫面內容"}, ...]}\n'
    "若沒有值得截圖的時刻，回傳 {\"moments\": []}。"
)


@dataclass
class SrtCue:
    start_seconds: float
    start: str  # HH:MM:SS (normalized; mm in the source can exceed 59)
    text: str


def _format_hhmmss(total_seconds: float) -> str:
    total = int(total_seconds)
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def _hhmmss_to_seconds(ts: str) -> float:
    h, m, s = ts.split(":")
    return int(h) * 3600 + int(m) * 60 + int(s)


# Fallback window (seconds) for the last kept moment's transcript excerpt, which has no
# next moment to bound it — long enough to capture a few sentences, short enough not to
# dump the rest of the transcript into one row.
LAST_MOMENT_EXCERPT_WINDOW = 90

# Display width (px) for each keyframes.md thumbnail. Source PNGs are 1920x1080; this is
# roughly 1/3 of that. (Note: a first attempt at 320 rendered *smaller* than the original
# bare `![alt](path)` markdown image did — GitHub doesn't squeeze those down inside a wide
# table cell the way assumed — so don't drop this below ~480 without checking on GitHub.)
THUMBNAIL_WIDTH = 640


def parse_srt(path: Path) -> list[SrtCue]:
    content = path.read_text(encoding="utf-8-sig")
    lines = content.splitlines()
    if lines and lines[0].strip() == "[METADATA]":
        try:
            lines = lines[lines.index("---") + 1:]
        except ValueError:
            pass  # malformed header; fall through and let CUE_RE just find nothing
    cues = []
    for line in lines:
        m = CUE_RE.match(line.strip())
        if not m:
            continue
        text = m.group("text").strip()
        if not text:
            continue
        seconds = int(m.group("mm")) * 60 + int(m.group("ss")) + int(m.group("ms")) / 1000
        cues.append(SrtCue(start_seconds=seconds, start=_format_hhmmss(seconds), text=text))
    return cues


def render_transcript(cues: list[SrtCue]) -> str:
    return "\n".join(f"[{c.start}] {c.text}" for c in cues)


# Two consecutive "new topic" moments can still land on the same on-screen slide (the
# LLM's topic-boundary guess doesn't always coincide with an actual slide change), so
# adjacent captures are frequently near-identical. An 8x8 average hash is enough to
# catch that — full duplicate-detection accuracy isn't needed, just "is this basically
# the same slide as the one we just kept".
DUPLICATE_HASH_SIZE = 8
DUPLICATE_HASH_THRESHOLD = 6  # max Hamming distance (out of 64 bits) to call it a duplicate


def _average_hash(path: Path, hash_size: int = DUPLICATE_HASH_SIZE) -> int:
    img = Image.open(path).convert("L").resize((hash_size, hash_size), Image.LANCZOS)
    pixels = list(img.getdata())
    avg = sum(pixels) / len(pixels)
    bits = 0
    for p in pixels:
        bits = (bits << 1) | (1 if p > avg else 0)
    return bits


def _hamming_distance(a: int, b: int) -> int:
    return bin(a ^ b).count("1")


class KeyframeExtractor:
    def __init__(self, client: LLMClient | None = None) -> None:
        self.client = client or LLMClient(app_name="skill-youtube-channel-srt-keyframe-extract")

    def find_key_moments(self, cues: list[SrtCue]) -> list[dict]:
        if not cues:
            return []
        transcript = render_transcript(cues)
        prompt = f"{SYSTEM_PROMPT}\n\n{JSON_INSTRUCTION}\n\n逐字稿：\n{transcript}"
        # Default max_tokens (8192) is enough for a short video's moment list but gets
        # cut off mid-JSON on longer transcripts (e.g. 990 cues), since every cue is a
        # potential moment under the loosened "new topic/number" criteria. Scale with
        # transcript length instead of guessing a single fixed budget.
        max_tokens = min(32768, max(8192, len(cues) * 60))
        data = self.client.generate_json(prompt, max_tokens=max_tokens)
        if isinstance(data, dict):
            return data.get("moments", [])
        return []

    def download_video(self, video_url: str, dest_dir: Path) -> Path:
        out_template = str(dest_dir / "video.%(ext)s")
        proc = subprocess.run(
            ["yt-dlp", *YT_DLP_JS_RUNTIME_ARGS, *yt_dlp_cookie_args(),
             "-f", "bestvideo[height<=1080]+bestaudio/best[height<=1080]/best",
             # mkv, not mp4: merging separate video+audio streams into mp4 needs
             # ffmpeg to remux the audio codec (often Opus) into an MP4-compatible
             # one, which fails as "Postprocessing: Stream #1:0 -> #0:1 (copy)" on
             # older ffmpeg builds (seen on a fresh self-hosted runner's distro-repo
             # ffmpeg 4.2.7). Matroska accepts stream-copying virtually any
             # video/audio codec pairing, and grab_frame()'s later ffmpeg call
             # doesn't care about the container.
             "--merge-output-format", "mkv", "-o", out_template, video_url],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        if proc.returncode != 0:
            raise RuntimeError(f"yt-dlp video download failed: {proc.stderr[:500]}")
        matches = sorted(dest_dir.glob("video.*"))
        if not matches:
            raise RuntimeError("yt-dlp reported success but produced no video file")
        return matches[0]

    def grab_frame(self, video_path: Path, timestamp: str, out_path: Path) -> None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        # -q:v 2 on JPEG output (mjpeg encoder) is roughly quality ~95 — visually
        # indistinguishable from the PNG this used to write, at a fraction of the size.
        proc = subprocess.run(
            ["ffmpeg", "-y", "-ss", timestamp, "-i", str(video_path),
             "-frames:v", "1", "-q:v", "2", str(out_path)],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        if proc.returncode != 0:
            raise RuntimeError(f"ffmpeg frame capture failed at {timestamp}: {proc.stderr[-500:]}")

    def extract(self, stem: str, srt_path: str | Path, video_url: str, out_dir: str | Path | None = None) -> list[Path]:
        srt_path = Path(srt_path)
        cues = parse_srt(srt_path)
        moments = sorted(self.find_key_moments(cues), key=lambda m: m["timestamp"])

        out_dir = Path(out_dir) if out_dir else srt_path.parent / f"{stem}_keyframes"

        saved: list[Path] = []
        kept_moments: list[dict] = []
        skipped_duplicates = 0
        if moments:
            out_dir.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(prefix="keyframe_extract_") as tmp:
                tmp_dir = Path(tmp)
                print(f"[keyframe_extract] downloading video for {stem} ({len(moments)} moment(s) to capture)")
                video_path = self.download_video(video_url, tmp_dir)
                last_hash: int | None = None
                for moment in moments:
                    ts = moment["timestamp"]
                    ts_compact = ts.replace(":", "")
                    out_path = out_dir / f"{stem}_{ts_compact}.jpg"
                    self.grab_frame(video_path, ts, out_path)

                    frame_hash = _average_hash(out_path)
                    if last_hash is not None and _hamming_distance(frame_hash, last_hash) <= DUPLICATE_HASH_THRESHOLD:
                        print(f"[keyframe_extract]   {ts} — skipped (duplicate of previous kept frame)")
                        out_path.unlink(missing_ok=True)
                        skipped_duplicates += 1
                        continue

                    last_hash = frame_hash
                    print(f"[keyframe_extract]   {ts} — {moment.get('reason', '')}")
                    saved.append(out_path)
                    kept_moments.append(moment)
                # video_path lives in the TemporaryDirectory; it is removed on context exit.
        else:
            print(f"[keyframe_extract] no key visual moments found in {srt_path}")

        # Always write the index, even with zero screenshots — this stem's *_keyframes.md
        # is the daily workflow's and generate_readme_index.py's "already processed" marker.
        # Returning early here (as a previous version did) left "boring" videos (no LLM-detected
        # chart moments) permanently missing from README: the workflow retries any stem without
        # a _keyframes.md every single day, forever, and it never gets one.
        index_path = self._write_index_md(stem, srt_path, video_url, out_dir, kept_moments, saved, cues)
        print(
            f"[keyframe_extract] done. saved {len(saved)} JPEG(s) "
            f"({skipped_duplicates} duplicate(s) skipped) to {out_dir}; index: {index_path}"
        )
        return saved

    def _write_index_md(
        self,
        stem: str,
        srt_path: Path,
        video_url: str,
        out_dir: Path,
        moments: list[dict],
        saved: list[Path],
        cues: list[SrtCue],
    ) -> Path:
        """Write a per-video Markdown mapping of each kept snapshot to its timestamp,
        an actual transcript excerpt (verbatim text from srt_path spoken between this
        moment and the next — precise and keyword-searchable, unlike the LLM's one-line
        guess about what's likely on screen), and that LLM guess as extra context.
        Lets the PNGs be browsed/cross-referenced without re-running the LLM pass.

        One block per moment (heading + full-width image + excerpt/reason as plain
        text below it) rather than a table row — a table forces the image into a
        narrow cell once any other column (the transcript excerpt in particular) has
        long content, since GitHub applies max-width:100% to <img> *relative to its
        cell*, not to the explicit width= attribute. Plain text blocks stay just as
        keyword-searchable (Ctrl+F / grep) as a table would be."""
        index_path = out_dir.parent / f"{stem}_keyframes.md"
        lines = [
            f"# {stem} — 關鍵畫面索引",
            "",
            f"- 來源逐字稿：[{srt_path.name}]({srt_path.name})",
            f"- 影片：{video_url}",
            f"- 截圖數：{len(saved)}",
            "",
        ]
        for i, (moment, path) in enumerate(zip(moments, saved)):
            rel_path = f"{out_dir.name}/{path.name}"
            start = _hhmmss_to_seconds(moment["timestamp"])
            end = (
                _hhmmss_to_seconds(moments[i + 1]["timestamp"])
                if i + 1 < len(moments)
                else start + LAST_MOMENT_EXCERPT_WINDOW
            )
            excerpt = " ".join(c.text for c in cues if start <= c.start_seconds < end)
            excerpt = excerpt or "（無對應逐字稿內容）"
            reason = moment.get("reason", "")
            lines += [
                f"## {moment['timestamp']}",
                "",
                f'<img src="{rel_path}" alt="{path.name}" width="{THUMBNAIL_WIDTH}">',
                "",
                f"**逐字稿片段：** {excerpt}",
                "",
                f"**話題推測：** {reason}",
                "",
                "---",
                "",
            ]
        index_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
        return index_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    extract_p = sub.add_parser("extract", help="Find key visual moments in a FIN.srt and save frame JPEGs")
    extract_p.add_argument("stem", help="e.g. some-channel_dQw4w9WgXcQ")
    extract_p.add_argument("--srt", required=True, help="Path to the FIN.srt (or GT.srt) to analyze")
    extract_p.add_argument("--video-url", required=True, help="Original YouTube video URL (for frame download)")
    extract_p.add_argument("--out-dir", default=None, help="Output directory for JPEGs (default: <srt dir>/<stem>_keyframes)")

    args = parser.parse_args()
    if args.cmd == "extract":
        KeyframeExtractor().extract(args.stem, args.srt, args.video_url, args.out_dir)
