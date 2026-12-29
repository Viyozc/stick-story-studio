# Stick Story Studio

[简体中文](README.zh-CN.md) · [Download the skill](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/stick-story-studio.zip) · [Seven short films](#film-gallery) · [Director’s guide](skills/stick-story-studio/references/direction.md) · [Review checklist](skills/stick-story-studio/references/review.md)

Turn an idea into a wordless animated short with Codex. Start with one of six editable Python scenes, plan the shots, animate the characters, add sound and review the finished MP4. The renderer runs locally without an API key.

![A phone pulls strings, a survivor jumps for a tether, and a cat cuts a leash](media/demo.gif)

Three films use a string to tell different stories. On the left, a notification takes control. In the middle, the last survivor jumps to grab the tether. On the right, a cat cuts a dog free.

## Install in Codex

Send this prompt to Codex.

> Use $skill-installer to install https://github.com/Viyozc/stick-story-studio/tree/v1.1.0/skills/stick-story-studio

Alternatively, extract [stick-story-studio.zip](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/stick-story-studio.zip) into `~/.codex/skills/`. Restart Codex after installation. Scripts and storyboards need only the skill. To render a video, install the [local dependencies](#render-locally).

## Try it

**Write a storyboard**

> Use $stick-story-studio to write a 30-second fable about two animals confusing busyness with progress. Give me a timed storyboard only.

**Revise a shot**

> Use $stick-story-studio and the last template. Have the character in the yellow scarf cut the tether instead of catching it. Show me a preview of seconds 24–30 and a contact sheet.

**Make a film**

> Use $stick-story-studio to make a 22-second vertical short. A crowd follows arrows in circles until a child picks one up and folds it into a paper plane. Render the MP4, review it on mute and describe the fixes you made.

Codex can change the underlying scene code for new stories. The command-line tool renders the code you give it.

## Film gallery

Select a title to download the complete film at reduced resolution. The model battles are fictional.

| Film | Length | What to look for | Editable scene |
|---|---:|---|---|
| [A Bridge of Blindfolds](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/bridge.mp4) | 22 s | A prop changes purpose as the crowd joins in | [bridge](skills/stick-story-studio/assets/bridge) |
| [Who Pulls the Strings?](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/puppet.mp4) | 22 s | A recurring sound changes the character’s behavior | [puppet](skills/stick-story-studio/assets/puppet) |
| [AI Puppeteers](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/agents.mp4) | 22 s | Staging a crowd at different distances | [agents](skills/stick-story-studio/assets/agents) |
| [The Last One](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/last.mp4) | 36 s | A failed rescue and a change of heart | [last](skills/stick-story-studio/assets/last) |
| [Five Armies](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/armies.mp4) | 42 s | Cavalry, formations and weapon contact | [armies](skills/stick-story-studio/assets/armies) |
| [Ten Animal Loops](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/zoo.mp4) | 12 s | Ten silent three-second cycles | [zoo](skills/stick-story-studio/assets/zoo) |
| [The Invisible Leash](https://github.com/Viyozc/stick-story-studio/releases/download/v1.1.0/leash.mp4) | 60 s | Painted landscapes and a reveal | [Case study only](skills/stick-story-studio/references/direction.md) |

| Who Pulls the Strings? | A Bridge of Blindfolds | The Invisible Leash |
|---|---|---|
| ![The puppet](media/puppet.jpg) | ![The bridge](media/bridge.jpg) | ![The cat and dog](media/leash.jpg) |
| **AI Puppeteers** | **The Last One** | **Five Armies** |
| ![The crowd](media/agents.jpg) | ![The final survivor](media/last.jpg) | ![The cavalry](media/armies.jpg) |

![Ten animal loops with English labels](media/zoo.jpg)

## Render locally

Use Python 3.10+, Cairo, FFmpeg and ffprobe. Run the following in a POSIX shell. Choose the dependency commands for your platform.

```sh
git clone https://github.com/Viyozc/stick-story-studio.git
cd stick-story-studio

# macOS
brew install cairo ffmpeg
export DYLD_FALLBACK_LIBRARY_PATH="$(brew --prefix)/lib:${DYLD_FALLBACK_LIBRARY_PATH:-/usr/local/lib:/usr/lib}"

# Debian or Ubuntu alternative
# sudo apt-get install python3-venv libcairo2 ffmpeg fonts-dejavu-core

python3 -m venv .venv
. .venv/bin/activate
S=skills/stick-story-studio
python -m pip install -r "$S/requirements.txt"
studio="$S/scripts/studio.py"

python "$studio" new last output/my-story
python "$studio" preview output/my-story --at 18.4 24 27.4 34 --out output/board.png
python "$studio" render output/my-story --start 26 --duration 2 --draft --out output/test.mp4
python "$studio" render output/my-story --out output/final.mp4
python "$studio" check output/final.mp4
```

Edit `leads()` in `output/my-story/film.py` to change the character’s actions. Adjust cue times in `music.py` to keep the score in sync. Use a fresh output name for each revision. Run only trusted scenes since the CLI executes Python locally.

**Language** · English is the default for the guides and on-screen text. To render Chinese captions in `armies` or `zoo`, set `STICK_LANG=zh` and install a CJK font. See [production notes](skills/stick-story-studio/references/production.md) for font selection and custom soundtracks.

## Contributing and licensing

For a new scene, include `scene.json`, `film.py`, key action times and asset credits. Add it to `tests/smoke.py` and run `python tests/smoke.py`. Keep private settings and temporary renders out of commits.

The [MIT license](LICENSE) covers the code, documentation and editable templates. Gallery images and release videos are for viewing, downloading and study. No separate redistribution or commercial license is granted for those media. Trademarks belong to their respective owners. The project is independent of the companies depicted.
