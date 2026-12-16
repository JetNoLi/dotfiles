# Research tab sprawl and source vetting: survey (28 Nov 2026)

The question: how do people deal with the overhead of browser research in late 2026, with AI help? Two problems. (a) Too many tabs on one topic, with sources and directions that overlap. (b) Vetting sources. Jet's setup: Claude Code in tmux on a Mac, Chrome as the browser, and an Ubuntu work machine. He wants ideas he can build himself.

Method: a short web pass (WebSearch and WebFetch), using official pages where they could be fetched. Prices come from aggregator sites unless I say "official". Anything I could not confirm is marked **[unverified]**. Nothing was installed.

Related notes in this folder: `ai_browsers_scan.md` (Dia, Comet, Atlas and Arc status), `claude_in_chrome.md` (Claude in Chrome sees only its own tab group, not all of Jet's tabs).

---

## 1. Tools and products

Every product here takes one of five approaches:

- **A. Park and restore.** Save the tabs away and close them.
- **B. Group or cluster.** Sort tabs into topics.
- **C. Chat across tabs.** Ask an AI questions over several pages at once.
- **D. Corpus plus grounded answers.** Collect sources into a set and get answers that cite them.
- **E. Spatial map or knowledge graph.** Lay sources out visually, or link them automatically.

Only two of them deduplicate: Raindrop (by exact URL) and some AI tab extensions. **None of them vets sources** except the academic tools (Consensus, Elicit, scite), and those only cover papers.

### Tab managers (approaches A and B)

| Tool | What it does | Platform / cost | Approach |
|---|---|---|---|
| OneTab | Turns every open tab into a single list page with one click. | Chrome/Firefox/Edge; free ([Toolradar](https://toolradar.com/tools/onetab/pricing)) | A |
| Toby | Saves tabs as "cards" in collections on the new-tab page. | Chrome ext.; free tier capped at 60 cards and 3 collections; paid around $6/member/mo **[unverified: aggregators disagree]** ([Toolradar](https://toolradar.com/compare/toby-vs-workona), [SupaSidebar](https://supasidebar.com/blog/toby-vs-onetab-vs-supasidebar)) | A |
| Workona | Workspaces per project: tabs, docs and resources that are saved and restored together. | Chrome ext.; paid tiers, price unclear **[unverified]** ([Toolradar](https://toolradar.com/tools/workona)) | A, B |
| Chrome tab groups + Tab organizer | Built in. The organizer suggests groups from your open tabs, one group at a time, or you right-click and choose "Organize similar tabs". It is off by default, under the experimental AI settings ([Google support](https://support.google.com/chrome/answer/14519765)). | Chrome; free | B |
| Chrome tab declutter | Archives tabs that have been idle a while. It shipped on Android. On desktop it is only a Canary flag that flags tabs older than 7 days; no desktop release confirmed ([Windows Report](https://windowsreport.com/this-is-how-desktop-chromes-new-feature-lets-you-declutter-tab-bar/)). | Chrome | A |
| Arc Spaces | Arc archived unpinned tabs after 12 hours. Arc stops working on **22 Dec 2026** ([TechCrunch](https://techcrunch.com/2026/10/22/arc-browser-sunsets-december-22-as-the-browser-company-doubles-down-on-dia/)). | Mac/Win; dead | A, B |
| Firefox AI tab groups | Runs **entirely on the device**: MiniLM embeddings of titles plus a logistic-regression scorer suggest which tabs belong in a group, and a 57 MB T5 model names the group ([Mozilla blog, Nov 2025](https://blog.mozilla.org/en/firefox/ai-tab-groups/)). | Firefox; free | B. Its design is worth copying, see section 3 |
| AI tab-grouper extensions (Tabby Grouper, AI Tab Grouper, Tab Triage AI, TabLab) | Send tab titles and URLs to an LLM you choose and create Chrome tab groups. Tab Triage AI also closes exact-URL duplicates. TabLab (MIT licence) runs Transformers.js embeddings locally and draws a "semantic map" ([TabLab repo](https://github.com/aicrafted/tab-lab), [Tabby Grouper](https://paulyylin.github.io/Tabby-Grouper/README.en.html)). Quality and maintenance not checked **[unverified]**. | Chrome; mostly free, bring your own API key | B, plus dedupe |

### Research workspaces (approaches D and E)

| Tool | What it does | Platform / cost | Approach |
|---|---|---|---|
| NotebookLM | You add sources; it answers only from them, with citations. "Fast Research" (formerly Discover sources) and "Deep Research" go out and find sources, then import the report and every source it used ([Google blog](https://blog.google/technology/google-labs/notebooklm-deep-research-file-types/)). In June 2026 it gained agentic research and visible reasoning steps, paid tier only ([TechCrunch](https://techcrunch.com/2026/06/08/notebooklms-new-update-will-help-you-build-source-repository-from-chat/)). One source says Plus costs $4.99/mo and the product was renamed "Gemini Notebook" **[unverified, single source]** ([Glasp](https://glasp.co/articles/notebooklm-2026)). | Web/mobile; free tier plus paid | D |
| Perplexity Spaces / Pages | Spaces are standing collections for a topic, with your instructions, files and shared access. Pages turn a thread into a published article. Pro is around $20/mo **[unverified: aggregators only]** ([DEV](https://dev.to/techsifted/perplexity-ai-pricing-2026-free-vs-pro-vs-max-vs-enterprise-compared-1h30)). | Web; Pro | D |
| Elicit | Searches papers, extracts data into tables, supports systematic reviews. Basic free, Pro $49/user/mo, Scale $229 (billed annually) ([official pricing](https://elicit.com/pricing)). | Web | D, plus vetting for papers |
| Consensus | Answers from papers. The "Consensus Meter" shows a yes/no split across studies and tags study design. Sources disagree on whether the meter weights study quality ([CASRAI guide](https://casrai.org/guides/consensus-ai-search-engine-guide)). The official pricing page shows no prices ([consensus.app/pricing](https://consensus.app/pricing/)). | Web | D, plus vetting |
| scite | "Smart Citations" sort each citing statement into supporting, contrasting or mentioning. That is a citation trail you can read. Around $12/mo Basic, $40 Pro, no free plan **[unverified]** ([CostBench](https://costbench.com/software/ai-research-tools/scite/)). | Web, ext. | Vetting (citation trail) |
| Heptabase | A whiteboard and card-based research tool: you lay sources and notes out in space. Pro is around $108/yr; the higher tiers only buy more AI usage **[unverified]** ([usagepricing](https://usagepricing.com/blueprint/heptabase)). | Mac/Win/Linux/web | E |
| Obsidian Web Clipper | Clips a page to Markdown in your vault using templates. "Interpreter" runs an LLM over the page to fill template fields. Providers include Anthropic and local Ollama ([Obsidian help](https://obsidian.md/help/web-clipper/interpreter)). | Chrome/Firefox/Safari; free, you pay for the LLM | D (local corpus) |
| Readwise Reader | A read-later app with highlights and an AI helper (Ghostreader). Around $9.99/mo billed annually, 30-day trial **[unverified]** ([ReadLess](https://www.readless.app/blog/readwise-reader-pricing-2026)). | All platforms | A, D |
| Raindrop.io | A bookmark manager. **Duplicate finder** (Pro only): exact URL match after it normalises the protocol, "www", trailing slash, tracking parameters and #fragments. Also a broken-link finder ([Raindrop help](https://help.raindrop.io/duplicates)). | All platforms; free plus Pro | A, plus dedupe. Its URL normalisation rules are worth copying |
| Recall | Summarises pages and videos, extracts keywords, and **links items automatically** into a self-organising knowledge graph. $0 to $38/mo across three plans **[unverified]** ([G2](https://www.g2.com/products/recall-recall/pricing), [Firefox listing](https://addons.mozilla.org/firefox/addon/getrecall/)). | Chrome/Firefox ext., web | E |
| Glasp | A social web highlighter: you highlight pages and see what others highlighted. Free tier **[unverified pricing]**. | Chrome ext. | D (light) |

### AI browsers (approach C)

- **Dia** (Atlassian). You can @-mention several tabs in one chat ("compare these three hotels in a chart"). It also reads your history. Reviewers say results are "hit or miss". Mac and Win 11; free with chat limits, Pro for unlimited ([Android Authority](https://www.androidauthority.com/dia-browser-hands-on-3568966/), [Windows Forum](https://windowsforum.com/news/dia-ai-browser-for-windows-tab-chat-chrome-import-and-privacy-tradeoffs.451552/)).
- **Comet** (Perplexity, free). Its assistant can group or close idle tabs and clean up duplicates ([TestingCatalog](https://testingcatalog.com/perplexity-is-developing-natural-language-tab-control-for-comet-browser), [TechSpot](https://www.techspot.com/downloads/7794-comet.html)). The "Search tabs" panel matches only titles and URLs ([Windows Report](https://windowsreport.com/comet-browser-tab-search/)). The current scope is not in official docs **[unverified]**.
- **Gemini in Chrome** can share up to 10 recent tabs into one chat ([Google support](https://support.google.com/chrome/answer/16283624)). "Ask Gemini about this group" (a whole tab group) was in Canary testing in July 2026 ([Windows Report](https://windowsreport.com/chrome-will-let-you-ask-gemini-about-tab-groups/)). Chrome for iOS is testing a multi-tab picker ([PiunikaWeb](https://piunikaweb.com/2026/07/24/chrome-for-ios-gemini-support-for-multiple-tabs/)).
- **Opera Aria / Neon**: "close or group tabs by topic" ([TechRadar](https://www.techradar.com/computing/artificial-intelligence/operas-new-ai-feature-brings-order-to-your-browser-tab-chaos)). See `ai_browsers_scan.md` for Neon's MCP hook.

**What's missing:** nobody joins clustering, overlap detection and vetting into one view. The AI browsers answer questions *across* tabs, but none says "these 4 tabs repeat the same vendor press release; keep the primary one." That missing piece is exactly what Jet could build.

---

## 2. Source vetting

### The methods people use

- **SIFT** (Mike Caulfield): **S**top; **I**nvestigate the source; **F**ind better coverage; **T**race claims, quotes and media to the original context ([hapgood.us/sift](https://hapgood.us/sift/), [Web Literacy for Student Fact-Checkers](https://pressbooks.pub/webliteracy/chapter/four-strategies/)). The principle under it is **lateral reading**: leave the page and see what *others* say about the source, rather than judging it by how it looks ([CMU guide](https://libguides.cmich.edu/web_research/lateral)).
- **The usual credibility signals**, which a script can mostly turn into checks:
  - **Primary or secondary:** is this the spec, paper, changelog, official docs or the author's own repo, or a summary of one?
  - **Publication and update date**, compared with how fast the topic moves.
  - **Author:** a named person with a track record, or none.
  - **Vendor content:** the publisher sells the thing it recommends. Watch for affiliate "best X 2026" lists and comparison sites. This survey met many of those: Toolradar, aitoolsatlas, activepieces and others gave conflicting prices, and the official pages settled them.
  - **Citation trail:** does it link to its sources, and do those links support it?
  - **Agreement across sources:** do *independent* sources agree? Ten articles quoting one press release count as one source.
- **Lookups you can automate:** Wikipedia's "Reliable sources/Perennial sources" list (per-domain reliability verdicts) **[not fetched this pass]**. Google's "About this result". NewsGuard and Ground News cover news bias and ratings **[not checked]**. For papers: scite's supporting or contrasting labels, and Retraction Watch.

### Tools that automate part of it

- **Caulfield's SIFT Toolbox for Claude** (Apr 2025). It is a prompt for a Claude Project. It makes Claude propose searches for you to approve, look for *conflicting* sources, and return fixed sections in order: verified facts table, errors and corrections, **source reliability assessment table**, revised summary and verdict ([Substack](https://mikecaulfield.substack.com/p/sift-toolbox-for-claude-and-chatgpt)). The current version is at [checkplease.neocities.org](https://checkplease.neocities.org/). Its successor is **"Deep Background"** ([Substack](https://mikecaulfield.substack.com/p/deep-background-gpt-released)). Caulfield says it reduces hallucinations, but that is his own testing, not independent **[unverified claim]**. This is the most directly reusable piece in the survey: Jet's vetting skill could start from this structure.
- **Consensus, Elicit and scite** automate parts of vetting, but only for academic papers (study design, citation stance).
- **NotebookLM, Perplexity and Dia** cite sources but do not *rate* them.
- **No consumer tool found** rates the web pages in a set of open tabs for primary or secondary, vendor interest, or how fresh they are.

---

## 3. Patterns and plumbing for an agent working on tabs

### Ways to read Chrome tabs on Jet's machines

| Method | What it sees | Notes |
|---|---|---|
| **AppleScript** (`osascript`) | Every window and tab, with title and URL, in the running Chrome. It can also close a tab or set the active one. | Mac only. Several ready-made gists and scripts exist ([Apple dev forum](https://developer.apple.com/forums/thread/741224), [save-chrome-tabs-to-markdown](https://www.github.com/tIsGoud/save-chrome-tabs-to-markdown)). Read-only and needs no extension. The best first step. Chrome's AppleScript dictionary probably doesn't expose tab groups **[unverified]**. |
| **History SQLite** | `~/Library/Application Support/Google/Chrome/<Profile>/History`: the `urls` table and the `visits` table (join on `visits.url = urls.id`). | Locked while Chrome runs, so **copy it first**. Times are microseconds since 1601: `datetime(t/1000000-11644473600,'unixepoch')` ([forensics.wiki](https://forensics.wiki/google_chrome/), [Velociraptor](https://docs.velociraptor.app/artifact_references/pages/macos.applications.chrome.history)). Works on Ubuntu too (`~/.config/google-chrome`). `visits.from_visit` links each visit to the one before it, so you can rebuild how you got to a page **[from memory; check the schema]**. |
| **chromium-sync-mcp** | An MCP server that reads local profile files: `get_tabs_all_devices` (synced tabs from LevelDB, so possibly the iPhone too), `get_tabs_local`, `get_history`, bookmarks. | Linux, Mac and Windows; Apache-2.0; **0 stars, 9 commits**, so it is untested in the wild ([GitHub](https://github.com/jaidhyani/chromium-sync-mcp), [PyPI](https://pypi.org/project/chromium-sync-mcp/)). Read-only. It is the only route found to **synced iPhone tabs**, the gap noted in `claude_in_chrome.md`. Read the code before use. |
| **mcp-chrome** (hangwin) | A Chrome extension plus an npm bridge, served over HTTP on `127.0.0.1:12306/mcp`. Tools include `get_windows_and_tabs`, `chrome_close_tabs`, `chrome_history`, bookmarks, and `search_tabs_content` ("semantic search across tabs" from a built-in vector store). | 12.6k stars, MIT ([GitHub](https://github.com/hangwin/mcp-chrome)). It can also navigate and inject scripts into your **signed-in** Chrome, the risk Jet already turned down. Read its code, don't adopt it. |
| chrome-history-mcp-server, Browser Control MCP | History only (read-only SQLite), and Firefox respectively ([Glama](https://glama.ai/mcp/servers/@ananddharne/chrome-history-mcp-server/tree/b4863a03ab67ae6b050edfbc589e6f73fb2f1080), [mcpservers](https://mcpservers.org/servers/eyalzh/browser-control-mcp)). | |
| **CDP** (`--remote-debugging-port`) | Every tab, plus page content. | Since **Chrome 136** the flag is ignored on the default profile; it needs a non-default `--user-data-dir` ([Chrome blog](https://developer.chrome.com/blog/remote-debugging-port)). So CDP can't read Jet's everyday tabs. That's fine for safety. |
| Claude in Chrome | Only its own tab group. | See `claude_in_chrome.md`. Note: the `today-capture` skill (`~/.claude/skills/today-capture/SKILL.md`) uses it for "capture my tabs", so it probably misses most tabs. AppleScript would see them all. |

### Agent patterns found

- **Cluster cheaply, label with the LLM.** Firefox's design: local embeddings of titles plus a cheap scorer do the grouping, and a small model only writes names. They found logistic regression beat DBSCAN clustering by about 18% and runs faster with thousands of tabs ([Mozilla](https://blog.mozilla.org/en/firefox/ai-tab-groups/)). For a few dozen tabs, sending titles and URLs straight to Claude is simpler and good enough.
- **Normalise URLs before deduping**, following Raindrop's rules ([Raindrop help](https://help.raindrop.io/duplicates)). Then dedupe on meaning ("same story, different outlet") as a second, LLM-judged step.
- **Bounded multi-tab chat** (Gemini's 10 tabs, Dia's @-mention) beats "read everything", because the user picks the set.
- **Propose, then confirm.** SIFT Toolbox shows its searches before running them. Comet asks before closing tabs. Every write action (closing tabs) goes past the user first.
- **I found no published write-up** of a Claude Code workflow that clusters a user's tabs ([search, Nov 2026]). The closest posts cover agents *opening* tabs for scraping. This seems to be open ground **[absence of evidence]**.

---

## 4. Prototype ideas for Jet's setup

Each builds on the one before, from glue scripts towards a local app.

### P1. `tabs` dump plus `/tabmap` skill (an evening)
- `~/.local/bin/chrome-tabs`: osascript → JSON lines `{window, index, title, url}`. Add a Python step that normalises URLs with Raindrop's rules and marks exact duplicates.
- Skill `/tabmap [topic]`: Claude reads the JSON and clusters by subtopic. For each tab it notes source type (primary docs, repo, paper, news, vendor blog, aggregator or listicle, forum) and overlaps ("same as #12"). It suggests **keep, close or read-later**.
- Output: an Artifact page with one section per cluster, keep/close checkboxes and a "close selected" button. Choices are stored with the `db` capability, and the session reads them back with ArtifactData. Then `chrome-tabs close <urls>` closes them through osascript after Jet confirms. Read-later items go to an Apple Note or a markdown file.
- Risk: titles alone mislead (for example "Untitled" or "Home"). Fall back to WebFetch for unclear tabs, public pages only.

### P2. Source cards with a SIFT pass and a domain cache (a weekend)
- For each kept URL: the domain, publisher, author and date pulled from the page's metadata (`curl` plus a readability library), a primary-or-secondary guess, a vendor-interest flag, and one **lateral** search ("<domain> reliability" or "who owns <domain>").
- Store verdicts in `~/research/sources.db` (SQLite) keyed by domain, so a domain met once is free next time. Seed it with Wikipedia's perennial-sources list and Jet's own overrides ("toolradar = aggregator, don't trust prices").
- Base the prompt's output on Caulfield's SIFT Toolbox sections (the reliability table, the conflicting-sources search).

### P3. Claim matrix: overlap and agreement (a weekend)
- For one cluster: fetch the text, have Claude pull 5 to 15 key claims, and build a **claims × sources** grid: supports, contradicts or silent.
- What it gives Jet: "these 4 tabs carry the same claims, and 3 of them cite tab #2, so keep #2." Where independent sources disagree, the claim is marked contested. This is where "cross-source agreement" becomes concrete. It also finds the *primary* source by following the citation trail.

### P4. Session trail from history (an evening, Mac and Ubuntu)
- Copy the History SQLite file and pull visits in a time window (for example "the last 3 hours"). Rebuild the browsing tree from `from_visit` and the transition types, then have Claude label the **directions** taken: "went down the NotebookLM pricing path, abandoned".
- It covers tabs already closed, which a tab dump can't, and it works on the Ubuntu machine where AppleScript doesn't. It joins naturally to P1 as "what I looked at plus what's still open."

### P5. `/scout` before opening tabs (an evening)
- Prevention rather than cleanup. Given a topic, Claude makes a reading plan: 3 to 6 **primary** sources first (official docs, spec, repo, paper), then 2 or 3 independent secondary ones, with what each should answer. The plan goes on a page or a note. Jet opens only those tabs, and P1 later checks the tabs he did open against the plan.

### P6. Growing into a local app (later)
- A small daemon (Go, which Jet already uses for the deals scraper, or Python) keeps a `research.db`: topics, URLs, clusters, source verdicts, claims, keep/close decisions.
- Local embeddings (MiniLM, like Firefox's) cluster for free, and Claude is called only for labels, vetting and claims. A tiny Chrome extension using the `chrome.tabGroups` API would *apply* clusters as real tab groups. The page from P1 becomes the app's UI.
- Optionally use chromium-sync-mcp, after reading its code, to pull in synced iPhone tabs, which closes the gap that capturing tabs with Claude in Chrome leaves.

**Suggested order:** P1, then P2, then P4. P1 alone solves the "too many tabs" overhead. P2 is the vetting piece, and its cache makes it cheaper each time it runs. P3 gives the most insight but is the most expensive in tokens, so keep it for topics that matter.

---

## Open questions and gaps
- Most prices come from aggregators that disagree with each other (Toby, Workona, Perplexity, Readwise, Heptabase, Recall, scite, NotebookLM). Only Elicit's was confirmed on its own pricing page.
- Whether Chrome's AppleScript dictionary exposes tab groups: unverified. Whether chromium-sync-mcp really returns iPhone tabs: unverified (0-star repo).
- The current scope of Comet's tab-closing: unverified. The Wikipedia perennial-sources list was not fetched.
