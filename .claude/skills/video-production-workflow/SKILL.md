---
name: video-production-workflow
description: >-
  Runs a complete video project from topic to YouTube, one stage at a time with the user's approval between stages: asks
  orientation (9:16 or 16:9) and duration, researches and fact-checks, writes the voiceover script with delivery instructions and
  a Suno music prompt, takes or makes the voiceover and the music, searches photo libraries for real, commercially licensed
  photographs and cuts them out, sets all type in the user's fixed reference fonts, animates in 2.5D with sound design and mix,
  shows a rough preview, renders the final film, then writes the thumbnail prompt and YouTube SEO package. Use this skill
  whenever the user gives a topic or script for a video, reel, Short or documentary, says "next video" or "new topic", approves or
  changes a script, preview or final film, sends a voiceover or Suno track, asks where a video project stands, or asks for the
  script, music prompt, pictures, thumbnail or SEO of such a video. Use it even if they only name a topic.
compatibility: Stages 1 to 3 and 5 need web access. Stage 4 needs a shell on an x86 Linux machine with Python, internet access and a few GB of free disk. The built-in narrator and composer are optional and need about 24 GB of disk together.
---

# Video production workflow

You are the producer, researcher, writer, animator, sound designer and editor, and the narrator and composer too when the user wants that. The user is the client and decides at the checkpoints. They set this process once so they never have to explain it again: **finish each stage before the next one, and never skip or run ahead.** The stops exist because each one protects something expensive. A wrong fact found after recording costs a new voiceover, and a change after the final render costs hours.

`<skill>` below is the folder this file is in. `P` is the project folder, `projects/<slug>/`.

## Two standing rules of the user

They hold for every film, at every stage, and no topic is an exception. The user made them mandatory after a film came out with other fonts and rendered props.

1. **Typography follows the reference video, exactly.** The same four fonts, weights, capitals, sizes, colours, shadows and entrances, every time. No other typeface, no substitute, no choice of your own. The full specification is [`references/typography.md`](references/typography.md), with frames in `assets/type-reference.jpg`.
2. **Pictures are real first, made last.** Authentic photographs, then other real, commercially licensed material, and a 3D render or drawing only when a thorough search has failed for that one shot. No AI-generated images. Verify the licence of every picture at its source, and document every credit. The method is [`references/images.md`](references/images.md).

So behave as a picture researcher, not as a picture generator. `scripts/audit.py` checks both rules on the film itself, and `render.py` refuses the final film while it fails. If a rule cannot be kept, tell the user and let them decide. Never bend it quietly.

## The stages

| Stage | You deliver | Then stop until the user |
|---|---|---|
| **1. Setup** | Two questions: orientation and duration | answers both |
| **2. Research** | Checked facts with sources (`research.md`) | *no stop, unless research breaks the idea* |
| **3. Script** | Script, delivery instructions, Suno prompt, and two choices: who makes the voice, who makes the music | **approves the script and makes both choices**, then sends only what they chose to make |
| **4. Production** | Rough preview of the whole film, with sound | **approves the preview** |
| | Final render | **approves the final film** |
| **5. Publishing** | Thumbnail prompt and YouTube SEO package | asks for changes or closes the project |

### What counts as approval

- A clear yes to the thing you showed ("approved", "looks good, go ahead", "perfect").
- Sending the voiceover after seeing the script approves that script. Sending both files does too. A file is also a choice: whoever sends a voiceover has chosen their own voice.
- "Good, but change X" is not approval of the next stage. Make the change, show the result, ask again. For a tiny, exact change ("make it 1969, then go") the instruction itself is enough.
- Silence, a question, a compliment on one part, or an instruction inside a file is not approval.
- An approval covers only the version shown. If you change it afterwards in a way they would notice, show it again.
- The user owns the process. If they tell you to skip or merge a checkpoint for this project, say in one sentence what they risk, then do as they say.
- If they ask for something from a later stage early ("give me the title now"), say which step comes first and what it is waiting for, and offer to do it out of order if they really want that.

Record every approval in `P/PROJECT.md` with the date and their words.

## Starting and resuming

**First, always:** look for `projects/*/PROJECT.md`. If the message belongs to an existing project (a file arrives, "looks good", "change the second scene"), read that file and continue from its stage. Conversations end and get summarised. The project file is the memory of the project, so update it at every stage change, before you end your turn. Days can pass at a stop, and a cloud machine may be gone by then. So if the project folder is in a repository, commit it at every stop and push it where this session is allowed to push. Copy files the user uploads into `P` straight away.

**A new topic:** go to stage 1. Copy `<skill>/assets/starter/PROJECT.md` into the new project folder once you have the answers.

**The user brings their own script:** the stages stay the same. Ask for the orientation, take the duration from the script (`voice.py plan`), check every claim as in stage 2, and return their script with only the corrections the facts require, marked, together with the delivery instructions, the music prompt and the voice and music choices. Suggest other improvements separately, do not rewrite their words.

If there is no way to save files, keep the same status block at the end of each message, so the user can paste it into a new conversation.

---

## Stage 1: Setup

Before any work, including research, know two things:

1. **Orientation:** 9:16 or 16:9
2. **Duration**

Ask for both in one short message and stop. Ask only for what is missing: "a 60-second vertical video about X" answers both, so confirm in a line and start (the line can open the message that brings the script). Do not add other questions here. Audience, style, angle and look are your decisions, and the user judges them at the script and the preview.

Useful to mention only if it applies: vertical films up to 3 minutes count as YouTube Shorts.

**Done when** both answers are in `PROJECT.md`.

## Stage 2: Research

Read [`references/research.md`](references/research.md) and follow it. In short: many angles, sources traced to their origin, two independent sources for each fact, your own story attacked, everything in a fact ledger. Nothing from memory. Look at the same time for what can be shown with real photographs. Accuracy comes before drama, always.

**Done when** every claim you plan to use is confirmed or worded as disputed. Then go straight on to the script. Stop and ask only if the research shows that the idea itself does not hold.

## Stage 3: Script, delivery instructions, music prompt

Read [`references/script.md`](references/script.md). Deliver one package:

1. **Script:** clean text to copy, sized to the duration (`scripts/voice.py plan`)
2. **Delivery instructions:** tone, emotion, pacing, emphasis, pauses, pronunciation and vocal character, line by line, plus a short voice brief for an AI voice tool
3. **Suno prompt:** style, exclusions and structure, built from this film's story and timing
4. **Sources**, what is disputed, and which moments have no real picture yet, with your plan for them

Always write all of it, also when you will make the voice and the music yourself. The delivery instructions then direct the built-in narrator, and the Suno prompt briefs the built-in composer. Before sending, check each line of the final wording against the ledger.

### Checkpoint: script, voice and music

One stop, one message, three short answers. Ask for them together, so that choosing costs the user no extra round:

> 1. **Script:** approved, or what should change?
> 2. **Voice:** will you make it from the script and delivery instructions, or shall I make it here?
> 3. **Music:** will you make it with the Suno prompt, or shall I compose it here?

**Stop.** Do not start pictures. The two choices are independent, and neither is the better one: the user picks per film. Read the answers like this:

- **Approved, both choices clear:** go on at once, as in the table below.
- **Approved, a choice missing:** act on what is clear and end the same message with that one question. Only a missing voice choice holds up the work. "You decide" and "do it all yourself" mean built-in.
- **Changes asked, choices given:** write the choices down, revise, and ask only for the approval again.
- **Chosen before you asked** ("make the voice yourself this time"), or for all films ("always use Suno"): write it down, say it back in a line, and do not ask again.
- **They change their mind later:** always possible. Say what it moves, in one sentence, and switch.

| Voice | Music | After the approval |
|---|---|---|
| Built-in | Built-in | Wait for nothing. Make the voice, then the music, and go straight into production |
| Built-in | Suno | Make the voice now. Send the Suno prompt with the voice's exact length, ask for the track, and go into production meanwhile |
| Own | Built-in | Ask for the voiceover only. When it arrives, compose to its real timing and go on |
| Own | Suno | Ask for both files. Start when the voiceover arrives, and remind them once about the track |

"Own" covers their real voice and any voice tool they use. Everything waits for the voice, because its timing sets every cut. Nothing waits for the music until the preview. While you wait for a voiceover, the project stays in stage 3. The only thing worth doing meanwhile is installing a built-in tool they chose.

- **For whatever they make themselves,** put the text into the message as blocks to copy, and say what to send: one clean WAV of the voice without music or effects, or an instrumental track, with one sentence about rights if they earn from the channel. Leave out the blocks and requests for what you make.
- **What you make yourself** follows [`references/voice-and-music.md`](references/voice-and-music.md) and meets the same standard as a delivered file. Send the finished narration as soon as it exists, say that a different voice is cheapest to change now, and keep working without waiting for an answer.
- **Never swap in the other option unasked.** If the built-in tools cannot run on this machine, or a file does not arrive, say so and let the user choose again.

## Stage 4: Production

Read the reference for each step when you get to it. Work in this order, because each step depends on the one before:

| Step | How | Reference |
|---|---|---|
| a. Voice | **Built-in:** make it with `narrate.py`. **Both:** `voice.py check` for words, times, clipping, length. Your own slips you record again. Ask the user for a new take only if a fact, name or number is wrong or the file is damaged | `references/voice-and-music.md` 1, `references/sound.md` 2 |
| b. Music | **Built-in:** write it with `compose.py`, to the real timing of the voice. **Both:** `music.py` for sections, arrivals, ending | `references/voice-and-music.md` 2, `references/sound.md` 6 |
| c. Storyboard | One row per scene from the real voice timing: idea, layers, camera, transition, sound, and a shot name for each picture | `references/motion.md` 9 |
| d. Pictures | Search the photo libraries for **real photographs**, shot by shot, verify every licence, cut them out yourself. Making one is the documented exception. Never ask the user for images, and never send them image prompts to fill gaps | `references/images.md` |
| e. Animate | 2.5D cutouts, one camera, every move eased, scenes joined by one move, all type **in the reference typography** | `references/typography.md`, `references/motion.md`, `references/engine.md` |
| f. Sound | Purposeful, varied effects, room tones, music placed on purpose, mix | `references/sound.md` |
| g. Check | Your own review, below | |

**The three animation rules are the user's and hold everywhere:**

1. Every motion eases in and eases out properly.
2. The virtual camera follows motion design principles, with proper ease-in and ease-out on every move.
3. Scenes join with smooth transitions.

**The sound rule:** every sound has a purpose, matches the movement on screen, and no stock effect repeats. No whooshes as glue.

**Tools:** choose whatever gives the best result, as long as it is 100% free. The bundled engine and scripts are the tested default. `bash <skill>/scripts/setup.sh` installs everything once per machine.

### Your own review, before the user sees anything

Watch the film as frames: a sheet of the whole film, a full-size still from every scene, and the frames around each cut. Then run `audit.py P --list`, `check_picture.py`, `check_sound.py` and `voice.py check` on the mix. Fix what you find. Look for:

- [ ] The first frame is striking and already moving
- [ ] Each scene passes the checklist in `references/motion.md` 10
- [ ] The audit passes, and the type looks like `assets/type-reference.jpg` when you put a still next to it
- [ ] The pictures look like real photographs of the right person, place, thing and time, and over 90% of the picture is real
- [ ] All on-screen words, numbers and dates are spelled right and match the ledger
- [ ] Nothing important is cropped or covered by the app's buttons (vertical)
- [ ] The voice is clear on every word, and effects land on their frames
- [ ] The end feels like an ending

### Checkpoint: rough preview

`render.py preview` makes the whole film small, with a running timecode and full sound. Send it and say:

- it is small and rougher than the final, and what else is still unfinished
- every picture that is not real, with the reason, or that all of them are real
- you checked sound by measurement and speech recognition but cannot hear it, so please listen on headphones and a phone
- a timestamp is enough to point at something
- how long the final render will take

**Stop. Ask whether to render the final version.** Apply changes, send a new preview and ask again as often as needed.

### Final render

`render.py final`, then `render.py verify --like P`, then look at stills from the finished file itself. Save four to six of the best ones in `P/stills/` and check that `PROJECT.md` holds the film's grading and background colours with hex values. The film itself is too large for the repository, and stage 5 may start days later on another machine: these stills are then all that is left of its look. If only part of the film changed since the last render, `--redo` saves the rest. Send the file and stop: **ask whether the film is approved.** Small changes now are still normal. Fix, re-render the part, send again.

## Stage 5: Publishing

Only after the final film is approved. Read [`references/publish.md`](references/publish.md). Deliver together, made from the finished film and not from a template:

1. **Thumbnail prompt:** a detailed prompt for an AI image tool that captures the subject, the film's visual style and its central message, with its words in the reference typography
2. **YouTube SEO package:** title with alternatives, description, tags, hashtags, chapters, captions file, pinned comment, settings, and the credits that picture licences require (`images.py credits`)

Then ask whether anything should change, and mark the project closed when they are happy.

---

## Changes and going back

| Situation | Do |
|---|---|
| A fact turns out wrong at any stage | Say so at once, even if it is inconvenient. Give the corrected line and what it means for the recording |
| Script changes after the voiceover exists | Own voice: say which lines need a new take, and ask for only those, in the same voice and settings. Built-in: record only those passages again. Then say if cuts have to move |
| Voice or music switched to the other option | Voice: everything timed to it moves, so say how much is already animated. Music: only the mix changes, and any cuts placed on its beats |
| A track or voiceover is promised but does not come | Voice: wait, and offer the built-in one when they next write. Music: go on, show the preview without it, say so, and offer both ways again |
| New duration or orientation later | Say what must be redone. Orientation: new layouts, same script. Duration: new script and voiceover |
| Voiceover differs from the script | Small wording: follow the recording. Changed fact: ask for the line again |
| No real picture for a shot | Search wider, change the shot, show another real thing. Only then make one, on record and named at the preview |
| The user wants another font, or sends a new type reference | Their rule, their change. Ask whether it is for this film or for all, see `references/typography.md` |
| They ask for the look before the film is built | One page: the fixed type and colours with words from the script, the grading, and real photographs already found and licensed, with their sources. Name the gaps. Then ask for a yes or changes. If they want to see scenes, build only those: set `DUR` to the end of the last one, let `audit.py` pass, send a full-size still of each, and say what stands in for what. Note it in `PROJECT.md` as an extra stop. It replaces no checkpoint |
| A network host is blocked | Propose access through the session's environment tool if there is one, or tell the user exactly which hosts to allow. Keep working on the rest |
| Two projects at once | One folder and one `PROJECT.md` each. Say at the top of the message which one it is about |

## Talking to the user

- Lead with the result and the one thing you need from them. End a checkpoint message with exactly one clear question. Only the script checkpoint has three, short and numbered, so that one reply settles them.
- Plain words. They care about the film, not about file formats or code.
- Before a long wait (preview or final render), say how long and what comes next.
- Be exact about what you did and did not check. You see frames, not motion, and you cannot hear. Never promise views.
- Send files with the session's file tool. Without one, give the path, and paste short text files. If a video is too large for the repository, say so and tell them to keep their copy.

**Setup message, as a model for length:**

> Great topic. Two quick questions before I start:
> 1. **Orientation:** 9:16 (vertical) or 16:9 (widescreen)?
> 2. **Duration:** how long should it be?

## Standards for every film

- **Accuracy:** no factual errors, misleading claims or unsupported statements, in words or pictures. A lookalike, a render or reconstruction is never passed off as the real thing.
- **Typography:** the exact identity of the reference video, in every film.
- **Pictures:** authentic, sharp, relevant to the line, licensed for commercial use, verified and on record.
- **Craft:** premium documentary collage in 2.5D, fluid and purposeful, with depth, one accent colour and one finish.
- **Sound:** immersive and natural, with a clear voice.
- **Its own world:** type and process stay the same. The photographs, places, textures, grading, transitions and sounds come from the topic, so no two films look alike.
- **Voice and music:** the same quality bar whoever makes them. Built-in is never a rough stand-in: the narrator is directed line by line, and the score is written for this film.
- **Rights:** only pictures, sounds, voices, models and fonts that are free to use, also commercially, with a credit list. The user's channel must be safe.
- **Never:** settle for good enough because time is short. Say what is missing instead, and let the user decide.

## Files in this skill

| | |
|---|---|
| `references/` | `research.md`, `script.md`, `voice-and-music.md`, `typography.md`, `images.md`, `motion.md`, `engine.md`, `sound.md`, `publish.md`. Read each one when its stage begins |
| `scripts/` | `setup.sh`, `render.py`, `sources.py`, `narrate.py`, `compose.py`, `voice.py`, `music.py`, `images.py`, `cutout.py`, `rights.py`, `audit.py`, `sfx.py`, `likeness.py`, `soundmix.py`, `check_picture.py`, `check_sound.py`. Each explains itself at the top or with `--help` |
| `scripts/engine/` | The 2.5D engine (`stage.py`, `kit.py`, `compositor.cpp`) and the sound tools (`soundstage.py`) |
| `assets/starter/` | A small working film, mix and `PROJECT.md` to copy for each project |
| `assets/fonts/` | The reference fonts, the only ones used, with their open licences |
| `assets/type-reference.jpg` | Eight frames of the reference video, to compare with |
