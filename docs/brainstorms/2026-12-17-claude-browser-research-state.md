# Claude, the browser and the terminal for research: where it stands

Last updated 2026-12-17. A handover for continuing this work on the Ubuntu work machine as well as the Mac. On the Mac it is the wb task `dotfiles--claude-browser`. Task files in `~/tasks` aren't synced between machines, so this file carries the state. Per `docs/wb-mac/work-sync.md`, anything coming back from the work side is stripped of employer details first, because this repo is public.

## The goal (agreed 28 Nov)

> When I research a topic in the browser, Claude keeps the pile of tabs under control: it groups what I've opened, shows where sources overlap or go off in different directions, flags which ones to trust, and lets me close tabs without losing anything. It stays connected to my terminal session, so what we learn ends up with the task.

Jet added: "I also want to be able to ask claude about the open tabs/groups and help it vet and pull out important info as well as guide what to search next".

This replaced the first framing, which asked which tool Claude should use to drive a browser. That framing produced the first report, now kept as background only.

## Decisions so far

Asked in three grilling rounds on 28 Nov 2026. Round 1 was in chat; rounds 2 and 3 were on `/decide` pages.

| Question | Answer |
|---|---|
| Main scenario | Jet's own research sessions in the browser: "it's for when I'm researching". |
| What the work is for | Mainly something to build. A survey of how people work and setup advice feed into it. |
| Risk stance | Case by case: "if it's low risk and high value I'm open to it". This replaces the first report's flat "keep Claude out of signed-in Chrome". |
| Terminal-only? | No. A browser or a separate custom tool is fine "as long as it doesn't break the existing workflow". Better interop between the browser and the terminal "would be amazing". |
| Pain points | Tab sprawl on one topic, overlapping sources and directions, the overhead of keeping track, and vetting sources. |
| One task or two | One task. Interop is its main thread and a build is its goal. |
| The first report | Background only; adopt nothing from it yet. |
| Build size | Deferred until there's more alignment and some prototype rounds. Jet leans towards glue first, growing into a local app. |
| Devices | Mac, iPhone and the work device. All three. |
| First prototype's jobs | Group tabs by subtopic, spot overlap, and produce a map page with keep/close boxes. Vetting comes in the second prototype. |
| What vetting means | Five checks shown as a short label per source, with a "why" on hover: who's behind it, primary or secondary, freshness, agreement with independent sources, and evidence. |
| Where research ends up | Both: a page per topic to work on, linked from the task, and markdown kept as the record. |

## Research done

All of this is in the repo:

- `reports/Claude and browser tooling.md`: the first report, comparing Claude in Chrome, the desktop app's browser pane, Playwright and DevTools MCP, and WebFetch. Background only.
- `research_notes/Claude and browser tooling/`: the notes behind it, plus `research_tab_sprawl_survey.md`, the survey that matches the current goal.

Main points from the survey:

- No product groups tabs, spots overlapping sources and vets them in one view. Tab managers save or sort tabs. Research workspaces (NotebookLM, Perplexity Spaces, Recall) cite sources but don't vet them. Vetting tools (Consensus, Elicit, scite) only cover academic papers. No public write-up of a Claude workflow over a user's own tabs was found.
- For vetting, Mike Caulfield's SIFT method and his SIFT Toolbox prompt, written for Claude, are the most reusable pieces. The prompt checks what other sources say rather than judging the page itself, and outputs a source reliability table.
- Firefox groups tabs with small on-device embedding models and uses a language model only to name the groups. That's a design worth copying.

## Reading tabs on each machine

| Machine | Route | Status |
|---|---|---|
| Mac | AppleScript (`tell application "Google Chrome"` over windows and tabs) | Works. Checked 28 Nov: 1 window, 51 tabs, no extension, no prompt. It can close tabs too. |
| Ubuntu work machine | Chrome's `History` SQLite file in the profile folder. Copy it first, because Chrome locks it while running. | Not tried. It covers visited pages, including closed ones, but isn't a live list of open tabs. A live list needs an extension or the session files. |
| Ubuntu work machine | Chrome's remote-debugging port | Ignored on the default profile since Chrome 136, and risky next to work single sign-on cookies. Avoid it. |
| iPhone | Chrome sync, sharing a link, or an export | No reliable route. `chromium-sync-mcp` claims synced tabs but is unproven (0 stars), so read its code before trusting it. |
| Any | Claude in Chrome | Sees only its own tab group, not every open tab. Installing it was declined on the Mac on 4 Nov. |

**On the work machine, check employer policy before installing any browser extension or AI tool.** `/decide` pages and research pages live on claude.ai, so they're Mac-only (personal account). On the work machine, use the `/decide` buffer instead.

## Prototype ideas from the survey, in suggested order

1. **`/tabmap`** (an evening): dump every tab, normalise URLs and mark duplicates. Claude groups the tabs by subtopic, labels each source's type, and suggests keep, close or read later. The result goes on a page with checkboxes that the session reads back before closing the chosen tabs. On Ubuntu the dump step needs a different reader (see the table above).
2. **Source cards** (a weekend): a SIFT check on each kept URL, with verdicts cached per domain.
3. **Session trail** (an evening): rebuild the path of a research session from the History database and label the directions taken. It works on Ubuntu.
4. **Claim grid** (a weekend): claims against sources, showing which sources repeat each other, which is the original, and which claims are disputed.
5. **`/scout`** (an evening): a reading plan that puts primary sources first, made before opening any tabs.
6. **A local app** (later): a small service with local clustering, and an extension that turns the groups into real Chrome tab groups.

## Open: the next grilling round

These follow from the round 3 answers and haven't been asked yet:

- **How Claude reads tabs on each device.** On the work machine, a History-file reader or a small extension of Jet's own, subject to policy. On the iPhone, sharing links versus sync.
- **Where you talk to Claude about the tabs.** The terminal session, comments on the map page, or a browser side panel. This decides the interop design.
- **Which prototype first, and on which machine.** `/tabmap` on the Mac is ready to build. On the work machine, the session trail from History may be the quicker first step.
- **Build size,** once the prototypes have run.

The interop findings from 28 Nov apply to both machines. The only path today from browser back to a session is comments on claude.ai artifacts. Nothing yet sends a page or selection to a particular session, or links a task to its tabs.
