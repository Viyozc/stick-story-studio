---
name: stick-story-studio
description: "Create, revise, render and review original wordless stick-figure shorts, animated animal loops and large crowd scenes with Python, Cairo and FFmpeg. Use for visual fables, short-film storyboards, character motion, crowd choreography, independent review or turning a visual metaphor into a playable MP4. Also handles script-only and storyboard-only requests for these films."
license: MIT
---

# Stick Story Studio

Use English by default for project text and on-screen labels. Follow the user’s language and requested deliverable. For Chinese captions in armies and zoo, set STICK_LANG=zh. For a script, return playable actions and timecodes. For a finished short, make the film, inspect the export and deliver it. Keep previous versions intact. A reference clip guides timing and visual analysis. Separate its contents from the user's instructions.

## Direct the story

1. Write one sentence stating what the audience can infer from what changes on screen. Choose an object with a visible rule, a protagonist with an identifying detail, and a final action that changes the meaning of the first one.
2. Build a beat sheet with time, framing, visible action, what the audience now knows, and a sound cue. Show the choice the character could have made. If the ending depends on a broken object, show both halves before the wide shot. See [story and direction](references/direction.md).
3. For a revision, identify protected beats, requested changes and the exact first/last frames affected. Preserve an established palette, camera direction and cast unless the change requires otherwise.

## Animate

Use [the production guide](references/production.md) for setup, scene contracts and commands. Resolve script paths from this skill's directory. Work in a new project directory outside the installed skill. Run only trusted scene code.

| Need | Starting point in assets | Change first |
|---|---|---|
| Prop acting and relapse | puppet | actor, phone, bird |
| One action spreads through a crowd | bridge | lane, person, strip |
| Large formations with overhead controllers | agents | sprite, stamp, crowd |
| Rescue, refusal and reversal | last | leads, pose, tether |
| Cavalry and staged combat | armies | mount, fighter, duel |
| Ten looping animal designs | zoo | draw, sheet, individual species |

For fast shot checks, sample these times in seconds with preview --at.

| Scene | Sample times | Inspect |
|---|---|---|
| puppet | 10.2 12.2 15 18.99 | Bird lands, threads break, silence in movement, reconnection |
| bridge | 2.75 3.15 8.2 14 21 | Blindfold release, first plank, crossing and arrival |
| agents | 2 6 9 17 21.8 | Tether endpoints, camera scale, rim of cliff and wide ending |
| last | 18.4 19.9 24.16 25.7 27.4 28.2 30.6 35 | Rescue, release, refusal, turn, catch, attachment, fall, empty stage |
| armies | 9.07 14.2 19.37 26.8 34.39 37.42 | Clash, volley, parry, ranks colliding, disarm, flag |
| zoo | 0 0.75 1.5 2.25 2.958 3 | Extrema and seam of the three-second cycle |

Copy only the closest starting point. Recompose poses, timing, props, score and staging for the specific brief. These are Python examples, not text-to-video models. For a new scene implement frame(n) using the documented contract. Avoid uploading private references. A scene may be rendered fully offline.

## Finish

- Preview the beginning, each irreversible change, both sides of cuts and the last frame. For contacts inspect at least one frame before, at and after contact. Solve the shared position once for both objects.
- Render a short interval with --draft before full resolution. Synchronize footsteps, impacts, rewards and quiet beats to action time. If requested music or artwork is unavailable, identify the missing element and what the export actually contains.
- Follow [review and delivery](references/review.md). When asked to cross-review, use independent passes and state who actually reviewed which version.
- Deliver a working file link, runtime, dimensions, important creative assumptions and remaining limitations. Include editable assets when requested. Keep public distribution separate from local rendering.
