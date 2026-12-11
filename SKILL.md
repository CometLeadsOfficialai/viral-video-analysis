---
name: viral-video-analysis
description: Analyze reference videos from links and turn them into a coded style catalog. Needs reference_links.
---
# Viral video analysis

Input required: `reference_links` (list of public video URLs). If missing, ask for them before doing anything.

Before starting, run `python check_tools.py`. If any tool is missing, tell the user which one and the install command from README.md, then stop.

Output: a per-video breakdown (look, on-screen assets, motion types, hook, structure, what to reuse) and a coded style catalog. Read the whole video, never only its first frame. Do not copy the videos' wording.
