#!/usr/bin/env python3
"""Render a 20-second curve promo from a project CSV and local plates."""
import argparse
import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ASSETS = Path(__file__).resolve().parents[1] / "assets"
SIZE = (1920, 1080)
FPS = 30
TOTAL = 20 * FPS
FF = ["ffmpeg", "-nostdin", "-v", "error", "-xerror"]
SCORE_HASH = "1a5b328777b071af572a78e33a80d397db8bc1daf5d20c4f771fbdaadec186a2"


def probe(path):
    data = subprocess.check_output(["ffprobe", "-v", "error", "-show_streams",
                                    "-of", "json", str(path.resolve())])
    return json.loads(data)["streams"]


def sheet(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))
    start = -1
    for row in rows:
        frame = int(row["frame"])
        if frame <= start or frame >= TOTAL:
            raise ValueError(f"Out of order or out of range at frame {frame}")
        start = frame
        if row["ink"] not in ("K", "W", "WS"):
            raise ValueError(f"Expected K, W or WS at frame {frame}")
        plate = path.parent / row["file"]
        if not plate.is_file():
            raise FileNotFoundError(plate)
    if not rows or int(rows[0]["frame"]) != 0:
        raise ValueError("The first shot must start at frame zero")
    return rows


def identity(row):
    return row["caption"], row["subline"], row["ink"]


def overlay(row, originals, font_path, index, end_card):
    key = identity(row)
    if key in originals and not font_path:
        with Image.open(originals[key]) as image:
            return image.convert("RGBA")
    layer = Image.new("RGBA", (1920, 250))
    if not row["caption"] and not row["subline"]:
        return layer
    if not font_path:
        raise ValueError("Supply --font for custom lettering, or leave both text fields empty")
    dark = row["ink"] == "K"
    color = (12, 11, 9) if dark else (255, 251, 242)
    shadow = (255, 255, 255) if dark else (0, 0, 0)
    for text, size, y in [(row["caption"], 95 if end_card else 56, 82 if end_card else 154),
                          (row["subline"], 35, 191)]:
        if not text:
            continue
        font = ImageFont.truetype(str(font_path), size, index=index)
        mask = Image.new("L", layer.size)
        draw = ImageDraw.Draw(mask)
        left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
        if right - left > 1680 or bottom - top > 2 * min(y, 250 - y) - 12:
            raise ValueError(f"Shorten this caption or use a smaller face: {text}")
        draw.text((960 - (left + right) / 2, y - (top + bottom) / 2), text, 255, font=font)
        blur = mask.filter(ImageFilter.GaussianBlur(2 if row["ink"] == "WS" else 3))
        layer.paste(shadow + (230,), (0, 0), blur)
        layer.paste(color + (255,), (0, 0), mask)
    return layer


def composite(frame, label):
    frame.paste(label, (0, 180), label)
    return frame.tobytes()


def frames(path, count, label):
    if path.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"):
        with Image.open(path) as source:
            frame = ImageOps.fit(ImageOps.exif_transpose(source).convert("RGB"),
                                 SIZE, method=Image.Resampling.LANCZOS)
        buf = composite(frame, label)
        for _ in range(count):
            yield buf
        return
    filters = "fps=30,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080"
    cmd = FF + ["-i", str(path.resolve()), "-an", "-vf", filters, "-frames:v", str(count),
                "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as decoder:
        for i in range(count):
            data = decoder.stdout.read(1920 * 1080 * 3)
            if not data:
                raise ValueError(f"{path} has only {i} usable frames, need {count}")
            yield composite(Image.frombytes("RGB", SIZE, data), label)
    if decoder.returncode:
        raise RuntimeError(f"Could not decode {path}")


def soundtrack(path):
    stream = next((s for s in probe(path) if s["codec_type"] == "audio"), None)
    if not stream:
        raise ValueError(f"No audio in {path}")
    duration = float(stream.get("duration", 0))
    if duration and duration < 19.99:
        raise ValueError("Provide at least 20 seconds of music starting at the desired cue")
    return stream["codec_name"] == "aac" and 19.99 <= duration <= 20.10


def fingerprint(path):
    digest = subprocess.check_output(FF + ["-i", str(path.resolve()), "-map", "0:a:0",
                                      "-c:a", "copy", "-f", "hash", "-hash", "sha256", "-"])
    timing = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "a:0",
                                     "-show_entries", "packet=pts_time,duration_time",
                                     "-of", "csv=p=0", str(path.resolve())])
    return digest.decode().strip().split("=")[1], timing


def check(movie, rows, audio, copy_audio):
    streams = probe(movie)
    video = next(s for s in streams if s["codec_type"] == "video")
    if (int(video["nb_frames"]), video["avg_frame_rate"], video["width"], video["height"],
        float(video["start_time"])) != (TOTAL, "30/1", *SIZE, 0):
        raise ValueError("Unexpected video dimensions, time base or frame count")
    if audio:
        sound = next(s for s in streams if s["codec_type"] == "audio")
        if abs(float(sound["start_time"])) > .025 or float(sound["duration"]) < 19.99:
            raise ValueError("Audio does not cover the full timeline from zero")
        if copy_audio:
            actual = fingerprint(movie)
            if actual != fingerprint(audio):
                raise ValueError("AAC packets or timing changed during the copy")
            print("AAC bytes and timestamps match the supplied track.")
            if actual[0] == SCORE_HASH:
                print("Audio matches the Taiwan G score hash.")
    subprocess.run(FF + ["-i", str(movie), "-f", "null", "-"], check=True)
    from PIL import ImageChops, ImageStat
    pixels = subprocess.check_output(FF + ["-i", str(movie), "-an", "-vf", "scale=160:90:flags=area",
                                          "-pix_fmt", "rgb24", "-f", "rawvideo", "-"])
    size = 160 * 90 * 3
    starts = {int(r["frame"]) for r in rows}
    previous = None
    for i in range(TOTAL):
        image = Image.frombytes("RGB", (160, 90), pixels[i*size:(i+1)*size])
        if previous is not None:
            delta = sum(ImageStat.Stat(ImageChops.difference(previous, image)).mean) / 3
            if i in starts and delta < 7:
                print(f"Review low-contrast cut at frame {i}", file=sys.stderr)
            if i not in starts and delta > 18:
                print(f"Review sudden change inside shot at frame {i}", file=sys.stderr)
        previous = image
    print(f"Decoded {TOTAL} frames at 30 fps, checked {len(rows)} shots.")


def render(args):
    rows = sheet(args.edit)
    with (ASSETS / "type" / "index.csv").open(encoding="utf-8") as file:
        originals = {identity(r): ASSETS / "type" / r["file"] for r in csv.DictReader(file)}
    copy_audio = bool(args.audio and soundtrack(args.audio))
    cmd = FF + ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080",
                "-framerate", "30", "-i", "pipe:0"]
    if args.audio:
        cmd += ["-i", str(args.audio.resolve()), "-map", "0:v:0", "-map", "1:a:0"]
        cmd += ["-c:a", "copy"] if copy_audio else ["-t", "20", "-c:a", "aac", "-b:a", "256k"]
    cmd += ["-map_metadata", "-1",
            "-vf", "scale=out_color_matrix=bt709:flags=lanczos+accurate_rnd,format=yuv420p",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-movflags", "+faststart"]
    if args.output.exists() or args.output.suffix.lower() != ".mp4":
        raise ValueError("Choose an unused .mp4 output path")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    ends = [int(r["frame"]) for r in rows[1:]] + [TOTAL]
    with tempfile.TemporaryDirectory(dir=args.output.resolve().parent) as tmp:
        movie = Path(tmp) / "render.mp4"
        with subprocess.Popen(cmd + [str(movie)], stdin=subprocess.PIPE) as encoder:
            for row, end in zip(rows, ends):
                label = overlay(row, originals, args.font, args.font_index, end == TOTAL)
                for frame in frames(args.edit.parent / row["file"], end-int(row["frame"]), label):
                    encoder.stdin.write(frame)
        if encoder.returncode:
            raise RuntimeError("Encoder failed")
        check(movie, rows, args.audio, copy_audio)
        movie.rename(args.output)
    print(args.output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--edit", type=Path, default=ASSETS / "edit.csv")
    parser.add_argument("--audio", type=Path, help="Local audio or video, first audio track")
    parser.add_argument("--font", type=Path, help="Font for custom captions (.ttf, .otf, .ttc)")
    parser.add_argument("--font-index", type=int, default=0)
    try:
        render(parser.parse_args())
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
