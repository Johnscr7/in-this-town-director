---
name: in-this-town-director
description: Write, direct, or revise original In This Town and यो सहरमा narrated 3D shorts, from a strange town rule to a timed storyboard. Use for Nepali or English scripts, hooks and payoffs, word-level voice and acting notes, camera blocking, character rigs, reflections, emotional sound edits, captions, and production handoff. Can also audit a cut or retime a board to recorded narration.
---

# Direct an In This Town episode

Give the viewer a rule they can see, a person with something to lose and one detail they understand differently at the end. Keep the user's premise, voice, requested length and existing assets. Work in their requested language. In the Rashmita project default to spoken Nepali in Devanagari, with production notes in the user's working language. A vertical 9:16 frame and 30 fps are editable project defaults.

## Start with the requested deliverable

- **Research or audit.** Write the questions and comparison plan first. Use [research-plan](references/research-plan.md), [findings](references/findings.md) and [testing](references/testing.md). Inspect only relevant, accessible evidence. Explain what changes in this draft. Distinguish a viewing observation, a measured result and a creative guess.
- **Premise, hook or script only.** Use [story](references/story.md). Give clean spoken copy first, then the intended first image, the clue and its payoff. Keep stage directions out of the recording text. Include alternatives only where they expose a real decision.
- **Storyboard or complete direction.** Follow the sequence below. Use [the Nepali board](examples/mirror.json) for structure and [the director's notes](examples/mirror.md) for intent. For a short English exchange with an unspoken payoff, try [the kettle scene](examples/kettle.json). Adapt to the story. Do not reuse the example's family tragedy as a formula.
- **Revision or retime.** Identify the changed words or timestamp and preserve all unaffected choices. Explain any necessary downstream change. Recheck contact, audio, captions and reveals across both adjoining cuts.
- **Connected tools.** When useful, read [connectors](references/connectors.md). Discover capabilities on the current host. If none are available, use local inputs and return the same handoff. Never report a planned tool call as executed.

## Full direction pass

1. **Establish the brief.** Inspect supplied notes, clips, analytics, script, take, rigs and project conventions. Use [brief](assets/brief.md) for missing decisions. Ask only for information that changes the outcome and cannot reasonably be inferred. Clearly mark assumptions.
2. **Research before drafting.** Write a short plan with the question, sample, metric and disconfirming case. For format questions start with the bundled findings. For fresh performance claims use current evidence with source dates and denominators. Without it, propose a test. Do not fabricate a trend or promise followers.
3. **Work backwards.** Pick the last concrete image. Name the mistaken belief, the earlier fair clue, the cost and the choice. Write the simplest speakable version, then test the opening muted. Mark where each question is answered. A follow request must earn its place after the payoff.
4. **Direct the voice.** Follow [voice and sound](references/voice-sound.md). Record or time a scratch read if available. Otherwise label timing planned. For each spoken token specify delivery and visible behavior, including continued actions. Give breaths and silence their own space. Direct sentences as connected thoughts.
5. **Block the room.** Use [camera and continuity](references/camera.md) and [cast and world](references/cast-world.md). Draw a floor plan, place each actor and light, specify which surface can reveal what and keep ownership of props across cuts. Select an angle for a change of information, emotion or geography. A held shot can cover many words.
6. **Build the time map.** Follow [contract](references/contract.md). Divide the entire duration into adjacent shots. Add word spans, timed actions, mix keys, meaningful sound captions, exact contacts and a protected region for delicate lines. Test any surprise for spoilers in captions, shadows, water and mirrors.
7. **Compile and review.** Run the local checks below when supported. Watch or sample supplied footage before making visual claims. Check the opening, the frame before and after each contact, both sides of each reveal and the last held image. Do one muted pass and one listening pass if a render exists. Report what remains unverified.
8. **Deliver.** Lead with the clean script, story question and payoff. Supply the editable board, shot plan, timeline, subtitles, production cues and review link or file as available. Keep the dense rows in files. End with the single most useful next comparison and a failure signal. For a narrower request, deliver only that part.

## Local execution

For a ready-to-open demonstration, view the silent [Nepali mirror sequence](examples/review/review.html) or [English kettle scene](examples/kettle.html). For structured generation supply [board.schema.json](assets/board.schema.json) to a host supporting JSON Schema Draft 7. The compiler checks relationships across fields and frames that the schema cannot express. For a session change use [session.json](assets/session.json) as a handoff, without credentials.

Run from this skill directory with Python 3.9+ and a new, writable output path. The scripts use the standard library and make no network requests.

```sh
python scripts/board.py examples/mirror.json --check
python scripts/board.py examples/mirror.json --out my-review
python scripts/selftest.py
```

For a new board, copy the example into the working episode folder, replace all story data, then run the same commands with its path. [bridge.py](scripts/bridge.py) imports existing word maps and matches optional connector tools. [three-direction.mjs](assets/three-direction.mjs) takes an existing Three.js instance for blocking. When the package is inside a project with Three.js and Node 18+, run `node scripts/test-three.mjs` for optional rig and camera tests. Neither is required for prose.

If code execution is unavailable, use [the manual sheet](assets/manual.md). Deliver the same timing and evidence distinctions in text. Do not claim to have exported, measured, rendered, recorded, posted or validated anything you did not do.
