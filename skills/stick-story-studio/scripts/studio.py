"""Portable command line tools for trusted, local Stick Story Studio scenes."""

import argparse
import importlib.util
import json
import math
from pathlib import Path
import shutil
import subprocess as sp
import sys
import tempfile
from fractions import Fraction

ASSETS = Path(__file__).resolve().parents[1] / "assets"
TEMPLATES = sorted(d.name for d in ASSETS.iterdir() if (d / "scene.json").is_file())


def project(path):
    meta = json.loads((path / "scene.json").read_text())
    for k in ("width", "height", "fps", "seconds"):
        if (
            not isinstance(meta[k], (float, int))
            or not math.isfinite(meta[k])
            or meta[k] <= 0
        ):
            raise ValueError(f"Invalid {k}")
    if any(type(meta[k]) != int or meta[k] % 2 for k in ("width", "height")):
        raise ValueError("Use even pixel dimensions")
    if sys.byteorder != "little":
        raise ValueError("Expected little-endian Cairo image buffers")
    spec = importlib.util.spec_from_file_location("scene", path / "film.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return meta, module.frame


def checked(frame, n, m):
    surface = frame(n)
    if (surface.get_width(), surface.get_height(), surface.get_stride()) != (
        m["width"],
        m["height"],
        m["width"] * 4,
    ):
        raise ValueError(
            "frame() buffer does not match scene.json dimensions or stride"
        )
    surface.flush()
    return surface


def inspect(path):
    r = sp.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-count_frames",
            "-show_streams",
            "-of",
            "json",
            str(path),
        ]
    )
    streams = json.loads(r)["streams"]
    v = next((s for s in streams if s["codec_type"] == "video"), None)
    a = next((s for s in streams if s["codec_type"] == "audio"), None)
    if not v:
        raise ValueError("Missing video track")
    fps = float(Fraction(v["avg_frame_rate"]))
    dur = float(v["duration"])
    count = int(v["nb_read_frames"])
    if count < 1 or abs(count - dur * fps) > 1.1:
        raise ValueError("Frame count and runtime disagree")
    if a and abs(float(a["duration"]) - dur) > max(1 / fps, 0.05):
        raise ValueError("A/V duration mismatch")
    sp.run(
        ["ffmpeg", "-v", "error", "-xerror", "-i", str(path), "-f", "null", "-"],
        check=True,
    )
    info = dict(
        width=v["width"],
        height=v["height"],
        fps=fps,
        frames=count,
        seconds=dur,
        video=v["codec_name"],
        audio=a and a["codec_name"],
    )
    print(json.dumps(info))
    return info


def render(args, path, m, frame):
    fps = m["fps"]
    start = round(args.start * fps)
    total = round(m["seconds"] * fps)
    end = (
        total
        if args.duration is None
        else min(total, start + round(args.duration * fps))
    )
    if not 0 <= start < end:
        raise ValueError("Empty or out-of-bounds interval")
    target = args.out.resolve()
    if target.suffix.lower() != ".mp4":
        raise ValueError("Output must be an MP4")
    if target.exists():
        raise FileExistsError(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        movie = Path(tmp) / "video.mp4"
        audio = args.audio.resolve() if args.audio else None
        if not audio and not args.silent and (path / "music.py").is_file():
            sp.run([sys.executable, str(path / "music.py")], cwd=tmp, check=True)
            audio = Path(tmp) / "score.wav"
        cmd = [
            "ffmpeg",
            "-v",
            "error",
            "-nostdin",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "bgra",
            "-s",
            f"{m['width']}x{m['height']}",
            "-r",
            str(fps),
            "-i",
            "pipe:0",
        ]
        if audio:
            length = (end - start) / fps
            cmd += [
                "-i",
                str(audio),
                "-map",
                "0:v",
                "-map",
                "1:a:0",
                "-af",
                f"atrim=start={start / fps},asetpts=PTS-STARTPTS,apad,atrim=duration={length}",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
            ]
        if args.draft:
            cmd += ["-vf", "scale=trunc(iw/4)*2:trunc(ih/4)*2"]
        cmd += [
            "-c:v",
            "libx264",
            "-preset",
            "veryfast",
            "-crf",
            "24" if args.draft else "17",
            "-pix_fmt",
            "yuv420p",
            "-movflags",
            "+faststart",
            str(movie),
        ]
        with sp.Popen(cmd, stdin=sp.PIPE) as p:
            for n in range(start, end):
                surface = checked(frame, n, m)
                p.stdin.write(surface.get_data())
        if p.returncode:
            raise RuntimeError("Encoding failed")
        info = inspect(movie)
        if info["frames"] != end - start or (audio and not info["audio"]):
            raise ValueError("Incomplete media")
        movie.rename(target)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    subs = p.add_subparsers(dest="action", required=True)
    new = subs.add_parser("new", help="Copy a template into a fresh editable directory")
    new.add_argument("template", choices=TEMPLATES)
    new.add_argument("directory", type=Path)
    qa = subs.add_parser(
        "check", help="Decode a constant-frame-rate MP4 and compare durations"
    )
    qa.add_argument("video", type=Path)
    prev = subs.add_parser(
        "preview", help="Render storyboard frames at specified seconds"
    )
    rend = subs.add_parser(
        "render", help="Encode and verify a movie or selected interval"
    )
    for sub in [prev, rend]:
        sub.add_argument("directory", type=Path)
        sub.add_argument("--out", type=Path, required=True)
    prev.add_argument("--at", nargs="+", type=float, required=True)
    rend.add_argument("--start", type=float, default=0)
    rend.add_argument("--duration", type=float)
    rend.add_argument("--draft", action="store_true", help="Half resolution")
    g = rend.add_mutually_exclusive_group()
    g.add_argument(
        "--audio", type=Path, help="External score starting at project time zero"
    )
    g.add_argument("--silent", action="store_true")
    args = p.parse_args()
    if args.action == "check":
        inspect(args.video.resolve())
        return
    path = args.directory.resolve()
    if args.action == "new":
        shutil.copytree(
            ASSETS / args.template,
            path,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
        )
        print(path)
        return
    m, frame = project(path)
    if args.action == "preview":
        from PIL import Image, ImageDraw
        import io

        ncols = min(4, len(args.at))
        height = round(270 * m["height"] / m["width"])
        out = Image.new(
            "RGB",
            (270 * ncols, (height + 26) * math.ceil(len(args.at) / ncols)),
            "#172134",
        )
        for j, t in enumerate(args.at):
            if not 0 <= t < m["seconds"]:
                raise ValueError(f"{t} is outside the scene")
            n = min(round(m["seconds"] * m["fps"]) - 1, round(t * m["fps"]))
            b = io.BytesIO()
            checked(frame, n, m).write_to_png(b)
            b.seek(0)
            x, y = (j % ncols) * 270, (j // ncols) * (height + 26)
            out.paste(
                Image.open(b).resize((270, height), Image.Resampling.LANCZOS), (x, y)
            )
            ImageDraw.Draw(out).text(
                (x + 8, y + height + 5),
                f"{n / m['fps']:.2f}s   /   frame {n}",
                fill="white",
            )
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("xb") as f:
            out.save(f, format="PNG")
    else:
        render(args, path, m, frame)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, FileExistsError, FileNotFoundError, sp.CalledProcessError) as e:
        sys.exit(f"{type(e).__name__}: {e}")
