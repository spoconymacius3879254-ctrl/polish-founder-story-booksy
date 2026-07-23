# From friction to 38M+: a Polish founder story

This is a source-backed entry kit for Superteam Poland's
[Polish Startup Icons: The NextGen Founders Challenge](https://superteam.fun/earn/listing/polish-startup-icons-the-nextgen-founders-challenge/).
It tells the story of Booksy co-founder Stefan Batory: a frustrating attempt
to schedule physiotherapy became a global product serving more than 38 million
users.

## Deliverables

- [`THREAD_PL.md`](THREAD_PL.md): primary eight-post Polish X thread
- [`THREAD_EN.md`](THREAD_EN.md): English alternative
- [`founder-story-card.svg`](founder-story-card.svg): editable 1200 x 675 card
- `preview.png`: generated social preview
- [`SOURCES.md`](SOURCES.md): claim-by-claim evidence
- [`SUBMISSION.md`](SUBMISSION.md): human publishing and submission checklist

## Render and verify

```sh
rsvg-convert -w 2400 -h 1350 founder-story-card.svg -o preview.png
python3 -m unittest -v tests.test_content
```

The visual deliberately avoids third-party portraits and logos. Its factual
claim is traceable to Booksy's current company page. Publishing, following
accounts, tagging, and submitting through Superteam are intentionally retained
as human identity actions.
