# AI browsers and browser-style AI apps: landscape scan (as of 28 Nov 2026)

Scope note: this was a short scan of about 16 searches and fetches. Dates for late-2026 events come mostly from trade press. Items marked UNVERIFIED were not confirmed by a source in this pass.

## Do any of these beat the Claude-native tools (Claude in Chrome, the Claude desktop app's built-in browser, Playwright MCP) for a terminal Claude Code developer?

### Takeaway
No, not for Jet's uses (research, viewing claude.ai artifacts, testing localhost UI, viewing prototypes). Most of these products put a non-Claude agent inside the user's signed-in browser, which is the risk profile Jet wants to avoid. Opera Neon is the only one with a direct Claude Code hook: an MCP connector that lets Claude Code drive a live Neon session. It costs about $19.90/month and still acts in a signed-in browser. Playwright MCP stays the best fit for localhost and prototype testing because its browser is isolated and scriptable, and it runs on Linux.

### Cited Findings

**Product rundown**

- **ChatGPT Atlas (OpenAI): discontinued.**
  - Launched 21 Oct 2025 on macOS only. Windows, iOS and Android were "coming soon", and agent mode was a preview for Plus, Pro and Business — [OpenAI](https://openai.com/index/introducing-chatgpt-atlas/).
  - OpenAI's launch page now reads: "Atlas has since been deprecated" — [OpenAI](https://openai.com/index/introducing-chatgpt-atlas/).
  - OpenAI announced the retirement on 9 Jul 2026 alongside ChatGPT Work. Atlas shut down on 9 Aug 2026, and bookmarks and history did not transfer automatically — [TechCrunch](https://techcrunch.com/2026/07/09/openai-is-shutting-down-atlas-but-its-ai-browser-ambitions-are-still-growing/); [The Register](https://theregister.com/ai-and-ml/2026/07/10/openais-atlas-browser-doesnt-make-it-to-its-first-birthday/5269818); [OpenAI Help](https://help.openai.com/en/articles/20001371).
  - Its replacement is a built-in browser in the ChatGPT desktop app that can log into accounts and download files, plus a cloud browser on OpenAI's servers. OpenAI also offers a ChatGPT/Codex extension for Chrome — [Engadget](https://engadget.com/2212701/openai-browser-isnt-dead); [TechRadar](https://techradar.com/pro/openai-shuts-down-its-atlas-browser-after-not-even-a-year).
  - Security: researchers showed prompt injection within days of launch, including a hidden instruction that made the agent write a resignation email — [Futurism](https://futurism.com/artificial-intelligence/openai-browser-victim-prompt-injection-attacks); [Malwarebytes](https://www.malwarebytes.com/de/blog/news/2025/10/openais-atlas-browser-leaves-the-door-wide-open-to-prompt-injection).
  - In Dec 2025 OpenAI said prompt injection is "an open challenge for agent security… we expect to continue working on for years to come". It described an LLM-based automated attacker it trained to find injections — [OpenAI](https://openai.com/index/hardening-atlas-against-prompt-injection).
  - Claude integration: none.

- **Perplexity Comet.**
  - A Chromium AI browser with an agentic assistant. It became free (the paywall went away around Oct 2025), reached Android on 20 Nov 2025 and iOS in March 2026 — [TechCrunch](https://www.techcrunch.com/2025/11/20/perplexity-brings-its-ai-browser-comet-to-android/); [Engadget](https://engadget.com/apps/perplexitys-comet-ai-browser-is-now-available-for-iphones-183947569.html). Sources disagree on the exact dates.
  - Desktop: Windows and macOS. As of Oct 2025, Linux was only "in planning stages" — [FOSS Force](https://fossforce.com/?p=2255378). I found no confirmed Linux build as of Nov 2026.
  - Security (worst in the category):
    - Brave showed indirect prompt injection through a Reddit comment — [Brave](https://brave.com/blog/comet-prompt-injection/). An update to that post says Perplexity's fixes were later defeated — [Simon Willison](https://simonwillison.net/2025/Oct/21/unseeable-prompt-injections/).
    - Brave also showed "unseeable" injections in screenshots: faint text that OCR reads and the model follows. Brave reported it on 1 Oct 2025 and published on 21 Oct 2025 — [Brave](https://brave.com/blog/unseeable-prompt-injections/).
    - A single less-established review mentions "a string of 2026 security incidents" and says browsing context is used for ad targeting — [review blog](https://baeseokjae.github.io/posts/perplexity-comet-browser-review-2026/). UNVERIFIED.
  - Claude integration: UNVERIFIED. Perplexity Pro has historically let users pick Claude models, but I did not confirm this for Comet's agent in this pass. There is no Claude Code or MCP hook.

- **Dia (The Browser Company, owned by Atlassian).**
  - Atlassian bought The Browser Company for $610M in 2025 — [Computerworld](https://www.computerworld.com/article/4053130/atlassian-exec-details-the-610m-browser-company-acquisition.html); [Atlassian](https://www.atlassian.com/blog/announcements/atlassian-acquires-the-browser-company).
  - Dia is a Chromium AI-first browser on macOS. Windows 11 support arrived around Oct 2026; Windows 10 is blocked and there is no Linux build — [PiunikaWeb](https://piunikaweb.com/2026/10/07/dia-browser-windows-launch/); [comss.ru](https://www.comss.ru/page.php?id=22558). The same report says the "full agentic experience is still not here" on Windows.
  - Pricing: the browser is free. AI features move to a subscription after a 14-day trial, and an email sign-in is required — [comss.ru](https://www.comss.ru/page.php?id=22558) (a single catalogue source). TechCrunch says Arc's features stay free in Dia and AI is optional — [TechCrunch](https://techcrunch.com/2026/10/22/arc-browser-sunsets-december-22-as-the-browser-company-doubles-down-on-dia/).
  - Security: I found no published injection research against Dia in this pass.
  - Claude integration: UNVERIFIED. I found no source on which models Dia uses.

- **Arc: not in maintenance mode, being shut down.**
  - Feature development stopped in 2025. On 22 Oct 2026 the company announced the sunset and closed new sign-ups.
  - On 23 Nov 2026 Arc Search on mobile lost its AI features and sync.
  - On **22 Dec 2026** Arc stops working on Mac and Windows. Accounts are deactivated and data deleted within 30 days. Import into Dia is offered.
  - The company cited the cost of keeping a browser secure in the AI era — [TechCrunch](https://techcrunch.com/2026/10/22/arc-browser-sunsets-december-22-as-the-browser-company-doubles-down-on-dia/); [arc.net](https://arc.net/).

- **Gemini in Chrome.**
  - What it is: a Gemini side panel in Chrome, plus "auto browse", an agent that completes tasks for you. Auto browse is rolling out gradually; it is unavailable to managed (Workspace/enterprise) users and to under-18s — [Google Help: auto browse](https://support.google.com/chrome/answer/16821166); [Google Admin Help](https://support.google.com/chrome/a/answer/16291696).
  - Platforms: Google's help names Windows, macOS and Chromebook Plus. Linux is not listed — [Google Help](https://support.google.com/chrome/answer/16283624?hl=EN).
  - Agentic browsing was first unveiled in Sep 2025 — [TechCrunch](https://techcrunch.com/2025/09/18/google-brings-gemini-in-chrome-to-us-users-unveils-agentic-browsing-capabilities-and-more/).
  - Cost and auto-browse tier: UNVERIFIED in this pass. Security research: none found in this pass.
  - Claude integration: none native. Claude in Chrome is a separate Anthropic extension that runs in the same Chrome.

- **Microsoft Edge: Copilot Mode has been retired.**
  - Copilot Mode launched in Oct 2025 on Windows and Mac, with Actions and Journeys — [Microsoft Edge blog](https://blogs.windows.com/msedgedev/2025/10/23/meet-copilot-mode-in-edge-your-ai-browser/).
  - In May 2026 Microsoft retired Copilot Mode as a separate mode and folded its features into standard Edge — [Microsoft Edge blog, 13 May 2026](https://blogs.windows.com/msedgedev/2026/05/13/new-updates-to-edge-across-desktop-and-mobile/).
  - Actions became "Browse with Copilot". It runs on Edge desktop, only for US Microsoft 365 Premium subscribers, with usage limits. Journeys is free in English-language markets — [Microsoft Edge blog](https://blogs.windows.com/msedgedev/2026/05/13/new-updates-to-edge-across-desktop-and-mobile/).
  - Linux: UNVERIFIED. Edge itself runs on Linux, but no source says the Copilot features do.
  - Security research and Claude integration: none found.

- **Opera Neon.**
  - A paid agentic browser that opened to everyone in Dec 2025 at $19.90/month, with bundled models (one report says GPT-5.1). It can open and close tabs, compare sources and complete transactions — [TechCrunch](https://techcrunch.com/2025/12/11/opera-wants-you-to-pay-20-a-month-to-use-its-ai-powered-browser-neon); [MacRumors](https://www.macrumors.com/2025/12/11/opera-neon-ai-browser-ends-waitlist/).
  - **Claude integration (the only direct one found):** On 31 Mar 2026 Opera added an MCP Connector. External AI clients, Claude Code included (there is a preset), can connect over an authenticated MCP server URL. They can then act in the live Neon session: extract content, take screenshots, fill forms, open tabs and search. It requires a Neon subscription — [Opera Neon](https://operaneon.com/news/opera-neon-adds-mcp-connector-to-the-browser); [Neowin](https://www.neowin.net/news/opera-neon-now-lets-external-ai-agents-like-chatgpt-and-claude-control-your-browser/); [BetaNews](https://betanews.com/article/opera-neon-now-lets-ai-tools-control-your-browser-in-real-time/).
  - A simpler "Browser Connector" later reached Opera One and Opera GX — [9to5Mac](https://9to5mac.com/?p=1048306) (detail seen only in a search summary).
  - Platforms: the Neon desktop OS list was not confirmed in this pass. Opera's mainstream browser (Aria) runs on Linux — [FOSS Force](https://fossforce.com/?p=2255378).
  - Security: Brave found a Neon injection issue. Opera fixed it and asked Brave to disclose it — [Brave](https://brave.com/blog/unseeable-prompt-injections/).
  - Gartner's advisory names Neon alongside Comet and Atlas — [Gartner via The Register](https://www.theregister.com/2025/12/08/gartner_recommends_ai_browser_ban).

- **Brave Leo / AI browsing.**
  - Agentic "AI browsing" has been behind an opt-in flag since Dec 2025, and early access reached all release channels in May 2026 — [Brave](https://brave.com/blog/ai-browsing/); [Privacy Guides](https://www.privacyguides.org/news/2025/12/12/brave-adds-experimental-agentic-ai-browsing-feature/); [TechRadar](https://techradar.com/pro/brave-leo-ai-review).
  - It has the best-designed isolation in the category:
    - It runs in a separate, brand-new profile, so the agent cannot use your normal cookies and logins.
    - It is blocked on internal pages, non-HTTPS pages, the Web Store and Safe-Browsing-flagged sites.
    - Brave says it does not train on user data — [Brave](https://brave.com/blog/ai-browsing/).
  - Platforms: Linux (deb, rpm, Flatpak, Snap and others), Windows, macOS, Android and iOS — [FOSS Force](https://fossforce.com/?p=2255378). Whether AI browsing specifically works on Linux is UNVERIFIED.
  - Cost: Leo has free and Premium tiers. The tier needed for AI browsing is UNVERIFIED. Claude integration: UNVERIFIED in this pass; Leo has historically offered Claude models.

- **Genspark AI Browser.** Windows and Mac. It offers on-device free models (Genspark claims 169 open-weight models) and an agent — [TestingCatalog](https://testingcatalog.com/genspark-launches-ai-browser-with-free-on-device-models-for-windows-and-mac); [Genspark](https://www.genspark.ai/de/blog/genspark-ai-browser-and-on-device-free-ai). No Linux build found. Security research and Claude integration: none found.

- **Fellou.**
  - An "agentic browser" for automating work across sites, on macOS and Windows — [TechCrunch](https://techcrunch.com/?p=3041591); [Slashdot directory](https://slashdot.org/software/comparison/Fellou-vs-Genspark-AI-Browser/).
  - Brave showed that Fellou sends page content to the model just by navigating to a page, so a malicious page can hijack it — [Brave](https://brave.com/blog/unseeable-prompt-injections/).

- **Strawberry.** "Companion" agents that run multi-step tasks. Linux status conflicts: a July 2025 forum post says there is no Linux build — [Garuda forum](https://forum.garudalinux.org/t/do-you-think-the-linux-world-needs-a-browser-like-this/45050.md). Treat it as no Linux. Security research and Claude integration: none found.

- **BrowserOS.** An open-source (AGPLv3) Chromium AI browser on Linux (AppImage, deb), Windows and macOS — [FOSS Force](https://fossforce.com/?p=2255378). Whether it supports Claude or MCP is UNVERIFIED in this pass, though it is likely bring-your-own-model.

**Browser-style AI apps (desktop apps with an embedded browser around an agent)**
- ChatGPT desktop app (ChatGPT Work, from Jul 2026): a built-in browser that can log in and download, plus a remote cloud browser — [Engadget](https://engadget.com/2212701/openai-browser-isnt-dead); [TechCrunch](https://techcrunch.com/2026/07/09/openai-is-shutting-down-atlas-but-its-ai-browser-ambitions-are-still-growing/). This is the direct counterpart to the Claude desktop app's built-in browser. Linux availability is UNVERIFIED.
- Fellou CE (Concept Edition) runs cross-app desktop tasks — [TechCrunch](https://techcrunch.com/?p=3041591).
- The trend is clear: OpenAI and The Browser Company/Atlassian are both consolidating browser agents into apps, and standalone AI browsers are being shut down (Atlas, Arc) or folded into the main product (Edge Copilot Mode).

### Inferences
- **Localhost UI testing and prototypes:** Playwright MCP is still the best tool. It uses a fresh browser with no sign-ins, runs on macOS and Ubuntu, and Claude Code drives it directly. Nothing in this scan improves on that.
- **Viewing claude.ai artifacts:** this needs a claude.ai sign-in, so the options are Claude in Chrome (in Jet's real Chrome) or the Claude desktop app's built-in browser, which keeps its own sign-ins separate from his everyday browser. Neither depends on any third-party AI browser.
- **Research:** Claude Code's own WebSearch and WebFetch tools cover this without a signed-in browser. An AI browser adds a second vendor's agent and a second prompt-injection surface with no Claude-side benefit.
- **Opera Neon's MCP connector** is the only real "Claude Code drives a third-party AI browser" option. It costs $19.90/month and gives Claude a live, signed-in session, which works against Jet's caution. It is not worth it over the free Claude-native tools.
- **Brave's separate-profile design** is the pattern to copy: an agent never shares the profile you use every day. The Claude desktop app's built-in browser and Playwright MCP's fresh profile already work this way.

### Gaps
- Whether Claude in Chrome and the Claude desktop app's built-in browser run on Linux was not checked in this pass. The Claude desktop app is believed to be macOS and Windows only (UNVERIFIED).
- Gemini auto-browse pricing tier, Brave AI browsing tier, and the models Dia uses were not confirmed.
- Opera Neon's desktop OS list, including Linux, was not confirmed.
- Whether Comet's 2026 security incidents happened is UNVERIFIED; the only source is a single blog review.

## Which run on Linux (Ubuntu)?

### Takeaway
Few. Brave (with Leo), Opera's mainstream browser, BrowserOS, and Chrome and Edge themselves run on Linux. None of the flagship agentic products are documented for Linux: Gemini auto browse, Comet, Dia, Genspark, Fellou and Strawberry. Atlas never shipped on Linux and is now gone.

### Cited Findings
- As of Oct 2025, only three AI browsers supported Linux: BrowserOS, Brave and Opera (Aria). Comet's Linux version was "in planning stages" — [FOSS Force](https://fossforce.com/?p=2255378).
- Google's Gemini in Chrome help names Windows, macOS and Chromebook Plus only — [Google Help](https://support.google.com/chrome/answer/16283624?hl=EN). A 2025 report said it was unclear whether Linux would get it — [gHacks](https://www.ghacks.net/2025/05/21/google-is-bringing-gemini-ai-to-chrome-for-windows-and-mac/).
- Dia runs on macOS and on Windows 11 (since around Oct 2026) — [PiunikaWeb](https://piunikaweb.com/2026/10/07/dia-browser-windows-launch/). Genspark runs on Windows and Mac — [TestingCatalog](https://testingcatalog.com/genspark-launches-ai-browser-with-free-on-device-models-for-windows-and-mac). Fellou runs on macOS and Windows — [Slashdot](https://slashdot.org/software/comparison/Fellou-vs-Genspark-AI-Browser/).
- Atlas launched on macOS only before it was retired — [OpenAI](https://openai.com/index/introducing-chatgpt-atlas/).

### Inferences
- On the Ubuntu work machine, Playwright MCP, which runs headless or headed Chromium, is the dependable option. Brave's opt-in AI browsing is the only isolated agentic browser that plausibly works there.

### Gaps
- Whether the following work on Linux was not confirmed: Brave AI browsing, Opera Neon, Edge Copilot features, the ChatGPT desktop app, and Claude in Chrome. Also not checked: any work-machine policy on browsers, given that Gartner tells enterprises to block AI browsers.

## What's the general security consensus on agentic browsers?

### Takeaway
The consensus is strongly cautious. Gartner told CISOs to block all AI browsers for now. OWASP and the vendors themselves treat prompt injection as unsolved, to be managed with tight permissions and monitoring rather than fixed. OpenAI said it expects to keep working on it "for years". Brave calls indirect prompt injection a systemic problem across the whole category.

### Cited Findings
- **Gartner:** the advisory "Cybersecurity Must Block AI Browsers for Now" (1 Dec 2025; analysts Dennis Xu, Evgeny Mirolyubov, John Watts) tells CISOs to block all AI browsers until enterprise-ready versions are generally available — [The Register](https://www.theregister.com/2025/12/08/gartner_recommends_ai_browser_ban); [Gartner abstract](https://www.gartner.com/en/documents/7211030).
  - It says defaults favour user experience over security and calls indirect prompt injection "the primary new threat facing all agentic browsers" — [TechRadar](https://www.techradar.com/pro/security/gartner-advisory-states-ai-browsers-are-not-your-friend-and-are-putting-your-business-at-risk); [Infosecurity](https://infosecurity-magazine.com/news/gartner-calls-for-pause-ai-browsers).
  - Organisations with low risk tolerance "may need to block AI browsers for the longer term".
  - Critics reply that prompt injection threatens every agent, not just browsers — [Security Boulevard](https://securityboulevard.com/2025/12/gartners-ai-browser-ban-rearranging-deck-chairs-on-the-titanic/).
- **OWASP:** prompt injection is LLM01 in the 2026 LLM Top 10. OWASP has also published a Top 10 for Agentic Applications, where prompt injection maps to six of the ten categories. It advises treating injection as an ongoing operational risk, using tightly scoped permissions and continuous monitoring, because no definitive fix is known — [SD Times](https://sdtimes.com/security/prompt-injection-tops-2026-owasp-genai-llm-top-ten-vulnerabilities/); [Help Net Security](https://helpnetsecurity.com/2026/06/11/owasp-prompt-injection-ai-security-failures); [HUMAN](https://www.humansecurity.com/learn/blog/owasp-top-10-agentic-applications/). I found no OWASP guidance written specifically for browser agents.
- **Brave:** indirect prompt injection "is not an isolated issue, but a systemic challenge facing the entire category of AI-powered browsers". Its findings cover Comet, Fellou and Opera Neon — [Brave](https://brave.com/blog/unseeable-prompt-injections/).
- **OpenAI:** said "prompt injection remains an open challenge… for years to come" — [OpenAI](https://openai.com/index/hardening-atlas-against-prompt-injection).
- **The Browser Company:** cited the rising cost of browser security in the AI era as a reason to shut Arc down — [TechCrunch](https://techcrunch.com/2026/10/22/arc-browser-sunsets-december-22-as-the-browser-company-doubles-down-on-dia/).

### Inferences
- Jet's caution matches the consensus. The safe pattern is to keep the agent's browser away from the signed-in, everyday profile (Brave's separate profile, Playwright's fresh context, or the Claude desktop app's own browser). Where an agent must use real sign-ins, limit it to approved sites and watch what it does.

### Gaps
- The full Gartner report is paywalled; these notes rely on its public summary and press coverage. I found no academic papers or LayerX/Guardio write-ups in this short pass, though these are known to exist for Comet and Atlas.
