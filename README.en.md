# Stick Story Studio

A Codex skill for original, wordless stick-figure shorts. It combines visual storytelling, six editable Python/Cairo scenes, FFmpeg rendering and a review checklist. The CLI renders local scene code. New narratives require editing that code, either yourself or with a coding assistant.

[中文](README.md) · [Download the installable skill and seven films](https://github.com/Viyozc/stick-story-studio/releases/tag/v1.0.0) · [Setup and renderer contract](skills/stick-story-studio/references/production.md)

![A string breaks, a character reaches for it, a cat cuts it](media/demo.gif)

## Install

Ask Codex to use `$skill-installer` to install [the skill directory](https://github.com/Viyozc/stick-story-studio/tree/v1.0.0/skills/stick-story-studio). Alternatively, unzip the release archive into ~/.codex/skills/ and restart Codex. Install native Cairo, FFmpeg and the Python dependencies per the setup guide for rendering.

Try this prompt.

> Use $stick-story-studio to stage a silent 20-second film about following the crowd. Give the lead a recognizable scarf and a genuine choice. Show a contact sheet, render an MP4, review it on mute and explain one revision.

## Examples

The [gallery](README.md#作品与源码) links to complete, downscaled videos. Start with **bridge** for staggered movement, **puppet** for sound-driven acting, **agents** for crowd instancing, **last** for changes of mind, **armies** for cavalry and combat or **zoo** for ten animal loops. **The Invisible Leash** is a finished case study only. Its painted backgrounds and recorded score are outside the template bundle. Model battles are fictional.

## Contributing

Run `python tests/smoke.py` from a configured environment to render an excerpt of each scene, exercise custom audio and test output protection. Never run an untrusted scene. The CLI executes its Python code locally.

The [MIT license](LICENSE) covers code, documentation and editable templates. The gallery images and release films are for viewing, downloading and study. There is no separate redistribution or commercial license for those media. Third-party trademarks belong to their respective owners.
