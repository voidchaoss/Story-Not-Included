# Stage 5: Thumbnail prompt and YouTube package

Starts only after the user has approved the final film. Both parts are made from the finished film, its real pictures, words and message, and never from a template. Save them as `publish.md` and also show them in the message, ready to copy.

Look at the stills in `P/stills/`, or at the film if it is still here, before you write. If both are gone, work from the storyboard and `PROJECT.md`, call colours without a recorded hex value close matches, and tell the user.

## 1. Thumbnail prompt

First decide the idea: the one question or contradiction that makes someone click, and that the film really answers. Sketch three ideas in a line each, choose one, and say why. Then write the prompt.

**It must contain:**

1. Format: 16:9, 1280 x 720 or larger, for a long film. 9:16 for a vertical Short ([YouTube](https://support.google.com/youtube/answer/72431))
2. Subject: exactly what it is, its pose, angle, expression or state, and size in the frame
3. Composition: where the subject sits, where the empty space for text is, foreground and background, depth
4. Style: the film's own look, described in words: real photographs cut out and layered, paper texture, grain, soft shadows
5. Colour: the film's palette by name and hex, and the one accent
6. Light and contrast: direction, mood, what is brightest
7. Text: the exact words (at most 4), in the reference typography: Anton in capitals for the big word, Playfair Display SemiBold Italic in lowercase for the feeling, cream, ink or red. Position. They add to the title and do not repeat it
8. What to avoid: extra text, watermarks, extra fingers, logos, clutter, small details

**Checks:** readable at 160 px wide, one focal point, works in dark and light mode, bottom right corner free on a 16:9 thumbnail (the duration sits there) and the bottom quarter calm on a 9:16 one. It promises nothing the film does not deliver, and the picture suggests no cause or event the film does not claim: two true things side by side can tell a false story. Do not ask for a realistic picture of a real person doing something they did not do. For a historical figure, ask for a style clearly made as artwork, or advise using the film's real cutout.

Give one main prompt, one alternative with a different idea, and a one-line tip: image tools rarely hit an exact font and often misspell, so ask for the picture without text and add the words afterwards with the files in `assets/fonts/`. Offer to set them yourself on the picture they send.

## 2. YouTube package

If a YouTube SEO or packaging skill is installed, use its checks as a second opinion, but not its questions or its output format. This list is the deliverable.

Check every claim in the title, description, thumbnail and comment against `research.md`, like the script. New wording can bring in new claims.

| Part | Rules |
|---|---|
| **Title** | One recommended, plus three alternatives with different angles. Main search phrase early, 60 characters or fewer so it is not cut off, limit 100. True, and a pair with the thumbnail |
| **Description** | The first two lines (about 150 characters) say what the film is and contain the main phrase, because they show in search. Then 100 to 250 words that add something: the story in plain words, using related phrases naturally. Then chapters, sources, credits, hashtags. Limit 5,000 characters (count bytes if the text is not plain English) |
| **Chapters** | For films over about 2 minutes: first one at 00:00, at least three, each at least 10 seconds ([YouTube](https://support.google.com/youtube/answer/9884579)). Take the times from the finished film |
| **Tags** | 8 to 15, under 500 characters in all ([YouTube](https://developers.google.com/youtube/v3/docs/videos)): exact topic, names, common misspellings. YouTube says tags play a minimal role ([YouTube](https://support.google.com/youtube/answer/146402)), so do not oversell them |
| **Hashtags** | 3 to 5 at the end of the description. Up to three, chosen by YouTube as the most engaging, show near the title, and more than 60 are all ignored ([YouTube](https://support.google.com/youtube/answer/6390658)) |
| **Captions** | `captions.srt` from `voice.py srt words.json --script script.txt`. Read it once before sending |
| **Pinned comment** | One question that people can really answer, or a surprising fact that did not fit |
| **Settings** | Category, language, made for kids or not, AI use, playlist, end screen idea |
| **Credits** | Picture credits that a licence requires, from the top of `CREDITS.md` (`images.py credits P`), word for word in the description, sound credits if any, music. Built-in voice and music need no credit by licence. Offer an honest line anyway ("Narration: AI voice. Music: original AI-assisted score"), and never describe them as human |
| **Share text** | One short post for other platforms, if useful |

**AI use.** YouTube Studio asks about it during upload. Yes is required for realistic content that was generated or altered with AI: a real person seeming to say or do something they did not, a realistic scene that never happened, and AI-made music when it is *the main focus of the video* ([YouTube](https://support.google.com/youtube/answer/14328491)). Clearly stylised animation and background music usually do not need it. A voiceover that imitates a real person other than the user does. Give a recommendation for this film with the reason, and leave the decision to the user. If the voice and music are built-in, say so plainly here: an AI narrator designed from a description, which imitates no real person, and an AI-composed background score. If they are the user's, only they know how they were made. YouTube also adds a label by itself when it detects significant photorealistic AI that was not declared ([YouTube](https://blog.youtube/news-and-events/improving-ai-labels-viewers-creators/)). The user can check the notices in the Content list after uploading and correct a wrong label there.

**If it is a Short** (vertical, up to 3 minutes):

| | Do this instead |
|---|---|
| Links | Not clickable in Shorts descriptions and comments ([YouTube](https://support.google.com/youtube/answer/13748639)). Name the sources in words |
| End screen | Suggest a **related video** link instead |
| Chapters | Leave them out and say so in one line |
| Thumbnail | 9:16, uploaded in YouTube Studio on a computer ([YouTube](https://support.google.com/youtube/answer/72431)) |
| Music rights | Over 1 minute, an active copyright claim blocks the Short worldwide ([YouTube](https://support.google.com/youtube/answer/15424877)). Suno: remind the user to be sure of their plan. Built-in: free for commercial use, but nobody can promise that a claim never happens, so suggest checking the upload before making it public |

**Honesty.** There is no search-volume data in this workflow unless a tool provides it. Choose phrases by looking at how people word the topic (search suggestions, titles of existing videos, questions in forums) and say that they are judgement, not measured demand. Never promise views.

Platform rules change. Check the limits and the AI-use rule on the linked pages for each film. If the pages are blocked, search for the same page, use what the results quote, and tell the user it was checked that way.

## 3. Close the project

Save and commit the package when you send it, and set the stage to "5 Publishing, waiting for changes or a yes to close". When the user is happy, mark the project closed and list what was delivered. If the user mentions results later (views, retention, comments), write what was learned into the project file, so the next film benefits.
