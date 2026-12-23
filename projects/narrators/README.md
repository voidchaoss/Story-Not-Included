# Narrators

Two built-in narrators, approved on 2026-12-23 from samples. Both voices were designed from a description with Qwen3-TTS (Apache 2.0) and imitate no real person.

| Narrator | Character |
|---|---|
| `woman` | 35 to 45, neutral American accent, warm, low, slightly dry, close |
| `man` | 35 to 45, neutral American accent, warm, deep, slightly dry, close |

To use one in a film, copy its `.wav` and `.json` into the film's `voices/` folder and pass the `.wav` to `narrate.py make --as`. Put the same description on the `voice:` line of `voice.txt` (it is the `voice` entry in the `.json`). A film whose story needs a different character can still get a new voice.
