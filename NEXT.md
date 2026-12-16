# NEXT: caerjar.github.io

## 2026-12-14 - next session: take the Martens look from B to A (START HERE)

Done 2026-12-12/14, all pushed to origin/main (last f14bb31); nothing local, no branches or worktrees left:
- /classes page lists Human Design, Herbal Theurgy, Paredros (3cf7474, 1907016); old projects/ addresses forward (MOVED in tools/build.py).
- Human Design = course page + Module I at classes/human-design/foundation/ (source works/human-design/foundation.md; works/<slug>/<name>.md builds subpages; tests in tools/test_build.py).
- Paredros: "a curriculum on sovereign technology and AI", subtitle "Sovereign Technology and AI"; house rules allow the plain word AI (a273cd3, 64f6e16).
- Notice line: "Not in Woodstock? 60-minute tutorials through December 25. Email to enroll." (aa5161d).
- Look: /variants picked Karel Martens (9652036), then an A pass (e55c3ad, 420ccf3, merge 4568535): theme inks spirit IKB / music red / plant green #007A3D / writing black ([data-k] and --th in assets/site.css); links are yellow ink fields; solid circles, no multiply; wheel field is the first screen; notice right after the wheel on phone; classes as overlapping fields; no "30 / class" or medium labels; no dates in the wheel's middle. tools/hdplates.py draws in the Martens palette.
- Reviewer (concept-critic) on the first round of the A pass: design B-, originality B+, craft C+, working order C+; its craft points were fixed after, not re-graded.

Left (preview: `python3 -m http.server 8017` in the repo, never :8000; screenshot 390x844 and 1440x900 with Playwright; gate: `python3 tools/build.py && python3 tools/test_build.py && python3 tools/test_edit.py && python3 tools/houserules.py`):
1. Tapping a theme on the wheel (tools/wheel.js, the .tg click) also marks its list block below (#spirit/#music/#plant/#writing in index.html): e.g. a field of its ink behind that heading. Check it with a Playwright click on the visible label.
2. Lower sections take their layout from the wheel's disc, not three plain columns (assets/site.css, `@media (min-width:1280px)` .sheet grid).
3. Older work-page drawings (assets/img/plate-*.svg, generated) still have hairlines and a Courier caption; redraw as flat ink shapes or drop the caption.
4. Desktop: "Six Rites for the Living Remainder" touches the top edge (--W and .wheel margins in the 1280px block).
5. Re-run concept-critic on fresh screenshots; then ask Eon to merge and push (work on a branch).
6. After Dec 25: drop the "Not in Woodstock?" line in works/_home.md. After Jan 22: drop "Refundable up to Jan 22" in works/human-design/foundation.md. After Jan 23: notice says the class has begun.

Waiting on Eon:
- Push e9fff98 + 892482d + the next commit (Human Design copy: no tuition line on course page, reading not constructing, new Module I "Each class" and week texts). Eon said hold, 2026-12-15. Week 1 "We draw" stays (Eon).
- Module II and III dates; class-size number if one should show.
- Predict prompts: Eon declined one on 2026-12-13; keep them rare and skippable.

## 2026-12-12 - pushed

Pushed to origin/main 2026-12-12 (a273cd3): Human Design class + notice, monogram and IKB look, About changes, "one vow held until 2054" removed, Paredros is "a curriculum on sovereign technology and AI" (house rules now allow the plain word AI).
Phone check: the Rave New Year notice sits after the four work lists, just above About (about 1675 px down a 2852 px page), not near the top.

Left:
1. After Dec 25: drop the "Not in Woodstock?" tutorials line in works/_home.md. After Jan 22: drop "Refundable up to Jan 22" in works/human-design/foundation.md. After Jan 23: notice says the class has begun, or gives Module II dates.
2. Wheel centre still says "2026-2054" under Order of the Meridian; Eon removed the vow phrase from About only.

Also pushed 2026-12-12: /classes lists Human Design, Herbal Theurgy, Paredros (all under classes/, old projects/ addresses forward via MOVED in tools/build.py); Human Design is a course page plus Module I at classes/human-design/foundation/ (source works/human-design/foundation.md; works/<slug>/<name>.md builds subpages); Paredros subtitle "Sovereign Technology and AI".

Look, 2026-12-12: Eon chose variant 2 (Karel Martens: white, Helvetica Neue, IKB / yellow #FFD600 / red #FF4F2B fields, multiply circles) from three Klein/Swiss variants (/variants; comparison https://claude.ai/artifact/VKYxDFGgZB8WGQPuwrRAd9). Merged and pushed. tools/hdplates.py redrawn in that palette; hd-*.svg are exempt from the plate blackening filter.
Look pass pushed 2026-12-13 (look/martens-a): theme inks (spirit IKB, music red, plant green #007A3D, writing black) on wheel arcs, middle chip, list headings and each work's circle; links are yellow ink fields (white on yellow); circles solid, no multiply; wheel field = first screen (title top-left on desktop), notice right after the wheel on phone; classes as overlapping fields; no "30 / class" or medium labels; no dates in the wheel's middle.
Reviewer's open points after that pass: tapping a theme doesn't highlight its list; the lower sections are plain columns, not set by the wheel's disc; plate SVGs keep hairlines and a monospace caption; "Six Rites for the Living Remainder" touches the top edge on desktop.
Branches variants/2026-12-12-1 and -3 and their worktrees under .claude/worktrees/ are left for Eon to delete.

Waiting on Eon:
- Whether the notice should move higher on the phone.
- Module II and III dates; class-size number if one should show.

## 2026-12-09 - next session: push the Human Design class when Eon says so (START HERE)

Done this session (main, 6 commits ahead of origin, NOT pushed):
- 2b3bb1b Human Design page + front-page notice (Rave New Year 2027, tutorials $250 to Dec 25)
- dfcd44a hand editing: `python3 tools/edit.py` serves :8000 and rebuilds on save; front-page text in works/_home.md; SOURCES.md (gitignored) lists each page's source; tests in tools/test_edit.py
- c1243ab class moved to classes/human-design (work.md `section = "classes"`), Module I only, week-by-week plan, workbook, "left for later"
- df22935 enroll: reserve by email, pay by Venmo or Zelle (handles never on the page)
- 2594ca8 top nav: home + substack only
- add7c1e About: Family Constellations, martial arts, divination named, the Order, teaching; Libelulala in Shown at
- Prompts: desk/briefs/human-design-prompt.md, desk/briefs/eonmeridian-look-prompt.md

Left:
1. On "push the site": ask Eon to predict the phone view of the notice (AskUserQuestion), then `git push`, then say which outcome happened.
2. After Dec 25: in works/_home.md drop the tutorials line. After Jan 22: drop "Refundable up to Jan 22" in works/human-design/foundation.md. After Jan 23: notice says the class has begun, or gives Module II dates.
3. Look and feel (monogram, IKB #002FA7, "herbal medicine" link to #plant): separate session from desk/briefs/eonmeridian-look-prompt.md; needs the monogram image file from Eon.
4. A preview (tools/edit.py on :8000) may still be running from this session; stop it with Ctrl-C or `pkill -f tools/edit.py`.

Waiting on Eon:
- "push the site" (Eon said don't publish yet).
- Module II and III dates; class-size number if one should show.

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
