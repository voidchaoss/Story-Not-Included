# Stage 2: Research

The film can only be as true as this stage. A wrong fact that reaches the voiceover costs the user a new recording, and one that reaches YouTube costs them trust. So research ends when every claim is backed, not when there is enough material for a script.

## Method

1. **Map the topic.** List the questions a curious viewer and a sceptical expert would each ask. Cover several angles: what happened, who, when, how it worked, why it mattered, what people get wrong, what happened later, who disagrees.
2. **Search wide, then go to the origin.** General articles are for finding leads. Follow each lead to where the fact came from: the document, the study, the archive, the person's own words, the institution responsible.
3. **Read the pages.** A search snippet is not a source. Open the page and find the sentence that supports the claim.
4. **Cross-check.** Each fact in the script needs two sources that do not copy each other. Two articles quoting the same press release are one source. A single primary document is enough only for what it directly shows, such as its own wording or date.
5. **Attack your own story.** Search for "myth", "debunked", "actually" and "controversy" along with the topic. The best-known version of a story is often the wrong one. A dramatic detail that appears only in recent articles and never in early sources is suspect.
6. **Check every number, date, name, title, quote and superlative by itself.** "First", "only", "largest" and "never" fail most often. Prefer "one of the first" if the evidence says no more than that.
7. **Check time.** For anything that can change (prices, records, office holders, laws, science), look for the latest state and note the date.

**Original sources, free and fast.** The Internet Archive holds scanned books, memoirs, manuals, magazines and official reports, and is often reachable when article sites are blocked. Originals usually beat the articles that retell them:

```bash
python scripts/sources.py find "typewriter history" --before 1930        # items about the subject
python scripts/sources.py inside '"type bars" Sholes telegraph'          # words inside scanned books, slow
python scripts/sources.py read <id> --about "sholes|keyboard"            # the passages of one item
```

Send independent searches together. If the session offers a deep-research skill and the person has asked for help from several agents, it can do the sweep, but the checking below stays here.

## Which sources count

| Strength | Examples |
|---|---|
| Strongest | Original documents, data, patents, court records, peer-reviewed papers, archives and museums, official records, the person's own words |
| Good | Established newspapers and magazines with editors, university pages, books by specialists, reference works |
| Leads only | Wikipedia, blogs, forums, social posts, listicles, other videos, AI-written pages. Never the only support for a claim |

**When pages are blocked.** Some environments allow only certain websites. If the session has a tool that describes its environment, look at the allowed hosts before you start, so you do not lose time on pages that will not open. If good sources are blocked, do not lower the standard quietly. Look for the same document on a site that is allowed. If that fails and an important fact depends on it, propose access through the session's environment tool, during research and not at the checkpoint. If nobody answers or there is no such tool, carry on, name the host and the facts that depend on it when you send the script, and ask nothing beyond the three questions of the script checkpoint.

An interested party is a source for what it claims, not for whether the claim is true. If a page cannot be opened, say so and find another one. Never fill a gap from memory: what you remember is a lead to check, like any other.

## The fact ledger

Save it as `research.md` in the project folder. Every claim that could be wrong gets a row.

```markdown
# Research: <topic>
Checked on <date>.

## The story in five lines
## Facts
| # | Claim, worded as precisely as the evidence allows | Status | Sources (link, and what it says) |
|---|---|---|---|
| F1 | ... | Confirmed | [Name](url): "..." · [Name](url): "..." |

## Disputed: who says what
## Wording to be careful with
## Left out: could not be confirmed, or turned out false
## Common myths about this topic
## Pronunciation of names and terms (with source, or marked "natural reading, not confirmed")
## What can be shown: real photographs of people, places, objects and documents that exist and may be used, with links
```

- **Confirmed:** two independent sources, or a primary document for what it directly shows.
- **A negative** ("it was not made to slow you down") can rarely be shown directly. It counts as confirmed when early sources give a different reason and none gives this one. Say in the ledger what you looked through.
- **Disputed:** good sources disagree. The script may use it only if it says so ("some historians believe...").
- **Excerpt only:** the page could not be opened, and you saw the support only in search results. Try to upgrade it: another source, or access to the page. An excerpt never carries a claim alone. If the script still uses it, tell the user which lines rest on it when you send the script.
- **Left out:** everything else. It does not go into the script, however good it sounds. Tell the user about a famous one, because viewers will ask.

## Care with people

For living people, use only what is well documented, on public matters, and word accusations as what they are: alleged, charged or convicted. For deaths, illness and crimes, stay with what is needed for the story. For health, legal and money topics, prefer official bodies and say when advice depends on the person.

## Before moving on

- Every planned claim is Confirmed, or is worded as disputed.
- Someone who wanted to embarrass the channel would find no wrong date, number or quote.
- The angle is not already the standard video on this topic.
- You know which real photographs exist, from quick searches with `images.py search` for the main people, places and objects. The film may not be filled with renders later (`images.md`), so a story that nobody photographed needs its answer now: another real thing to show for those moments. Say so when you send the script.

**When to stop and ask.** Normally research goes straight into the script, without a stop. Stop only if it breaks the idea itself: the story is false, too little can be confirmed for the requested length, or the best true story differs from what the user asked for. Say what you found and offer the closest angle that is true.
