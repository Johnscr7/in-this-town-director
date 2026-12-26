# What the evidence changes in the edit

Research log · 26 December 2026 · English-language public examples and a Nepali production case. Public comparisons below are secondary data. The two local exports were inspected directly. No private analytics for these episodes were available in the supplied project. No audience outcome was measured here.

## 1. Compare like with like

[YTPuller Editorial, 13 December](https://ytpuller.com/blog/in-this-town-roblox-shorts) tabulated 20 English Shorts across five channels from captions and a 4 December 2026 public snapshot. Selection favored already popular videos and channels. It used one AI coder, approximate caption timing and some incomplete transcripts. This is a useful list of story structures. It cannot establish the camera, vocal delivery or an optimal length. I used the published table and transcript excerpts, without claiming to have watched those 20 videos.

| Within-channel contrast from that snapshot | Controlled approximately | What changes in our decisions |
|---|---|---|
| ItsGuestCap [ground](https://www.youtube.com/shorts/BVzb_90WD5A) and [mouth](https://www.youtube.com/shorts/PHJTWhxsvQc) | 137 vs 136 s, both coded at 75% for the reveal, uploaded six days apart. About 10.26M vs 3.30M views. | Even a near-match in length and twist placement leaves a roughly threefold difference. Never sell a timing formula. |
| Blocko [Off Switch](https://www.youtube.com/shorts/tR_CZjmaN0k) and [Fastpoke](https://www.youtube.com/shorts/wYHqkJD1Hx0) | Same creator, different lengths and series context. Coded turns at 61% and 27%. Both accumulated over 14M views. | An early discovery can open a second problem. Make room for consequences. |
| cannonanimates [tag](https://www.youtube.com/shorts/Miqjydp1ulM) and [clock](https://www.youtube.com/shorts/c3Ocbb3zMwo) | Same creator, 142 vs 133 s, coded at 98% vs 62%, roughly 5.51M vs 1.51M views. One caption track ends early. | A last-moment reversal exists too. Check if a first-time viewer can still explain it. No inference about which timing caused reach. |

In that sample, 17 openings used the town wording and the other three used a world framing. Fifteen singled out a protagonist. Eight endings returned to something planted earlier and three ended with explicit engagement requests. The naming criterion itself favors that opening. Neither an explicit CTA nor a cliffhanger was universal. English word density in these selections is a poor timing source for a Nepali performance. Use a read.

[Independent community notes on this format](https://github.com/laSenu/roblox-in-this-town/blob/main/references/viral_patterns.md), also present in the source project, report an early legible character in 11 of 12 high-like examples and 0 of 5 lower-like ones. The same notes report substantial camera motion in both groups. Sampling, labeling and exposure are uncontrolled. Like strata do not measure completion. Try a readable face against a legible impossible object. Keep a hold if the eyes are still discovering something. No copied code or media from that skill is needed.

## 2. What to measure

- YouTube [counts starts and replays](https://support.google.com/youtube/answer/10059070?hl=en) from 31 March 2025. [Analytics definitions](https://support.google.com/youtube/answer/12220281?hl=en) distinguish initial viewing choice, engaged views excluding loops and average percentage among engaged viewers. Never convert a public view count into a completion or replay rate.
- [Shorts discovery](https://support.google.com/youtube/answer/11914225?co=YOUTUBE._YTVideoType%3Dshorts&hl=en) describes multiple signals and audience matching. [Retention moments](https://support.google.com/youtube/answer/9314415?hl=en) can reflect skips, exits, revisiting or sharing. Test comprehension at a spike before describing it as delight. No retention curve means no claim about drop-off time.
- [Returning audience guidance](https://support.google.com/youtube/answer/10246996?hl=en) suggests recognizable formats and recurring people. Test a recurring witness or location. Check return behavior separately from subscriptions. No source supports forcing viewers to follow.

## 3. Case audit of दुई घाम

I used the supplied script, camera and mix code, two decoded exports, production frame sheets, timing data and project vocal notes. Both exports are 1080 × 1920, 2,436 frames at 30 fps, 81.2 s. The script has ten passages and the word map has 181 entries. Its boundaries are estimated from token weights and energy dips. The English reference analysis reports 52 detected intervals. A detected interval is not automatically an intended edit.

| Sample / cue | Observed | Reusable direction |
|---|---|---|
| 1.20 s in both exports | The two bright discs dominate the street above small witnesses. | A clear anomaly can lead. Test against a face-first version before preferring either. |
| 36.55 and 39.60 s | V1 shows red footwear. V2 has cut to the bright discs after 36.43 and 39.27 heel cues. The newer camera, growth curve and sound share an event list. | A contact can trigger a consequence in a different shot. Preserve the event when retiming the words. |
| 45.40 s | Both hold the child's hopeful face. The revised mix pulls the background back. | Let the audience live briefly inside her mistaken reading. |
| 57.40–58.96 s, heel at 59.08 s | The newer non-dialogue layer has zero samples above digital silence in the interval before the heel. | A single sound can mark the decision. Do not add an impact to every stressed syllable. |
| 63–72 s, 76.80 s | The earlier open mouth and covered eyes acquire a second meaning. The lights resolve into a truck. Both sampled endings isolate the red shoe. | Revisit the same witnesses. Reuse the signature object to show absence. |

**Level check.** I decoded both masters to mono float at 48 kHz and computed RMS in identical windows. For the new pre-master non-dialogue WAV I used signed 16-bit samples divided by 32768. Formula in dBFS is 10 log10(mean(sample²)). Values rounded to 0.1 dB. The masters include dialogue, encoding and dynamics. Do not subtract the master columns to estimate music gain.

| Seconds | V1 full | V2 full | V2 non-dialogue |
|---|---:|---:|---:|
| 0–3 | −14.6 | −14.6 | unmeasured |
| 36.50–40.33 | −13.9 | −13.8 | −27.2 |
| 44.99–46.48 | −13.6 | −14.2 | −56.3 |
| 48.50–52.80 | −13.3 | −14.1 | −25.5 |
| 57.40–58.96 | −16.1 | −16.3 | silent |
| 76.45–77.94 | −19.6 | −19.7 | silent |

The 29.1 dB difference between the first build window and the embrace describes different content as well as automation. It is not a recommended gain setting. The production log also documents a visible pose jump repaired with a blend. Test contact and continuity on both sides of transitions, especially after replacing a take.

Local provenance for a user with the original workspace — `docs/frames.jpg`, `docs/opening.jpg`, `docs/performance.md`, `docs/render.md`, `docs/levels.json`, `voice/script.json`, `src/{film,master,cast}.js`, `src/{timing,steps}.json`, `tools/mix.py`, `output/Dui-Ghaam{,-v1}.mp4`, `.work/bed.wav`. Raw media and models are intentionally outside this package.

## 4. Where craft guidance comes from

| Source | Scope and application |
|---|---|
| [Magliano & Zacks, 2011](https://onlinelibrary.wiley.com/doi/10.1111/j.1551-6709.2011.01202.x) | Action breaks strongly influenced perceived event boundaries in a narrative film study. Carry a hand action across a cut to connect angles. Use an action break to mark a new event. Shorts performance was not tested. |
| [Reframing Cinema, editing](https://pressbooks.pub/reframingcinema/chapter/editing/) and [Lasseter, 1987](https://users.cs.northwestern.edu/~animation/Lasseter_1987.pdf) | Screen geography, matched looks and action, staging, anticipation, arcs and overlap supply craft vocabulary. No fixed shot interval follows. |
| [Banse & Scherer, 1996](https://pubmed.ncbi.nlm.nih.gov/8851745/) and [speech prosody review](https://pmc.ncbi.nlm.nih.gov/articles/PMC5099784/) | Acted emotions and context-sensitive perception support coaching groups of cues across a phrase. Neither gives a pitch target for a Nepali speaker. Compare takes by intent and intelligibility. |
| [Torcoli et al., 2019](https://aes.org/publications/elibrary-page/?id=20711) and [AES on speech masking](https://aes.org/resources/audio-topics/loudness-project/dialogue-intelligibility/) | Documentary listening preferences varied among 22 participants. Remove competing material, audition on the delivery device and tune by ear. The grief treatment here is a creative choice. |
| [W3C captions](https://www.w3.org/WAI/media/av/captions/) and [Devanagari layout](https://www.w3.org/International/ilreq/devanagari/) | Include necessary non-speech meaning, correct automatic text and preserve orthographic units. Proofread the rendered line, including marks. |
| Three.js [objects](https://threejs.org/docs/pages/Object3D.html), [camera](https://threejs.org/docs/pages/PerspectiveCamera.html), [quaternions](https://threejs.org/docs/pages/Quaternion.html), [reflector](https://threejs.org/docs/pages/Reflector.html) | Local transforms, radians, vertical field of view in degrees and reflected-camera rendering inform implementation. A story mirror showing yesterday requires a different scene state. |
| [Agent Skills specification](https://agentskills.io/specification), [Claude Code](https://code.claude.com/docs/en/skills), [Claude ZIP layout](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) | A single named directory with SKILL.md and relative resources is portable across supporting hosts. Tool authorization and execution still depend on the host. |

All example dialogue, timings, thresholds for creative review and camera coordinates in the companion materials are original production proposals. They are separate from the measurements above.
