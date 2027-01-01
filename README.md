# Gulf Brand Content Engine

**How I find, score and check stories for [The Gulf Brand Stack](https://www.thegulfbrandstack.com), my series on how Gulf brands win.**

The hard part of daily publishing isn't writing. It's knowing which story deserves the slot. So the agents do the scanning and scoring, and I do the choosing.

## How it works

```mermaid
flowchart LR
  A[Daily radar] --> B[Score 1 to 5]
  B --> C[Weekly pitch of 5 topics]
  C --> D{I pick}
  D --> E[Write and design]
  E --> F[check_post.py]
  F --> G{I approve}
  G --> H[Publish]
```

| Step | When | What happens |
|---|---|---|
| [Radar](agent/radar.md) | Every morning | Scans Gulf brand news, opens each source, logs up to 8 stories with a score |
| [Weekly pitch](agent/weekly_pitch.md) | Every Sunday | Researches what people are discussing and pitches 5 topics |
| [Scoring rules](scoring.md) | Every story | The same standard each time, built from my own results |
| `check_post.py` | Before publishing | Catches the mistakes I don't want to make twice |

The radar and the pitch run as scheduled tasks in Claude. The checker is a small Python script with nothing to install.

## Try the checker

```
python3 check_post.py sample/post_weak.txt --image-text "Two rival cafes. One owner built both."
python3 check_post.py sample/post_strong.txt --image-text "Two rival cafes. One owner built both."
```

It looks for links in the caption, em dashes, hashtag overload, a hook with no number, and an opening that repeats what the image already says.

## What my own numbers taught me

Impressions from my LinkedIn posts, October and November 2026:

| Post | Impressions |
|---|---|
| KFC on Dubizzle | 53,662 |
| Primark in Dubai | 45,505 |
| Survey: shoppers and AI | 93, under 1 week after posting |
| ChatGPT business profiles | 94, first 5 hours |

These were read at different ages, so treat them as direction, not a controlled test. The direction was clear enough to change the rules: a brand everyone knows, one hard number and a real tension. Surveys and how-to posts go to the bench.

## Limits

- The score is a judgement aid. It can't predict reach.
- Some of the rules are my own working beliefs about LinkedIn, such as keeping links out of captions. They aren't proven platform facts.
- Runs can fail. One scheduled drafting run stopped on an access error in December 2026, so the run history needs a look every week.
- I unscheduled an early batch of longer posts because the quality wasn't there.

## What stays human

Picking the story, the opinion, the final edit and pressing publish.

---
Built by [Aanchal Khan](https://github.com/aanchal-khan) with Claude.
