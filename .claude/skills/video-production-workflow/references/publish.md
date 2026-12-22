# Stage 5: Thumbnail prompt and YouTube package

Starts only after the user has approved the final film. Both parts are made from the finished film, its real pictures, words and message, and never from a template. Save them as `publish.md` and also show them in the message, ready to copy.

## 1. Thumbnail prompt

First decide the idea: the one question or contradiction that makes someone click, and that the film really answers. Sketch three ideas in a line each, choose one, and say why. Then write the prompt.

**It must contain:**

1. Format: 16:9, 1280 x 720 or larger, for a long film. 9:16 for a vertical Short ([YouTube](https://support.google.com/youtube/answer/72431))
2. Subject: exactly what it is, its pose, angle, expression or state, and size in the frame
3. Composition: where the subject sits, where the empty space for text is, foreground and background, depth
4. Style: the film's own look, described in words: cutout collage, paper texture, halftone, grain, soft shadows
5. Colour: the film's palette by name and hex, and the one accent
6. Light and contrast: direction, mood, what is brightest
7. Text: the exact words (at most 4), typeface style, colour, position. They add to the title and do not repeat it
8. What to avoid: extra text, watermarks, extra fingers, logos, clutter, small details

**Checks:** readable at 160 px wide, one focal point, works in dark and light mode, bottom right corner free (the duration sits there), promises nothing the film does not deliver. Do not ask for a realistic picture of a real person doing something they did not do. For a historical figure, ask for a style clearly made as artwork, or advise using the film's real cutout.

Give one main prompt, one alternative with a different idea, and a one-line tip: many image tools misspell text, so the words can also be added afterwards.

## 2. YouTube package

If a YouTube SEO or packaging skill is installed, use it as a second opinion. This list is the deliverable.

| Part | Rules |
|---|---|
| **Title** | One recommended, plus three alternatives with different angles. Main search phrase early, 60 characters or fewer so it is not cut off, limit 100. True, and a pair with the thumbnail |
| **Description** | The first two lines (about 150 characters) say what the film is and contain the main phrase, because they show in search. Then 100 to 250 words that add something: the story in plain words, using related phrases naturally. Then chapters, sources, credits, hashtags. Limit 5,000 characters |
| **Chapters** | For films over about 2 minutes: first one at 00:00, at least three, each at least 10 seconds ([YouTube](https://support.google.com/youtube/answer/9884579)). Take the times from the finished film |
| **Tags** | 8 to 15, under 500 characters in all: exact topic, names, common misspellings. YouTube says tags play a minimal role ([YouTube](https://support.google.com/youtube/answer/146402)), so do not oversell them |
| **Hashtags** | 3 to 5 at the end of the description. The first three may show at the title, and more than 60 are all ignored ([YouTube](https://support.google.com/youtube/answer/6390658)) |
| **Captions** | `captions.srt` from `voice.py srt words.json`. Accurate captions in the script's own spelling |
| **Pinned comment** | One question that people can really answer, or a surprising fact that did not fit |
| **Settings** | Category, language, made for kids or not, altered-content answer, playlist, end screen idea |
| **Credits** | Picture credits that a licence requires, sound credits if any, music |
| **Share text** | One short post for other platforms, if useful |

**Altered or synthetic content.** YouTube asks creators to tick the box when realistic content is altered or generated: a real person seeming to say or do something they did not, or a realistic scene that did not happen ([YouTube](https://support.google.com/youtube/answer/14328491)). Clearly stylised animation usually does not need it. Give a recommendation for this film with the reason, and leave the decision to the user.

**Shorts.** Vertical films up to 3 minutes count as Shorts. Over 1 minute, an active copyright claim blocks them worldwide ([YouTube](https://support.google.com/youtube/answer/15424877)), so remind the user to be sure of the music rights.

**Honesty.** There is no search-volume data in this workflow unless a tool provides it. Choose phrases by looking at how people word the topic (search suggestions, titles of existing videos, questions in forums) and say that they are judgement, not measured demand. Never promise views.

Platform rules change. If the package depends on a limit above, open the linked page and check it.

## 3. Close the project

Update `PROJECT.md`, make sure everything except the large files is committed, and list what was delivered. If the user mentions results later (views, retention, comments), write what was learned into the project file, so the next film benefits.
