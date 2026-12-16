# Playwright MCP, chrome-devtools-mcp, CLI/skill browsers, and WebFetch/WebSearch for Claude Code (state as of 28 Nov 2026)

Scope: four jobs: (1) web research, (2) viewing claude.ai artifact pages (signed-in), (3) testing UI changes on localhost / apps with Playwright tests, (4) looking at throwaway prototypes. User context: personal Mac + Ubuntu work machine, Claude Code in a terminal, already uses Playwright + Chromium for tests in one project.

## Playwright MCP (@playwright/mcp): setup, headed/headless, profiles, --extension, snapshot vs screenshot, token cost, Mac/Linux

### Takeaway
Playwright MCP installs with one `claude mcp add` line. By default it runs headed with a persistent profile kept per workspace, on macOS and Linux. It works from the accessibility tree rather than screenshots, and `--extension` attaches it to your real Chrome or Edge. Its own README now steers coding agents to playwright-cli plus skills and keeps MCP for "specialized agentic loops".

### Cited Findings
- Install: `claude mcp add playwright npx @playwright/mcp@latest`; requires Node.js 20+ — [playwright-mcp README](https://github.com/microsoft/playwright-mcp)
- Runs **headed by default**; `--headless` switches to headless. Docker image supports only headless Chromium — [README](https://github.com/microsoft/playwright-mcp)
- `--browser` accepts chrome, firefox, webkit, msedge; `--executable-path` for a custom binary — [README](https://github.com/microsoft/playwright-mcp)
- **Persistent profile is the default**, at `~/Library/Caches/ms-playwright/mcp-{channel}-{workspace-hash}` (macOS) and `~/.cache/ms-playwright/mcp-{channel}-{workspace-hash}` (Linux). The workspace hash separates profiles by project, and `--user-data-dir` overrides the location — [README](https://github.com/microsoft/playwright-mcp)
- "A persistent profile can only be used by one browser instance at a time". Parallel clients need `--isolated` or separate user data dirs — [README](https://github.com/microsoft/playwright-mcp)
- `--isolated` means "keep the browser profile in memory, do not save it to disk"; `--storage-state` loads cookies and localStorage from a file into an isolated session — [README](https://github.com/microsoft/playwright-mcp)
- `--extension` connects to a running Chrome or Edge through the "Playwright Extension" (Playwright MCP Bridge); related flags are `--background`, `--no-tab-group` and `--profile-dir-name`. `--cdp-endpoint` attaches to any CDP endpoint (`--cdp-timeout` defaults to 30000 ms) — [README](https://github.com/microsoft/playwright-mcp)
- Release history for extension mode: v0.0.86 (18 Nov) added resumable tab groups, a "Manage clients" page, and session naming and colours. v0.0.85 (9 Nov) added `--background`/`--no-tab-group` (needs extension 0.5.0+). v0.0.81 added `--profile-dir-name`. v0.0.79 dropped extension protocol v1 — [releases](https://github.com/microsoft/playwright-mcp/releases)
- Latest release seen: **v0.0.86, 18 Nov** (year not shown on the page; the sequence from v0.0.77 on 29 Jun suggests 2026). It is still a 0.0.x version — [releases](https://github.com/microsoft/playwright-mcp/releases)
- The default mode is the accessibility snapshot, which "uses Playwright's accessibility tree, not pixel-based input". `--caps vision` adds coordinate-based mouse tools for elements missing from the snapshot. Other opt-in caps include pdf, devtools (video/recording), storage, network (routing), testing and config — [README](https://github.com/microsoft/playwright-mcp); [releases](https://github.com/microsoft/playwright-mcp/releases)
- Token-related changes: v0.0.78 made snapshots less verbose "to cut noise and token use". v0.0.81 added `--image-responses only`. v0.0.83 let `browser_find` save matches to a file, and v0.0.84 gave it `maxResults` — [releases](https://github.com/microsoft/playwright-mcp/releases)
- Playwright MCP's tool schemas cost about 5.9k tokens upfront in 2025 (48 tools). Checkly says this is now mitigated because Claude Code loads tool definitions on demand and Playwright MCP "writes snapshots to disk and returns resource links instead of inlining them" — [Checkly, Stefan Judis, 30 Jul 2026](https://www.checklyhq.com/blog/mcp-vs-cli-token-efficiency/)
- Origin controls: `--allowed-origins` and `--blocked-origins` (blocklist checked first; default allows all). The README says they do **not** "serve as a security boundary" — [README](https://github.com/microsoft/playwright-mcp)
- File access is restricted to workspace roots by default. **`file://` navigation is blocked** unless `--allow-unrestricted-file-access` is set. `--allowed-hosts` defaults to localhost/loopback (this is about the server itself, not the pages it browses) — [README](https://github.com/microsoft/playwright-mcp)
- `browser_run_code_unsafe` "executes arbitrary JavaScript in the Playwright server process and is RCE-equivalent" — [README](https://github.com/microsoft/playwright-mcp)
- `--codegen` emits Playwright code in TS, Python, Java or C# (v0.0.79+), which helps turn an exploratory session into a test — [releases](https://github.com/microsoft/playwright-mcp/releases)
- Secrets: `--redact-url-params` (v0.0.84), which the notes call a convenience rather than a security feature. Console-log artifacts have redacted secrets since v0.0.77 — [releases](https://github.com/microsoft/playwright-mcp/releases)

### Inferences
- For local HTML prototypes, Playwright MCP blocks `file://` by default. Serve the file (e.g. `python3 -m http.server`) or pass `--allow-unrestricted-file-access`.
- The default persistent per-workspace profile means logins survive between sessions. That is convenient, but cookies collect quietly. `--isolated` plus `--storage-state` gives a deliberate, scoped login instead.
- Linux works for headed mode on a desktop session. On a headless Ubuntu box you would need `--headless`. The README does not cover Wayland or X specifics.

### Gaps
- I found no first-party per-page token figure for an accessibility snapshot in Nov 2026. ITNext's "Why does Playwright MCP use so many tokens?" returned 403. Treat per-page cost as dependent on the page.
- I did not verify the exact Chrome Web Store name or version of the Playwright MCP Bridge extension.

## chrome-devtools-mcp: what it adds, setup, attaching to a running Chrome

### Takeaway
Google's chrome-devtools-mcp is the DevTools-depth option. It has 63 tools (Puppeteer underneath) covering performance traces with insights, network request bodies, console with source-mapped stacks, Lighthouse, CSS inspection, heap snapshots and emulation. It ships as an MCP server, a CLI and a Claude Code plugin with skills. It attaches to your running Chrome via `--autoConnect` (Chrome M144+) or a remote-debugging port.

### Cited Findings
- It lets a coding agent "control and inspect a live Chrome browser", as an MCP server and a CLI. Capabilities: performance tracing with insights, network analysis, screenshots, console messages with source-mapped stack traces, and Puppeteer-based automation — [chrome-devtools-mcp README](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- Claude Code setup goes through the plugin: `/plugin marketplace add ChromeDevTools/chrome-devtools-mcp` then `/plugin install chrome-devtools-mcp@chrome-devtools-plugins`, which installs the server and its skills. The generic MCP config is `npx -y chrome-devtools-mcp@latest` — [README](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- CLI: `npm i chrome-devtools-mcp@latest -g`, then e.g. `chrome-devtools navigate_page 1 --url "..."`, `chrome-devtools stop` — [README](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- Skills shipped: `chrome-devtools`, `chrome-devtools-cli`, `a11y-debugging`, `cookie-debugging`, `debug-optimize-lcp`, `memory-leak-debugging`, `troubleshooting`. "Update the skills each time you update the MCP server or the CLI" — [raw README](https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/README.md)
- `--slim` "exposes a reduced set of tools" for basic browser tasks. This is the only token-related option documented — [README](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- 63 tools in total. Default categories: Input (10), Navigation (6), Emulation (2), Performance (3: `performance_start_trace`, `performance_stop_trace`, `performance_analyze_insight`), Network (2: `list_network_requests`, `get_network_request` with headers, cookies and bodies), Debugging (10: `evaluate_script`, `list_console_messages`, `get_console_message`, `get_css_styles`, `lighthouse_audit`, `screencast_start/stop`, `set_logpoints`, `take_screenshot`, `take_snapshot`). Gated categories: Memory/heap (14), network mocks, extensions, PWA, WebAuthn, WebMCP, third-party — [tool reference](https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/docs/tool-reference.md)
- The docs say "Prefer taking a snapshot over taking a screenshot". `take_snapshot` returns a text accessibility tree with uids. Lighthouse excludes performance, so use traces for that — [tool reference](https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/docs/tool-reference.md)
- Attaching to a running browser: `--autoConnect` "requires the user to start Chrome", needs **Chrome M144+** with remote debugging enabled at `chrome://inspect/#remote-debugging`, shows a permission dialog, and connects to the default profile — [advanced usage](https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/docs/advanced-usage.md)
- Manual attach: start Chrome with `--remote-debugging-port=9222` and a **non-default user data dir** (Chrome requires one), then point the server at `--browser-url=http://127.0.0.1:9222`. The doc also spells it `--browserUrl` in one place, so check which form your version accepts — [advanced usage](https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/docs/advanced-usage.md)
- Default profile on Linux and macOS: `$HOME/.cache/chrome-devtools-mcp/chrome-profile`. It is persistent, not cleared between runs, and usable by one browser at a time. `--isolated` uses a temporary dir cleared on close — [advanced usage](https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/docs/advanced-usage.md)
- Security: an open debugging port means "Any application on your machine can connect to this port and control the browser … Make sure that you are not browsing any sensitive websites while the debugging port is open." The server "exposes content of the browser instance to the MCP clients" — [advanced usage](https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/docs/advanced-usage.md); [README](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- Official support covers only Google Chrome and Chrome for Testing; other Chromium browsers "may work". Usage statistics are **on by default** (opt out with `--no-usage-statistics` or `CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS`/`CI`). Performance tools may send trace URLs to the CrUX API unless `--no-performance-crux` is set — [README](https://github.com/ChromeDevTools/chrome-devtools-mcp)

### Inferences
- Use it when the question is "why is it slow, broken or erroring" rather than "does the flow work": LCP, network payloads, console stacks, memory leaks. For plain click-through checks, Playwright (MCP or CLI) or Claude in Chrome covers it with less surface.
- On Ubuntu it needs Google Chrome or Chrome for Testing, not a distro Chromium build (not guaranteed). Playwright's bundled Chromium is a different binary.
- Telemetry being on by default is worth turning off on the work machine.

### Gaps
- The README does not state OS support explicitly, though the profile paths it gives cover Linux, macOS and Windows.
- I did not check `--headless` defaults (the server likely launches headed). I also found no `claude mcp add` one-liner in the docs, though `claude mcp add chrome-devtools -- npx -y chrome-devtools-mcp@latest` would follow the generic config (my inference, not documented).

## MCP versus CLI/skill approaches for coding agents (token cost, maintainer statements)

### Takeaway
Microsoft's own Playwright MCP and playwright-cli READMEs now recommend the CLI with skills for coding agents as "more token-efficient". MCP is positioned for specialised loops that need persistent state and rich introspection. Checkly re-measured in Claude Code in mid-2026 and found the gap had mostly closed (48–50k vs 45–48k tokens), because Claude Code defers tool schemas and Playwright MCP now writes snapshots to disk. The token argument is weaker than it was in 2025, and feature fit matters more.

### Cited Findings
- The playwright-mcp README recommends Playwright CLI with SKILLS for coding agents because CLI invocations are "more token-efficient". It keeps MCP for "specialized agentic loops" needing persistent state and rich page introspection — [playwright-mcp README](https://github.com/microsoft/playwright-mcp)
- From the playwright-cli README: agents "increasingly favor CLI–based workflows exposed as SKILLs over MCP". The CLI avoids "loading large tool schemas and verbose accessibility trees into the model context" and "Does not force page data into LLM" — [playwright-cli README](https://github.com/microsoft/playwright-cli)
- playwright-cli facts: `npm install -g @playwright/cli@latest` (or `npx playwright cli` with Playwright 1.59+). `playwright-cli install --skills` installs into `.claude/skills` (`--global` for home). Commands: `open`, `snapshot` (returns element refs), `click <ref>`, `screenshot`. **Headless by default**, with `--headed` on `open`. The profile is **in memory by default** and `--persistent` saves it to disk. Named sessions via `-s=name`/`PLAYWRIGHT_CLI_SESSION`. `attach --extension=chrome` controls only tabs the user selected or the session opened. About 15.5k stars — [playwright-cli README](https://github.com/microsoft/playwright-cli)
- Checkly ran 3 runs each of one shop task in Claude Code: Playwright MCP used **48k–50k** context tokens and playwright-cli + skill used **45k–48k**. Conclusion: "'Don't use MCP, it's too token hungry' is outdated advice". Caveats: small sample, Claude Code's deferred loading drives the result, and the author works at a company that sells an MCP server — [Checkly, 30 Jul 2026](https://www.checklyhq.com/blog/mcp-vs-cli-token-efficiency/)
- Older Microsoft figures, as relayed by secondary sources: ~114k tokens (MCP) vs ~27k (CLI) for a typical task, a 4x gap rising to 10x on long sessions. These are vendor-reported and repeated across blogs; I did not trace the primary source — [search summary incl. Better Stack, DEV, TestDino](https://betterstack.com/community/guides/ai/playwright-cli-vs-mcp-browser/)
- GitHub Agentic Workflows made its built-in Playwright tool **CLI-only** (`mode: mcp` rejected) for two reasons: no persistent schema in context, and a smaller attack surface (no Docker image to pin, one npm package, direct `localhost` reach). Full MCP can still be configured under `mcp-servers`. By Peli de Halleux and Copilot; no token numbers — [gh-aw blog, 1 Sep 2026](https://github.github.com/gh-aw/blog/2026-09-01-why-playwright-cli-replaces-playwright-mcp/)
- chrome-devtools-mcp ships both forms too: a CLI plus a `chrome-devtools-cli` skill alongside the MCP server — [README](https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/README.md)
- The compound-engineering plugin's `ce-test-browser` skill (v3.31.0, installed locally) has a driver policy: (1) prefer a "host-native integrated browser"; (2) otherwise fall back to the `agent-browser` CLI; (3) "Never install or substitute standalone Playwright, Puppeteer, a separately configured browser extension or MCP". It maps changed files from `git diff main...HEAD` to routes, resolves the dev-server port (package.json `--port`, `.env` `PORT=`, else 3000), asks headed or headless in manual mode, and defaults to headless in pipeline mode. It pauses for OAuth, email and payment flows, and reports Pass/Fail/Skip per route — local file `~/.claude/plugins/cache/compound-engineering-plugin/compound-engineering/3.31.0/skills/ce-test-browser/SKILL.md` (no public URL checked)
- `agent-browser` (Vercel Labs) is a native Rust CLI with a background daemon that drives Chrome over CDP. Install with `npm i -g agent-browser && agent-browser install` (Chrome for Testing) or `brew install agent-browser`; on Linux `--with-deps`. Snapshots via `snapshot -i` with `@e1` refs. `--cdp`/`--auto-connect` attach to a running Chrome. Per-session daemons. It documents an auth vault, domain allowlists, action policies and "content boundaries". Runs on macOS, Linux (glibc and musl) and Windows. Skill install: `npx skills add vercel-labs/agent-browser`. The README gives no token numbers — [agent-browser README](https://github.com/vercel-labs/agent-browser)

### Inferences
- For a terminal Claude Code user who already has Playwright, playwright-cli + skills is the lowest-friction path for localhost UI checks. It is the same engine and browsers, headless by default with in-memory profiles, which is a safe default. Playwright MCP is worth keeping for long exploratory sessions or codegen.
- The token cost of MCP in Claude Code today mostly comes from snapshot payloads rather than schemas, because schemas are deferred.

### Gaps
- No Playwright-team engineering blog post with a primary token benchmark was found or fetched. The 114k/27k numbers are unverified secondary reporting.
- I did not verify agent-browser's default headed/headless mode or the details of its security features (they are only linked from the README).

## WebFetch and WebSearch: capabilities, limits, when they're enough

### Takeaway
WebFetch is a summarising fetcher. It does a plain HTTP fetch, converts the page to markdown, and a separate smaller model (Haiku by default) answers a question about it, so Claude usually doesn't see the full text. It refuses localhost and dotless hosts, sends no cookies, and reports that it fails on authenticated URLs. The docs I checked don't mention JS rendering, but third-party reports agree it sees only the initial HTML. WebSearch returns only titles and URLs from Anthropic's backend. Together they suffice for public, server-rendered documentation research and nothing else on this list.

### Cited Findings
- "For most pages, Claude doesn't see the full text. It asks a question about the page, and a separate model call reads the page and returns an answer" — [Claude Code tools reference](https://code.claude.com/docs/en/tools-reference)
- The built-in `web-fetch` subagent (claude.ai sign-in, v2.1.287+) runs on the `haiku` alias model by default. It reads pages of up to about 48,000 characters in full, while WebFetch called directly reads the first 100,000. Without the subagent, the background-task model reads the page — [tools reference](https://code.claude.com/docs/en/tools-reference)
- WebFetch "refuses `localhost` and any other hostname without a dot" (the fix is `curl` via Bash). It denies private, link-local and cloud-metadata addresses. A cross-host redirect returns the new URL with no content. It has a 5-minute download deadline (`CLAUDE_CODE_WEBFETCH_DEADLINE_MS`) and a **15-minute cache** (`CLAUDE_CODE_WEBFETCH_CACHE_TTL_MS`) — [tools reference](https://code.claude.com/docs/en/tools-reference)
- Its replies "can leave out anything on the page that Claude didn't ask about". For the raw page, use `curl` — [tools reference](https://code.claude.com/docs/en/tools-reference)
- Permissions: `WebFetch(domain:example.com)` and `*.example.com` rules. A built-in set of preapproved documentation domains skips prompts. A domain safety preflight check applies (`skipWebFetchPreflight`). `CLAUDE_CODE_DISABLE_WEB_FETCH=1` turns it off. User-Agent starts with `Claude-User` and the request prefers Markdown via `Accept` — [tools reference](https://code.claude.com/docs/en/tools-reference)
- The WebFetch tool description in this session says it "Fails on authenticated/private URLs". It also says claude.ai artifact links should be read with the Artifact tool (`action: "read"`), not WebFetch or curl — observed in this Claude Code session's tool descriptions (no public URL)
- No JS execution: WebFetch "does an HTTP GET. If content loads client-side, WebFetch never sees it". SPAs come back as shells. A Confluence issue (Jul 2025) showed CSS/JS config returned instead of content. These sources are third-party and partly vendor marketing — [ScrapingAnt](https://scrapingant.com/blog/claude-code-cant-scrape-javascript-sites); [claudeissues #4597](https://claudeissues.com/issue/4597-cant-retrieve-and-parse-content-from-confluence-due-to-heavy-js-rendering); [Firecrawl](https://www.firecrawl.dev/blog/claude-web-fetch-vs-firecrawl)
- Firecrawl says the smaller summarising model can produce hallucinated citations (vendor source) — [Firecrawl](https://www.firecrawl.dev/blog/claude-web-fetch-vs-firecrawl)
- WebSearch "returns result titles and URLs. It doesn't fetch the result pages". It makes up to 8 backend searches per call and supports `allowed_domains` or `blocked_domains` (not both). The backend is not configurable, and permission rules take no specifier — [tools reference](https://code.claude.com/docs/en/tools-reference)
- WebSearch is available on the Claude API, Claude Platform on AWS, Anthropic-managed Google Cloud and Microsoft Foundry, but **not Amazon Bedrock**. An interactive session has a limit of **200 WebSearch calls**, shared with subagents — [tools reference](https://code.claude.com/docs/en/tools-reference)
- This session's WebSearch tool description says "US-only" — observed in this session's tool descriptions

### Inferences
- Job 1 (research): WebSearch + WebFetch is enough for public, server-rendered docs, GitHub READMEs (raw.githubusercontent.com is the reliable form) and blogs. Escalate to a real browser for JS-heavy pages, paywalls or blocked sites (e.g. the ITNext 403 in this research), or when exact wording matters. Use `curl` for raw text.
- Job 2 (claude.ai artifacts): WebFetch can't do it (auth and JS). In this environment the Artifact tool's `read` action is the first-party path. For a visual look, a signed-in real browser (Claude in Chrome, or the Playwright/agent-browser extension attach) is needed. An isolated Playwright profile would require logging in to claude.ai inside it.
- Jobs 3 and 4 (localhost, prototypes): WebFetch is refused outright, so `curl` (raw HTML only) or a browser tool is needed.

### Gaps
- Anthropic's docs that I read do not explicitly state "no JavaScript rendering". That claim rests on third-party sources and the HTTP-fetch design.

## Safety: isolated profile vs signed-in profile; prompt injection

### Takeaway
None of the tools treat themselves as a security boundary. Playwright MCP says so directly, chrome-devtools-mcp warns that any local app can drive a debug-port browser, and origin allowlists are explicitly not a boundary. An isolated, in-memory profile limits what a prompt-injected page can reach to what you seeded into it. Attaching to your real signed-in browser (Claude in Chrome, `--extension`, `--autoConnect`) gives the agent, and any injected instructions, your whole logged-in web.

### Cited Findings
- "Playwright MCP is not a security boundary". Origin allow/block lists do not "serve as a security boundary". `browser_run_code_unsafe` is RCE-equivalent — [playwright-mcp README](https://github.com/microsoft/playwright-mcp)
- chrome-devtools-mcp exposes browser content to MCP clients "allowing them to inspect, debug, and modify any data in the browser or DevTools". On an open debug port, "Any application on your machine can connect to this port and control the browser" — [README](https://github.com/ChromeDevTools/chrome-devtools-mcp); [advanced usage](https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/docs/advanced-usage.md)
- Claude in Chrome (Claude Code `--chrome`) "shares your browser's login state, so it can access any site you're already signed into". It uses per-site permission prompts, pauses for logins and CAPTCHAs, and keeps tabs in a session tab group. A project's settings **cannot** turn it on (`CLAUDE_CODE_ENABLE_CFC` in project settings is ignored), so "a repository you check out must not be able to connect Claude to your browser". It refuses uploads of credential-like files (.env, .pem, .ssh), and GIF recordings capture account details. It requires a direct Anthropic plan and `/login`, and is **not supported in WSL** — [Claude Code Chrome docs](https://code.claude.com/docs/en/chrome)
- In auto mode, when the classifier approves a browser call, the extension can skip its own per-site check — [Chrome docs](https://code.claude.com/docs/en/chrome)
- Enabling Chrome by default "increases context usage since the browser tools and their instructions are always loaded" — [Chrome docs](https://code.claude.com/docs/en/chrome)
- playwright-cli's extension attach limits control to tabs the user selected plus those the session opened — [playwright-cli README](https://github.com/microsoft/playwright-cli)
- agent-browser documents domain allowlists, action policies, an auth vault and "content boundaries" (details not read) — [agent-browser README](https://github.com/vercel-labs/agent-browser)
- Defaults compared: Playwright MCP uses a persistent per-workspace profile, playwright-cli an in-memory profile, and chrome-devtools-mcp a persistent `~/.cache/chrome-devtools-mcp/chrome-profile`. Each offers an isolated mode — [playwright-mcp](https://github.com/microsoft/playwright-mcp); [playwright-cli](https://github.com/microsoft/playwright-cli); [chrome-devtools-mcp advanced](https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/docs/advanced-usage.md)

### Inferences
- Localhost testing and prototypes: use isolated or headless profiles. There is little injection risk with your own code, but third-party scripts or content on the page still count as untrusted.
- Web research in a browser: use an isolated profile, because arbitrary web pages are the main source of prompt injection, and a signed-in profile would let injected text act as you.
- claude.ai artifact viewing is the one job that truly needs auth. Prefer the first-party Artifact read, or a dedicated profile signed in only to claude.ai (`--storage-state`, or a persistent profile scoped to that job), over attaching to the everyday browser.
- On the Ubuntu work machine, an open remote-debugging port or a persistent profile holding employer SSO cookies is the highest-risk combination.

### Gaps
- I found no Anthropic, Microsoft or Google published numbers on prompt-injection success rates for these tools in 2026.

## How developers combine these into a "Claude verifies its own UI change" loop

### Takeaway
The documented pattern runs like this: diff → affected routes → dev server running on a known port → drive a browser (snapshot first, screenshot for visual evidence, console errors) → fix → re-check → report per route. Where an app already has Playwright tests, those stay the regression gate, and the agent's browser is for exploratory checks and authoring new tests (codegen).

### Cited Findings
- `ce-test-browser` encodes the loop: scope from `git diff --name-only main...HEAD` or a PR's files, map files to routes, resolve the port, verify the server is up, confirm the root, then per page navigate → fresh snapshot → exercise interactions → capture evidence. Human pauses for OAuth, email and payments; on failure, capture the repro and ask whether to fix now; summary marks each route Pass/Fail/Skip. It prefers a host-native browser and otherwise uses agent-browser (`open`, `snapshot -i`, `click @e1`, `screenshot --full`) — local `ce-test-browser/SKILL.md` and `references/agent-browser-driver.md` (compound-engineering 3.31.0)
- Claude Code's Chrome docs give the same loop for localhost: "open localhost:3000, try submitting the form with invalid data, and check if the error messages appear correctly", plus reading console errors and "Design verification … open it in the browser to verify it matches" — [Chrome docs](https://code.claude.com/docs/en/chrome)
- Playwright MCP `--codegen` (TS/Python/Java/C#) turns explored steps into Playwright code, and the `testing` cap is opt-in — [releases](https://github.com/microsoft/playwright-mcp/releases); [README](https://github.com/microsoft/playwright-mcp)
- playwright-cli is positioned to record and generate Playwright code, inspect selectors and take screenshots for coding agents — [playwright-cli README](https://github.com/microsoft/playwright-cli)
- For performance or console regressions, chrome-devtools-mcp adds `performance_start_trace` → `performance_analyze_insight`, `list_console_messages` with source-mapped stacks, `lighthouse_audit`, and the `debug-optimize-lcp` skill — [tool reference](https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/docs/tool-reference.md); [README](https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/README.md)
- GitHub's agentic workflows use playwright-cli in CI and note it "reaches `localhost` directly" — [gh-aw blog](https://github.github.com/gh-aw/blog/2026-09-01-why-playwright-cli-replaces-playwright-mcp/)

### Inferences
- Suggested split for this user:
  - Existing Playwright suite: `npx playwright test`, run via Bash, as the gate.
  - Exploratory checks: playwright-cli + skill, headless, in-memory profile, reusing the same Playwright/Chromium install.
  - Watching it happen: Claude in Chrome on the Mac (not WSL, and needs a desktop Chrome on Ubuntu) or `--headed`.
  - Perf or console depth: chrome-devtools-mcp.
- Throwaway prototypes: serve the folder over localhost and use the same CLI. Playwright MCP blocks `file://` by default.
- Avoid running two different browser stacks in one verification run, as ce-test-browser itself warns: refs and auth state don't carry across.

### Gaps
- I found no Playwright- or Chrome-team engineering blog post from Nov 2026 describing a canonical "agent verifies its own UI" loop. The loop above is drawn from tool docs and the compound-engineering skill.
- I did not check whether Claude Code's `run` skill or its desktop app's built-in browser pane change the picture for a terminal-only user.
