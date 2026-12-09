# NEXT: caerjar.github.io

## 2026-12-09 - next session: push the look + Human Design when Eon says (START HERE)
Done this session (not pushed):
- 2a39470: EM monogram drawn as plain geometry by `tools/monogram.py` (writes assets/monogram.svg,
  monogram-mark.svg, favicon.svg); mark in the work-page masthead; "herbal medicine" links to
  `#plant` in the masthead and dial centre. Old mark saved: assets/img/monogram-before.png.
- 7640e89: IKB #002FA7 is the site accent (`--rubric`, Eon chose); mark beside the front-page
  title; phone title 26px, column-gap 8px so "Read on Substack" stays on one line at 390px.

Left to do:
1. If Eon wants the EM to have more room inside the border at 40px, add a smaller cap height for
   the mark-only variant in `build(False)` in tools/monogram.py, then `python3 tools/monogram.py
   && python3 tools/build.py`, check at 390/1440 on your own port, commit.
2. Below 390px wide the phone title row may wrap; check 375px if Eon asks.
3. Push only on Eon's word, together with the Human Design commits (df22935 and before).
   Before pushing, ask Eon to predict the phone view (AskUserQuestion).

Waiting on Eon:
- Look at the mark and front page (screenshots in ~/.cache/playwright-mcp/site-*-final.png,
  mono-cmp2.png); say if the EM is too tight in the small mark.
- Say when to push.

Pages come from work.md files (tools/md.py); which works are on the site is each private vault
card's `site:` field. Run `/site-pass` after a sweep or when a work.md changes.

## Waiting on Eon
- Hand editing: `python3 tools/edit.py` serves on :8000 and rebuilds on save; SOURCES.md lists each page's file; front-page text is works/_home.md.
- Human Design course (page + front-page note committed 2026-12-09, not pushed): payment is reserve by email, then Venmo or Zelle (Eon 2026-12-09). Ready to push, but Eon said don't publish yet (2026-12-09); before pushing, ask Eon to predict the phone view. The Seal stays off the page (Eon 2026-12-09).
- After Dec 25: drop the tutorials line from the course note. After Jan 22: drop "refundable up to Jan 22". After Jan 23: the note says "began", or gives Module II dates.
- Look and feel done 2026-12-09, not pushed: EM monogram in IKB (`tools/monogram.py` draws assets/monogram.svg, monogram-mark.svg, favicon.svg), mark in the masthead and beside the front-page title, IKB is the site accent (Eon chose), herbal medicine links to #plant. Before = assets/img/monogram-before.png. Push with the Human Design commit when Eon says.
- Libelulala, Woodstock in "Shown at" (approved 11-10 for after 29 Nov): still not added.
- Check the 2026-11-07 pages for things left out or softened (report: `research/site/2026-11-07-site-pass.md`): trading and treasury (moneymachine, spica, prediction, cryptoagent, grant-agent), cyborg.support services, work-harness, coach, herbal-science, the-rev, fieldkit.
- Photos (later): Ethical Imagination, Emu Butch, the Animal Shelter no. 6 cover, Prayer Coin, Unpaid Labor Coin; larger Botmatrix files and the photographer's name.

## Done 2026-11-03
- Dial (variant 2d) merged; it turns at every width, a title click opens its page. Archive view tried and removed.
- Tagline: "Old practices, new instruments." over a line from the vow. Contact hi@caerjar.com. Writing & events: Constance, Proust, Sangha. Venues add NEW INC, New Museum; HOPE spelled out.
- Stylesheet and script links carry a content hash (a cached old site.css drew the dial as a black disc).
- Pushed; Pages built fe35fb9.

## Answered by Eon (2026-11-10)
- Added Yale CCAM and Black Sky (Crete) to Shown at (committed, not pushed). Add Libelulala, Woodstock after 29 Nov, once it has happened.
- No 'Published by' line and no WIRED Japan line on About.
- Done: Mugworts now says Hackers On Planet Earth (HOPE) 2025, 2026 (committed, not pushed).
- Done: title 'Oracularity and Digitality', talk 2023, volume 2024 (committed, not pushed).
- diagram-studio, written as a design, is fine as it is; the other second-pass pages have left the site.
- Yes: make 'Descends from' names into links, only for names that have a page on the site.
- caerjar.github.io stays off the site entirely; it has no vault card to change.
- postcast stays off the site for now; card set to site: private until it launches.
- ulyz-to-md stays off the site; card set to site: private.
