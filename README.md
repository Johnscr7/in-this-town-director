# In This Town Director

Turn a strange town rule into a narrated 3D short. This [Agent Skill](https://agentskills.io/specification) helps Claude and compatible agents write the script, plan the shots and give each word or pause a performance, camera and sound cue.

**[Download the skill ZIP](https://github.com/Johnscr7/in-this-town-director/releases/latest/download/in-this-town-director.zip)** · [Read the directing workflow](SKILL.md) · [Explore the Nepali example](examples/mirror.md) · [Review the research](references/findings.md)

![The Nepali mirror story at frame 245. The actress holds still as the score and sound effects fall silent.](docs/storyboard-review.png)

In *ऐनाभित्र* (*Inside the Mirror*), mirrors show yesterday. At frame 245, Mina says one word, “ऐनाभित्र।” Her hand finds her loose hair. The camera holds on her profile. Only her voice and the distant room remain.

## Install

**Claude** — Download the attached `in-this-town-director.zip` from the [latest release](https://github.com/Johnscr7/in-this-town-director/releases/latest). Upload it as a custom skill and enable it. The release asset contains a single folder with `SKILL.md` and its supporting files.

**Claude Code** — From your project directory, clone the skill into a new project-local folder. Access to this private repository requires an authorized GitHub account.

```sh
git clone https://github.com/Johnscr7/in-this-town-director.git .claude/skills/in-this-town-director
```

**Other agents** — Extract the release into the host's skills directory. If the host lacks automatic skill discovery, point it to [SKILL.md](SKILL.md) and keep the relative file layout intact.

## Try a first episode

> Use In This Town Director. In this town, every apology turns into a paper bird. Write a 30-second Nepali story with one visible clue and a quiet ending. Give me clean recording copy, a timed board and a sound plan. Mark the timing as planned until we have a voice take.

To explore an existing board, open either HTML file locally after extraction. The silent viewer lets you jump by shot or phrase and step through the proposed direction one frame at a time.

| Story | Length | What to inspect | Local preview |
| --- | ---: | --- | --- |
| [ऐनाभित्र](examples/mirror.json) · Nepali | 24.5 s | A reflected hand, a delayed reveal and a protected pause | `examples/review/review.html` |
| [Half a Sandwich](examples/kettle.json) · English | 8.8 s | A kettle exposes a lie. The last gesture answers it. | `examples/kettle.html` |

## Compile a board locally

Run these commands from the skill directory with Python 3.9 or later. The Python tools use the standard library and work offline. Use a new or empty output directory.

```sh
python scripts/board.py examples/mirror.json --check
python scripts/board.py examples/mirror.json --out my-review
python scripts/selftest.py
```

Open `my-review/review.html`. The same folder contains the recording copy, subtitles, shot and word sheets, a [detailed timeline](examples/review/timeline.csv), an editable board, a connector handoff and a validation report. The compiler checks timing, camera data, caption collisions and protected audio intervals. Final framing and speech sync still need review with the footage and recording.

## Adapt the skill

| Task | Start here |
| --- | --- |
| Choose a hook, plant a clue and write the ending | [Story guide](references/story.md) and [episode brief](assets/brief.md) |
| Plan motion, reflections, character rigs and surroundings | [Camera](references/camera.md), [cast and world](references/cast-world.md) and [Three.js helpers](assets/three-direction.mjs) |
| Direct delivery, captions and music fades | [Voice and sound](references/voice-sound.md) |
| Import a word map or compare a new take | [Board contract](references/contract.md), [schema](assets/board.schema.json) and [bridge](scripts/bridge.py) |
| Use optional connectors | [Capability guide](references/connectors.md) and [tool registry](assets/connectors.json) |
| Compare two edits | [Research plan](references/research-plan.md), [testing guide](references/testing.md) and [worksheet](assets/comparison.csv) |

Connector access depends on the host and its permissions. The local tools prepare handoff files without making network calls. Keep recordings, private analytics and credentials outside version control.

## Maintain the package

The [validation workflow](.github/workflows/validate.yml) runs the Python tests, checks both examples against their saved outputs and exercises the optional Three.js camera and rig helpers. To run the 3D checks locally, make Three.js 0.180.0 available to Node.js 18+ and run `node scripts/test-three.mjs`.

Build the installable archive from a committed revision with Git. This command excludes repository documentation, screenshots and development settings.

```sh
git archive --format=zip --prefix=in-this-town-director/ --output=in-this-town-director.zip HEAD SKILL.md agents assets examples references scripts
```
