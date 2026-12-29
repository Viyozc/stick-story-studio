"""Run from any directory. All outputs live in a temporary directory."""

from pathlib import Path
import subprocess as sp
import os
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "skills" / "stick-story-studio" / "scripts" / "studio.py"


def run(*args, fail=False):
    p = sp.run([sys.executable, CLI, *args], capture_output=True, text=True)
    if bool(p.returncode) != fail:
        raise RuntimeError((args, p.stdout, p.stderr))
    if fail and "FileExistsError" not in p.stderr:
        raise RuntimeError(p.stderr)
    print(p.stdout, flush=True)


with TemporaryDirectory() as tmp:
    for name, second in dict(
        agents=7, bridge=12, last=27, armies=31, zoo=2, puppet=10
    ).items():
        scene = Path(tmp) / name
        run("new", name, scene)
        run("new", name, scene, fail=True)
        run("preview", scene, "--out", scene / "preview.png", "--at", "0", str(second))
        run(
            "render",
            scene,
            "--draft",
            "--start",
            str(second),
            "--duration",
            "0.5",
            "--out",
            scene / "test.mp4",
        )
        run("check", scene / "test.mp4")
    run("render", scene, "--silent", "--duration", "0.5", "--out", scene / "silent.mp4")
    run(
        "render",
        scene,
        "--audio",
        scene / "test.mp4",
        "--duration",
        "0.8",
        "--out",
        scene / "dub.mp4",
    )

# Exercise the optional Chinese labels independently of the English default.
with TemporaryDirectory() as tmp:
    os.environ["STICK_LANG"] = "zh"
    for name in ("armies", "zoo"):
        run(
            "preview",
            CLI.parents[1] / "assets" / name,
            "--out",
            Path(tmp) / (name + ".png"),
            "--at",
            "1",
        )
