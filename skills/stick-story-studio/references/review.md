# Cross-review and delivery

[简体中文](review.zh-CN.md)

Give reviewers the same cut. For independent feedback, withhold the intended message and prior comments until each reviewer has responded. Use separate reviewers only when authorized and available. Label two passes by one person as self-review.

## Story pass

Watch on mute at phone size. Write down what the character wants, what it costs and when they could refuse. Record the first moment you guessed the ending. If the reveal arrives early, check props in wide shots. If a choice looks uninformed, check whether the protagonist can see the consequences for others.

## Direction pass

Play the same cut at the same size and normal speed. Then step through grabs, releases, landings, cuts, turns and occlusions. Check for synchronized crowds that look stamped on, flicker in distant rows and accidental cropping near the edges.

## Sound pass

Listen to the exported file on headphones and at low volume. Keep reward cues recognizable without masking the main action. Thin out the score before boosting effects. If playback is unavailable, report the technical checks and leave listening quality unverified.

## Revision pass

Log the time range, visible evidence, possible misreading, change and result at the same timecode. Fix unclear causality, jumps in position and prop continuity before surface details. Keep the previous cut and recheck adjacent edits and audio after a timing change.

```sh
# Inspect decoded frames around contact in the actual export.
ffmpeg -v error -ss 12.0 -i film.mp4 -t 0.6 -vf 'fps=15,scale=210:-2,tile=3x3' -frames:v 1 contact.jpg
ffmpeg -hide_banner -i film.mp4 -af volumedetect -f null -
```

Distinguish decoding, spot checks and full playback in the report. Before publication, verify rights to references, music, fonts and marks, check privacy and confirm the destination. Exclude private references, machine-specific paths, environment values and private files used to extend generated tracks.
