# Board contract · version 1

Use [mirror.json](../examples/mirror.json) as a complete input and [its generated timeline](../examples/review/timeline.csv) to see the output. Work on a copy. All text is UTF-8. This compiler targets one spoken stream, whole-number frame rates and episodes up to one hour. For true overlap, fractional frame rates or a multilingual caption package, use separate native editor tracks and retain their timebase. Do not silently round a project's fps.

The [Draft 7 schema](../assets/board.schema.json) describes the machine-readable shape. If the host cannot accept tuple arrays or schema references, write JSON from the example and rely on the local compiler. Keep `examples/mirror.json` unchanged for self-tests.

## Build the input

1. Set `title`, `language`, `fps`, `frames`, `timing`, `source`, `research`, `setPlan` and `cast`. The last is a dictionary of character ID to visual and performance notes. State the actual comparison or evidence gap in research. The floor plan should specify units, axes, entrances and light.
2. Use zero-based integer frames. Every interval [in,out) contains in and excludes out. At 30 fps a shot [60,90) contains frames 60–89. The following shot starts at 90. Convert seconds to the nearest frame once, with halves up. Keep original samples or seconds for the audio editor. Anchor shared times to the same frame.
3. Pick the least certain applicable timing label. **planned** means invented rehearsal durations. **estimated** means projected or approximate cue times, even if a recording exists. **aligned** means matched against a take by a tool. **verified** means checked against the final edited performance by listening and inspecting sync. Supply the basis in source. The compiler cannot prove a label.
4. `lines` is an ordered array. A line has `speaker`, `intent`, and `words`. Each word is `[in,out,"token","delivery","gesture"]`. Keep punctuation attached. Each line creates one subtitle from its first onset to its final end. Separate lines before a revelation even if the words form one sentence. A phrase can continue across a shot change. Gaps create explicit no-speech rows. Add a timed acting event for specific behavior in silence. Delivery and gesture notes may sustain a phrase. Do not force a fresh accent or pose on every word.
5. `shots` must cover [0,frames) exactly once. Each shot has a unique string `id`, `in`, `out`, `frame` (shot size and purpose), `from`, `to`, `ease`, `focus`, `action`, `set`, `light`, `reflection` and `cut`. Give visible details. Say what stays still and why a surface does or does not show the clue.
6. A camera vector is `[eyeX,eyeY,eyeZ,aimX,aimY,aimZ,verticalFovDegrees,rollDegrees]`. Y is up. Keep the eye off the aim point and avoid an exactly vertical view with this helper. Use `hold` with identical vectors, `linear` or `smooth` (smoothstep). The endpoint is reached on out−1. Roll is an unwrapped local Z angle after looking at the target. The compiler samples straight paths. Split arcs into pieces or supply custom rendering code and disclose any divergence.
7. `mix` is a strictly ordered list of `[frame,scoreDb,roomDb,fxDb]` starting at 0 and ending at frames. Values are relative trims in dB on prebalanced stems. Zero is unity. JSON null is mute. Gain is interpolated linearly in amplitude. Voice is separate. A change starts at the previous key, so add a plateau key before a delayed fade. Supported trims are −120 to +24 dB. Preview levels, including positive trims, before using them.
8. `events` entries are `[start,peak,end,"kind","what happens"]` with peak inside the span and kind one of `act`, `focus`, `light`, `fx`. Include the effect tail. The timeline splits out the peak frame. Describe actual audio for fx only. `quiet` holds `[in,out,"why protected"]` for strict room-and-speech-only intervals. Both score and FX must be muted throughout, including tails. For a low underscored passage use ordinary mix keys, leaving it out of quiet. Both arrays may be empty.
9. Optional `soundCaptions` holds `[in,out,"[meaningful sound]"]` in gaps. For a sound concurrent with speech, edit a combined accessible subtitle in a separate copy after export. The single-track compiler rejects overlapping captions.

Give separate peaks to separate contacts even when they share one motion. In [the kettle scene](../examples/kettle.json), the plate crosses the centre at frame 36, Jo catches it at 45 and Dad releases it at 53. Separate act events make all three visible during review.

## Compile or change a take

```sh
python scripts/board.py episode.json --check
python scripts/board.py episode.json --out review-v1
python scripts/bridge.py words timing.json --fps 30 --timing estimated --out imported.json
python scripts/bridge.py words recorded.json --fps 30 --timing aligned --compare episode.json --out changes.json
```

The importer accepts a JSON list of `[startSeconds,endSeconds,token,passage,phraseIndex]` (last two optional, as in the source project's `src/timing.json`), or objects with `start`, `end`, `word` in a list or `{"words":[...]}`. Convert provider-specific ticks, offsets and units first. It preserves gaps, rejects overlaps and flags words shorter than a representable frame. It does not transcribe audio. The compare command matches ordered tokens after Unicode normalization, including punctuation. It stops on a mismatch. Never silently transplant a different take.

For example, if the onset of माला shifts from frame 388 to 396, move the end of shot E, start of F and the reveal event together. Inspect the preceding pause and next consonant. Decide whether the next shot moves too. Preserve an intentionally locked ending by editing elsewhere. Update the words, mix and other dependent anchors, then recompile in a fresh folder. A delta report never modifies the input.

## Read the result

- `review.html` opens locally, with no server or external media. Jump by phrase or shot, step a frame or play the silent cue sheet. All displayed times are relative to frame zero.
- `recording.txt` contains the spoken words, one caption phrase per line. Read across breaks that belong to the same thought. `words.csv` includes speaker, intent and delivery. IDs like L2W1 are occurrence-based within this revision.
- `timeline.csv` subdivides at every whole second, word boundary, cut, caption change, event edge, peak, mix key and protected interval. Camera and trim endpoints are for the first and last included frame. A word may appear in several rows. Use its ID to deduplicate. `shots.csv` carries the full shot list. Formula-like text is escaped in CSV for spreadsheet import. The JSON preserves the original.
- `captions.srt` contains rounded millisecond ranges. Inspect word accuracy, caption speed, line breaks and any missing audio description manually. `board.json` is the full input snapshot. `handoff.json` supplies provider-neutral requests. `report.json` records coverage and unverified items.

A validation error exits with code 2. Fix the named location before exporting. Empty output directories are allowed. Nonempty directories and existing bridge output files are protected. No script records audio, sends files, renders video or measures audience behavior.
