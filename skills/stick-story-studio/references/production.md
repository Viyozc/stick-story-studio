# Production and rendering

Use Python 3.10+ with native Cairo, FFmpeg and ffprobe on PATH. The supplied templates use little-endian Cairo buffers. Run these commands from the installed skill folder in a POSIX shell. Choose a fresh output directory.

```sh
# macOS
brew install cairo ffmpeg
export DYLD_FALLBACK_LIBRARY_PATH="$(brew --prefix)/lib:${DYLD_FALLBACK_LIBRARY_PATH:-/usr/local/lib:/usr/lib}"
# Alternative on Debian or Ubuntu
# sudo apt-get install python3-venv libcairo2 ffmpeg fonts-noto-cjk
```

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
studio="$PWD/scripts/studio.py"
work="$(mktemp -d)"
python "$studio" new puppet "$work/scene"
python "$studio" preview "$work/scene" --at 0 3 6 10 12.2 14 18.9 21.8 --out "$work/board.png"
python "$studio" render "$work/scene" --start 11 --duration 3 --draft --out "$work/test.mp4"
python "$studio" render "$work/scene" --out "$work/film.mp4"
python "$studio" check "$work/film.mp4"
```

A temporary directory is for trials. Use a durable user workspace for delivery. Existing scenes and outputs are protected. Choose a new version when iterating. The zoo and armies templates default to English. Prefix a preview or render command with STICK_LANG=zh to use Chinese labels. For Chinese, set STICK_FONT to a CJK font file if the platform defaults are missing. No fonts are distributed.

## Scene contract

- scene.json declares seconds, fps and even output dimensions. film.py exports frame(n) for integer frames starting at zero. Return a fully painted cairocffi ImageSurface with RGB24 or premultiplied ARGB32 and four-byte stride per pixel. Do not leave the final canvas transparent. The renderer streams BGRA to FFmpeg.
- In portrait templates a 900 × 1600 stage scales to 1080 × 1920. Set a round line cap and join. Place actions in world coordinates, then apply camera translation and scale. The animal sheet is 1600 × 712 at 24 fps.
- Keep FPS in scene.json and frame time consistent. The supplied character templates use n/30. The zoo loops every 72 frames. Recalculate animation and music when changing the runtime. A longer manifest alone will not add a new ending.
- Optional music.py runs in a temporary working directory and writes score.wav there. Resolve extra inputs relative to Path(__file__).resolve().parent. Use --audio PATH to replace the entire timeline from second zero or --silent to omit audio. A short external soundtrack is padded with silence. For excerpts the audio is trimmed from the same time as the picture.
- The CLI executes Python code in the local environment. Inspect downloaded modifications first. Use --start and --duration in seconds. --draft scales the encoded picture to half size and retains the original simulation rate. check is intended for constant-frame-rate MP4s and verifies decoding and track duration, not perceptual quality.

## Animation mechanics

Stagger a row by depth and a character by index. Keep a seeded variation per character. For marching, subtract the distance the hips travel from the planted foot's horizontal position during stance. Solve knee position using two fixed length segments. Follow a separate elapsed clock after a fall, so a stopped queue cannot freeze a falling figure.

Cache distant characters by pose phase and costume, not absolute time. Reuse silhouettes at small screen sizes. Set a visible limit on simultaneous effects. For a large crowd use multiple depths, advancing edges, flags and staggered response. Describe implied scale honestly.

A sword, hand and spark must agree in world space. Compute the contact point from the weapon transform after rotation. For an unfastened rope, change parents at release and keep both loose ends visible. On a hard cut, preserve character orientation or show a turn.

For an illustrated landscape, separate foreground props, middle-distance terrain and skyline. Give feet short contact shadows. Anchor tree and branch occupants to the same transform. Keep the light direction consistent in fur, eye glints and shadows.
