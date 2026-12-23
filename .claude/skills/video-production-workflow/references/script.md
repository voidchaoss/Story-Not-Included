# Stage 3: Script, delivery instructions and music prompt

Three things go to the user together, with two choices, and then the work waits for approval. The voice and the music are made from this package, by the user or by the built-in tools. Neither has you in the room to explain, so it must answer every question a voice actor or a composer would ask.

## Contents
1. Length
2. Writing the script
3. Accuracy pass
4. Delivery instructions
5. Suno prompt
6. What to send
7. Revisions

## 1. Length

Natural narration in this style runs at about 134 to 185 words a minute. Plan with 150, and leave 8 to 12% of the time for pauses.

| Film | Words |
|---|---|
| 30 s | 63 to 72 |
| 60 s | 125 to 145 |
| 3 min | 375 to 435 |
| 5 min | 630 to 720 |
| 10 min | 1,255 to 1,445 |

Put only the spoken words in `script.txt`, one phrase per line, then run:

```bash
python scripts/voice.py plan projects/<slug>/script.txt --seconds 60
```

When the pauses are written, add them up and run it again with `--pauses`, because directed pauses often come to more than the 10% it assumes. Add `--times` to see when each line starts, for the direction table and the Suno structure. Aim for the middle of the range it prints. Settle the length before you send the script: once it is approved and recorded, the film is as long as the voice. A minute holds about 12 to 16 short lines and as many facts, so choose the facts before you write instead of trimming a long draft.

A calm or dramatic voice needs fewer words. Set `--wpm` to match the pace you ask for.

## 2. Writing the script

| Beat | Share | Job |
|---|---|---|
| Hook | first 5 s at most (15 s in a long film) | A contradiction, a question or a strange fact. True, and kept by the end |
| Anchor | 10% | A date, a person, a place |
| Object or mechanism | 25% | One concrete thing we can show and move |
| Turn | 20% | What went wrong, or surprised everyone |
| Proof | 15% | A number, a document, a consequence |
| Meaning | 15% | What it says about people |
| Callback | 5 to 10% | The opening image again, now understood differently. Often the last line |
| Call to action | last 2 to 3 s, optional | Built from the same visual world |

This is a shape, not a form to fill in. A film over 3 minutes repeats object, turn and proof in chapters. Each chapter opens a new question before the last one is fully closed.

- Try at least three hooks and keep the one that is most surprising and still exactly true. Patterns: *Everyone knows X. Almost no one knows Y.* / *What if [a feeling] could become [a thing]?* / *Most [things] come from A. This one came from B.*
- **End late.** Resolve the tension as close to the last word as possible. The usual weak ending answers the question and then explains it for two more lines. Meaning can come before the final beat, or be left to the viewer.
- Write for the ear: short sentences, one idea in each, everyday words, no brackets, no lists. Read it aloud in your head and cut every word that is not missed.
- Prefer nouns that can be cut out and verbs that can be animated. Write the picture beside each line, one that exists as a real photograph. If a line has no picture, rewrite it.
- Mark one word per line that carries the emphasis. It will get the accent colour and the big move.
- Vary the rhythm: a long sentence, then a very short one.
- Avoid the phrases that make narration sound machine-written: "in a world where", "little did they know", "it's not just X, it's Y", "let's dive in", "a testament to".

## 3. Accuracy pass

Go through the finished script line by line and write the fact number from `research.md` next to each claim. A line without a number is opinion, or it is cut. Shortening often breaks facts ("the first computer" for "one of the first computers"), so check the final wording and not the draft. Also check what a listener would *conclude* from a line, because a true sentence can still mislead. Figures of speech count too: "the thread held" is fine when the ledger shows what held and why, and wrong when it only sounds good. Note such lines in the ledger under "Wording to be careful with".

## 4. Delivery instructions

General directions such as "engaging and dynamic" help nobody. Say what to do on which line. Cover all seven:

| | What to give |
|---|---|
| **Vocal character** | Man, woman or either, age range, warmth, texture, accent if it matters, who they are talking to. One sentence of image: "someone telling a friend a secret across a kitchen table" |
| **Tone** | Overall, and where it changes |
| **Emotion** | Beat by beat, with the line where each shift happens |
| **Pacing** | Words a minute overall, which lines are slower or faster, and the target length |
| **Emphasis** | The one word per line to lean on, and how: slower, lower, quieter or louder |
| **Pauses** | Where and how long, in seconds. A pause before a reveal, a longer one after it |
| **Pronunciation** | Every name, place, term, number, year and abbreviation, spelled as it sounds: "Raytheon: RAY-thee-on". Say how years and numbers are read. If no source gives the sound of a name, write the natural reading and say it is not confirmed |

Also give a **short voice brief** (2 to 3 sentences) to paste into an AI voice tool's style box. The user picks the tool, so keep it general and explain how to use pauses if the tool ignores marks: full stops, line breaks or separate takes.

Recording notes: one file, WAV at 44.1 or 48 kHz if the tool offers it, voice only, no music, no effects, about half a second of silence at each end.

If you make the voice yourself, the same table becomes the directions in `voice.txt` (`voice-and-music.md` 1), so write it just as carefully.

## 5. Suno prompt

Always write it. If the user chooses built-in music, it is the brief for `music.txt` (`voice-and-music.md` 2).

Build it from the finished script: what the listener should feel at each beat, and when. Everything goes in Custom mode with **Instrumental** on.

**Style of music** (one paragraph, under about 1,000 characters):
- genre and era, with two or three lead instruments named exactly ("felt piano, bowed double bass, tape-worn music box")
- tempo in beats a minute, key or mode, metre
- mood and how it changes from start to end
- production: close, dry, wide, vintage, modern
- the space it must leave: "sparse mid-range, no lead melody under narration"
- "instrumental, no vocals"
- never the name of an artist, band or song

**Exclude styles:** vocals, choir words, and whatever would clash.

**Structure** (goes in the lyrics box, as a guide and not a guarantee):

```text
[Intro: sparse, single instrument, 0:00-0:08]
[Build: pulse enters]
[Drop out: near silence]
[Climax: full, warm]
[Outro: returns to the opening motif, clean ending]
```

Tie each section to a moment in the script ("near silence for the line about the alarm"), so the user can judge the result. Ask for a track at least as long as the film with a clean ending, and suggest making a few versions and choosing by three questions: does it leave room for a voice, does it turn where the story turns, does it end properly.

**Rights, to mention once per project in one sentence.** Songs made on Suno's free plan are for non-commercial use and may not be monetised, and upgrading later does not cover songs already made ([Suno](https://help.suno.com/en/articles/2425729), [Suno](https://help.suno.com/en/articles/9602241)). Plans and limits change, so check the current page if it matters.

## 6. What to send

Save `script.md` (the full package) and `script.txt` (spoken words only) in the project folder, send `script.md`, and show the script itself in the message, with one line that says what else is in the file. The rest would bury the one thing they have to judge. If there is no way to send files, give the path. Order of `script.md`:

1. The script, clean, ready to copy
2. Script with direction: line, picture idea, emphasis, pause, fact numbers
3. Delivery instructions and the short voice brief
4. Suno prompt: style, exclude, structure
5. Sources, and anything disputed or left out that a viewer may ask about
6. Moments without a real photograph so far: which other real picture will be shown instead

End with the three numbered questions from `SKILL.md` stage 3: script, voice, music. Give each choice the one fact that helps to decide:

> **Voice.** Make it yourself, in any tool or with your own voice, and send me one WAV. Or I make it here with a free AI narrator that follows the delivery instructions. Tell me if you want a man or a woman, otherwise I choose what suits the story.
> **Music.** Make it with the Suno prompt and send me the track. Or I compose an original score here with a free music model, fitted to the voice.

Leave out a question that is already answered, now or by a standing choice in `PROJECT.md` or in what you remember of the user, and say in a line what you will do instead. Do not start pictures, and do not ask for files before the script is approved.

**A voice sample helps more than words.** If the built-in narrator already runs on this machine, make two or three with `narrate.py voices` while you finish the script, and attach the best one, about 10 seconds long. Do not hold the script back for it.

**After approval,** act on the choices (table in `SKILL.md`). The user often records on a phone. So put what they will paste into the message itself, each in its own block, and only for what they make: the script and the voice brief for their own voice, the Suno style, exclusions and structure for their own music. The voice brief is for AI voice tools. Someone who speaks it themselves only needs the notes. Mention the two or three delivery notes that matter most and point to `script.md` for the rest. Then ask for exactly the files that are theirs: the voiceover (clean WAV), the track (instrumental). If nothing is theirs, ask for nothing: say what you are making now and when they will next hear from you.

## 7. Revisions

When the user asks for changes:

- Keep what they praised word for word, and note it in `PROJECT.md`, so a later rewrite does not lose it.
- Change what they asked for, and nothing else without saying so.
- Give the version a number, keep the old wording in `PROJECT.md`, and mark the new lines when you show the script.
- Run the accuracy pass and the length check on the new lines.
- Update the delivery directions and the Suno prompt wherever the change moves the emotion or the timing. In the message, show the script and only the directions that changed. The full package stays up to date in `script.md`.
- Say in a sentence or two why the new version works better, then ask for approval again. Repeat the voice and music questions only if they are still open. If the user makes the voice or the music, ask them to wait for the approved version, so they do not record or generate twice.

If `script.md` or another project file is missing, rebuild it from what you have and tell the user it replaces the earlier one.
