#!/usr/bin/env python3
"""List likely musical attacks or check cuts against nearby candidates."""
import argparse
import csv
from pathlib import Path
import subprocess
import sys

import numpy as np


def detect(path, band):
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(path.resolve()), "-map", "0:a:0",
        "-t", "20", "-ar", "24000", "-ac", "1", "-f", "f32le", "-"
    ])
    audio = np.frombuffer(raw, dtype="<f4")
    if len(audio) < 2400:
        sys.exit("Too little audio to analyze")
    # 40 ms Hann window, 2 ms hop. Compare spectra 8 ms apart.
    # A silent 20 ms lead lets the first attack register even at sample zero.
    padded = np.pad(audio, (960, 480))
    windows = np.lib.stride_tricks.sliding_window_view(padded, 960)[::48]
    low, high = {"body": (12, 90), "high": (90, 400), "wide": (2, 400)}[band]
    spectrum = abs(np.fft.rfft(windows * np.hanning(960), axis=1)[:, low:high])
    flux = np.maximum(spectrum[4:] - spectrum[:-4], 0).sum(axis=1)
    threshold = max(float(np.median(flux)) * 1.4, float(flux.max()) * .055)
    peaks = np.flatnonzero((flux[1:-1] > flux[:-2]) & (flux[1:-1] >= flux[2:])
                           & (flux[1:-1] > threshold)) + 1
    selected = []
    for i in sorted(peaks, key=lambda i: -flux[i]):
        if all(abs(i - previous) >= 45 for previous in selected):
            selected.append(i)
    return [(max(0, i + 2 - 10) * .002, flux[i] / flux.max()) for i in sorted(selected)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audio", type=Path)
    parser.add_argument("--band", choices=["body", "high", "wide"], default="body")
    parser.add_argument("--edit", type=Path, help="Compare a 30 fps project with the audio")
    args = parser.parse_args()
    hits = detect(args.audio, args.band)
    if not hits:
        sys.exit("No clear attacks detected in this frequency range")
    output = csv.writer(sys.stdout, lineterminator="\n")
    if not args.edit:
        output.writerow(["seconds", "nearest_frame_30fps", "relative_strength"])
        for time, strength in hits:
            output.writerow([f"{time:.3f}", min(599, round(time * 30)), f"{strength:.3f}"])
        return
    output.writerow(["frame", "caption", "nearby_attack_s", "cut_minus_attack_ms"])
    with args.edit.open(encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            cut = int(row["frame"]) / 30
            time, _ = min(hits, key=lambda hit: abs(hit[0] - cut))
            difference = round(1000 * (cut - time))
            match = [f"{time:.3f}", difference] if abs(difference) <= 160 else ["", ""]
            output.writerow([row["frame"], row["caption"], *match])


if __name__ == "__main__":
    main()
