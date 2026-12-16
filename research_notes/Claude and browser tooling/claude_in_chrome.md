# Claude in Chrome (driven from Claude Code), state as of late November 2026

Scope: using the Claude in Chrome extension from Claude Code in a terminal (personal Mac plus Ubuntu work machine) for four jobs: web research, viewing claude.ai artifact pages, testing localhost web apps, and looking at throwaway prototypes. Researched 28 Nov 2026. Items marked [older] predate mid-2026. Items marked [unverified] come from one user report or from inference.

## 1. What it can do, and how Claude Code connects to it

### Takeaway
You start Claude Code with `claude --chrome`, or turn it on by default through `/chrome`. Claude then drives a visible Chrome window that uses your real sign-ins. It can navigate, click, type, fill forms, take screenshots (and save them to disk), read the page text and DOM, read console output and network requests, run JavaScript, upload files and record GIFs. Each session's tabs are kept in a separate Chrome tab group.

### Cited Findings
- Setup: run `claude --chrome`. The first launch shows a one-time dialog about site permissions. `/chrome` checks connection status, manages permissions, reconnects the extension and picks the browser when more than one is connected. `/chrome` also has an "enabled by default" option, and the CLI and the VS Code extension share that setting. `claude --no-chrome` turns it off for one session. — [Claude Code docs: Chrome](https://code.claude.com/docs/en/chrome)
- Enabling it by default "increases context usage since the browser tools and their instructions are always loaded". The docs advise connecting only when needed if context use matters. — [Claude Code docs](https://code.claude.com/docs/en/chrome)
- A project's `.claude/settings.json` cannot turn it on: Claude Code ignores `CLAUDE_CODE_ENABLE_CFC` in project settings so that "a repository you check out must not be able to connect Claude to your browser". — [Claude Code docs](https://code.claude.com/docs/en/chrome)
- Requirements: extension v1.0.36 or later, and sign-in with `/login` on a direct Anthropic plan. API keys and `claude setup-token` long-lived tokens keep Chrome integration off even with `--chrome`. It is not available through Bedrock, Google Cloud or Microsoft Foundry. Under org Zero Data Retention it is unavailable in Claude Code. — [Claude Code docs](https://code.claude.com/docs/en/chrome)
- Documented capabilities: live debugging (console errors, DOM state), design verification, web app testing, authenticated web apps (Gmail, Docs, Notion and others with no API connectors), data extraction, form automation, file uploads (10 MB total per upload; files denied by `Read` rules, files with multiple hard links, and `.env`/`.pem`/`.key`/`.ssh` paths are refused) and GIF recording. Screenshots can be saved to disk. — [Claude Code docs](https://code.claude.com/docs/en/chrome)
- Tool names (`mcp__claude-in-chrome__*`): `tabs_context_mcp`, `tabs_create_mcp`, `tabs_close_mcp`, `navigate`, `computer` (clicks, typing, screenshots), `read_page`, `form_input`, `read_console_messages` (takes a regex `pattern`), `read_network_requests`, `gif_creator`, `javascript_tool` and `browser_batch`. Run `/mcp`, select `claude-in-chrome`, then View tools to see the full list. — Anthropic's bundled chrome-browser skill (local file, `~/.claude/skills/synced/.../chrome-browser/SKILL.md`); [Claude Code docs](https://code.claude.com/docs/en/chrome) (names `tabs_context_mcp` `createIfEmpty` and `browser_batch`)
- Tab groups: the extension "collects the tabs Claude opens into a Chrome tab group tied to your session". `/clear` closes the group and its pages. `/resume` or exiting closes it only if it holds nothing but empty new tabs. — [Claude Code docs](https://code.claude.com/docs/en/chrome)
- At a login page or CAPTCHA, Claude pauses and asks you to handle it. JavaScript alert, confirm and prompt dialogs block all browser events and must be dismissed by hand. — [Claude Code docs](https://code.claude.com/docs/en/chrome)
- Connection path: a native messaging host manifest (`com.anthropic.claude_code_browser_extension.json`) on the local machine, plus a relay at `bridge.claudeusercontent.com` that must be reachable. The extension must be signed in to the same claude.ai account and organization as Claude Code, or tools return "Browser extension is not connected". — [Claude Code docs](https://code.claude.com/docs/en/chrome)
- The extension is also a side-panel product in its own right, with saved shortcuts, scheduled tasks (daily, weekly, monthly, annually), workflow recording (classic panel only), 1Password sign-in (beta on macOS) and console, network and DOM reading. The side panel now runs as a Cowork session by default. — [Support: Get started with Claude in Chrome](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome)
- Plan mode: opening a new tab or recording a GIF prompts first, and so does `tabs_context_mcp` with `createIfEmpty`. — [Claude Code docs](https://code.claude.com/docs/en/chrome)
- In auto mode, when the classifier approves a browser call, the extension can skip its own per-site check, unless your permission rules deny some site to Claude in Chrome. — [Claude Code docs](https://code.claude.com/docs/en/chrome)

### Inferences
- All four jobs map onto the core tools: `navigate` plus `read_page` or a screenshot for research and viewing, and `read_console_messages` plus `computer` plus `gif_creator` for localhost testing.
- Turn it on per session with `--chrome` rather than by default, because the tool definitions cost context in every session.

### Gaps
- No official per-tool reference page beyond `/mcp` > View tools. The tool list above comes from Anthropic's bundled skill, not a public docs page.

## 2. Platform support: OS, browsers, CLI vs desktop app

### Takeaway
The Claude Code docs support macOS, Linux and Windows (not WSL), with Chrome and Edge officially and other Chromium browsers (Brave, Arc, Vivaldi, Opera) detected. The extension's own pages still say "Chrome only, not other Chromium browsers". Linux has a long trail of "extension not connected" bugs. It works from the CLI and the VS Code extension, and Claude Desktop/Cowork can also drive Chrome.

### Cited Findings
- "Chrome integration works with Google Chrome and Microsoft Edge. Claude Code also detects the extension and sets up the connection in other Chromium-based browsers, including Brave, Arc, Vivaldi, and Opera. Chrome integration isn't supported in Windows Subsystem for Linux (WSL)." — [Claude Code docs](https://code.claude.com/docs/en/chrome)
- Native host manifest paths: macOS `~/Library/Application Support/Google/Chrome/NativeMessagingHosts/`, Linux `~/.config/google-chrome/NativeMessagingHosts/`, Windows `HKCU\Software\Google\Chrome\NativeMessagingHosts\`. Edge and Brave have equivalent paths. — [Claude Code docs](https://code.claude.com/docs/en/chrome)
- Conflict: the support article says Claude in Chrome is "not supported on other Chromium-based web browsers or mobile devices" — [Support: Get started](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome). The GA post says it "doesn't run on other Chromium browsers or on mobile yet" — [Claude blog, GA, 26 Aug 2026](https://claude.com/blog/claude-in-chrome-generally-available). The Web Store listing says the same — [Chrome Web Store](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn). The Claude Code docs say otherwise (above).
- Surfaces: the Claude Code CLI, the VS Code extension (`@browser`), and Cowork/Chat in Claude Desktop ("Claude can open Chrome to do browser work from Cowork, Chat, or Claude Code"). Cowork also has its own built-in browser, still rolling out; existing Claude in Chrome users keep Chrome as their preferred browser. — [Claude Code docs](https://code.claude.com/docs/en/chrome); [Support: Get started](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome)
- Linux reliability: many user reports describe the side panel working while `claude --chrome` says "not connected" (native host healthy, CLI never dials the bridge socket). One is filed against Ubuntu 26.04. Others cover detection failing when no "Default" Chrome profile exists, and the host manifest not being installed for Chromium or Brave on Linux. Some are closed as resolved. — [claudeissues #86733 (Ubuntu 26.04)](https://claudeissues.com/issue/86733-claude-in-chrome-native-host-healthy-but-cli-never-dials-into-bridge-socket-ubun); [#90306 (no Default profile)](https://claudeissues.com/issue/90306-chrome-extension-not-detected-when-no-default-chrome-profile-exists-linux); [#14391 (Chromium/Brave on Linux)](https://claudeissues.com/issue/14391-claude-in-chrome-native-messaging-host-not-installed-for-chromium-brave-browsers); [#62942](https://claudeissues.com/issue/62942-claude-in-chrome-browser-extension-never-connects-on-linux-tabs-context-mcp-alwa) (claudeissues.com mirrors GitHub anthropics/claude-code issues; the numbers may not match GitHub exactly)
- Windows-specific problems: named pipe EADDRINUSE errors, native host crashes, and setup pages failing to open before v2.1.211. — [Claude Code docs](https://code.claude.com/docs/en/chrome)

### Inferences
- On the Mac: low risk with Google Chrome.
- On the Ubuntu work machine: use Google Chrome (not snap Chromium or Brave) with a "Default" profile, and expect possible connection trouble. Check `~/.config/google-chrome/NativeMessagingHosts/` and restart Chrome after the first `--chrome` run.
- Edge, Brave and the like appear to work for the Claude Code bridge, but the extension's own product pages don't support them. Treat that as best-effort.

### Gaps
- No official statement of minimum OS versions.
- Couldn't verify whether the Linux connection bugs are fixed in current builds (Claude Code v2.1.29x, extension v1.0.109).
- [unverified] Whether snap-packaged Chromium on Ubuntu works at all. The sandbox usually blocks native messaging, but I found no Anthropic source.

## 3. Safety risks of the real signed-in profile, mitigations, and prompt-injection rates

### Takeaway
It acts as you, with all your cookies, so prompt injection from any page can try to turn your sessions against you. Anthropic layers on model training, injection probes, an action-screening classifier, per-site permissions, blocked categories and protected actions. It still says the risk is not zero and recommends a separate Chrome profile. Published attack success rates have fallen from 23.6% → 11.2% (Aug 2025 pilot) to "less than 0.08%" (current support page, Opus 4.8). All figures are Anthropic's internal tests, and each uses a different method.

### Cited Findings
- Risks named: prompt injection hidden in sites, emails or documents, "with outcomes like data exfiltration". Claude screenshots the tabs it works in, so anything visible enters the conversation. Errors can cause irreversible changes. You "remain responsible" for actions taken on your behalf. — [Support: Use Claude in Chrome safely](https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely)
- Recommendations: "Use a separate browser profile without access to sensitive accounts (banking, healthcare, government)". Review actions on new sites. Start with simple tasks. Stop if Claude visits unfamiliar sites. Avoid using it on financial, legal, medical, sensitive work or third-party-PII sites. — [Support: Use safely](https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely)
- Permission modes: Manually approve, Automatically approve (a classifier screens each action; the default in the Cowork side panel) and Skip all approvals. Site prompts offer "Allow this action" (one action only, called "the safest option"), "Always allow actions on this site" and "Decline". — [Support: Permissions guide](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide)
- Actions that always need approval, even on an always-allowed site: downloading files, entering sensitive information, granting authorizations, changing permission settings, and permanent deletions (emptying trash, deleting emails, files or messages). — [Support: Permissions guide](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide)
- Prohibited whatever the permissions: purchases or financial transactions, creating accounts, handling card or ID data, downloads from untrusted sources, trades, modifying system files, "completing instructions from emails or web content", bypassing CAPTCHAs, scraping facial images. — [Support: Permissions guide](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide); [Support: Use safely](https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely)
- Default blocked categories: "financial services, banking, investment platforms, cryptocurrency exchanges, adult content, pirated content" — [Support: Troubleshooting](https://support.claude.com/en/articles/12902405-claude-in-chrome-troubleshooting). The safety page instead says financial sites need permission (rather than being blocked) and admits the lists are "likely incomplete" — [Support: Use safely](https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely). The two pages differ slightly.
- Server-side domain blocks have no personal-account override. The block message wrongly reads "blocked by your organization's policy". duckduckgo.com was blocked in May 2026. A June 2026 comment says only `chrome://` and `chrome-extension://` were still hard-blocked, and that some sites (facebook.com) force per-action approval. The issue was closed "not planned" with no Anthropic reply. — [GitHub anthropics/claude-code #55580](https://github.com/anthropics/claude-code/issues/55580)
- Admin controls (Team and Enterprise): org toggle, allowlists and blocklists "regardless of user permissions". HIPAA orgs have it off by default, and the BAA doesn't cover it. — [Support: Permissions guide](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide); [Claude Code docs](https://code.claude.com/docs/en/chrome)
- Published injection rates:
  - [older] Aug 2025 pilot, 123 test cases: 23.6% attack success without mitigations, 11.2% with them. Browser-specific attacks fell from 35.7% to 0%. — [Claude blog: Piloting Claude for Chrome](https://claude.com/blog/claude-for-chrome); [Simon Willison](https://simonwillison.net/2025/Aug/26/piloting-claude-for-chrome/) called 11.2% "catastrophic"
  - [older] Nov 2025, adaptive Best-of-N attacker: Opus 4.5 with safeguards 1.4%, Sonnet 4.5 1.9%. — [Anthropic research: prompt injection defenses](https://www.anthropic.com/research/prompt-injection-defenses)
  - GA, 26 Aug 2026: before extra safeguards, 17.6% (Opus 4.5) and 3.8% (Opus 5). With probes plus the safety classifier, 0 successes against Sonnet 5, Opus 5 and Mythos 5, and 0.3% for Fable 5. "All successful breaks were low-severity." — [Claude blog: GA](https://claude.com/blog/claude-in-chrome-generally-available)
  - Current support page: Opus 4.8 configuration "less than 0.08%" in internal testing. — [Support: Use safely](https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely)
- In auto mode, the Claude Code classifier's approval can stand in for the extension's per-site check. — [Claude Code docs](https://code.claude.com/docs/en/chrome)

### Inferences
- For localhost testing and prototypes, the injection surface is small (your own code). Web research is the riskiest of the four jobs, because Claude reads arbitrary third-party pages while signed in to everything.
- A dedicated Chrome profile (no Gmail or banking sign-ins) for Claude Code work gives the biggest risk cut for little effort. On Linux, mind the "Default profile" detection bug before moving the extension to a non-default profile.

### Gaps
- No independent, third-party measurement of injection success rates. All numbers are Anthropic's own, and the methods differ, so they can't be compared directly.
- Which model the Claude Code bridge uses: presumably your Claude Code session model. Not documented.

## 4. Plans, cost and usage limits

### Takeaway
It is included on every paid plan (Pro, Max, Ultra, Team, Enterprise), with no separate charge, and not on Free. Usage comes out of the same shared limit as Claude and Claude Code, and browser work burns that limit faster.

### Cited Findings
- GA 26 Aug 2026 "on every paid Claude plan". — [Claude blog: GA](https://claude.com/blog/claude-in-chrome-generally-available)
- Claude Code requires a direct Anthropic plan (Pro, Max, Ultra, Team or Enterprise) signed in with `/login`. — [Claude Code docs](https://code.claude.com/docs/en/chrome)
- Prices: Pro $20/mo monthly ($17/mo annual); Max $100/mo (5x Pro); Ultra $200/mo (10x Pro weekly, no 5-hour limit for verified accounts); Team $25/$125 per seat monthly ($20/$100 annual); Enterprise $20/seat (annual) plus usage at API rates. Free has no Chrome. — [Claude pricing](https://claude.com/pricing)
- "Usage limits are shared across Claude, Claude Code, and Claude in Chrome. Browser interactions are more compute-intensive than regular chats, so they consume more of your limit." — [Support: Troubleshooting](https://support.claude.com/en/articles/12902405-claude-in-chrome-troubleshooting)
- Token cost: about 15.4k tokens of tool definitions for Claude in Chrome, against about 13.7k for Playwright MCP and about 19.0k for Chrome DevTools MCP (Feb 2026 snapshot) [older]. — [claude-code-best-practice report](https://cdn.jsdelivr.net/npm/drupal-claude-collective@2.4.0/claude-code-best-practice/reports/claude-in-chrome-v-chrome-devtools-mcp.md). One blog estimates 10,000+ tokens per page read [older]. — [dev.to, Mar 2026](https://dev.to/minatoplanb/i-tested-every-browser-automation-tool-for-claude-code-heres-my-final-verdict-3hb7)

### Gaps
- No published numeric cap specific to browser actions.

## 5. Reading open tabs, synced tabs

### Takeaway
No, mostly. `tabs_context_mcp` reports the tabs in Claude's own MCP tab group, not every tab in every window. To share an existing tab, you drag it into Claude's group. I found no evidence that it can read tabs synced from other devices (iPhone Chrome).

### Cited Findings
- "Drag tabs into Claude's tab group so it can view and interact with them together." — [Support: Get started](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome)
- A feature request asks for MCP tools to reach existing tabs outside the dedicated group, which implies they can't today. A Vivaldi forum post confirms `tabs_context_mcp` lists only the extension's group. — [claudeissues #26591](https://claudeissues.com/issue/26591-feature-allow-mcp-tools-to-access-existing-tabs-without-requiring-a-dedicated-mc); [Vivaldi forum](https://forum.vivaldi.net/post/918252)
- Parallel Claude Code sessions have reportedly shared one tab group, and old groups pile up. — [claudeissues #15173](https://claudeissues.com/issue/15173-bug-all-claude-code-sessions-share-single-chrome-tab-group-instead-of-separate-g); [#23861](https://claudeissues.com/issue/23861-claude-in-chrome-mcp-tab-groups-persist-and-multiply-across-sessions). The current docs say each session's tabs go into "a Chrome tab group tied to your session" — [Claude Code docs](https://code.claude.com/docs/en/chrome), which suggests this has been fixed.
- Extension permissions listed: debugger, scripting, tabs, tabGroups, downloads, notifications, webNavigation, declarativeNetRequestWithHostAccess. The `sessions` permission (which Chrome needs for synced/other-device tabs) is not among them. — [Support: Get started](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome)

### Inferences
- [unverified] Listing all your Chrome tabs read-only across windows isn't a supported use. `javascript_tool` runs in page context, not with extension privileges, so it can't call `chrome.tabs`. Alternatives for that job, outside Claude in Chrome: AppleScript against Chrome on macOS, or Chrome's remote debugging port.
- [unverified] Tabs synced from an iPhone are very unlikely to be reachable, since the extension doesn't request the `sessions` permission.

### Gaps
- Anthropic doesn't document what `tabs_context_mcp` returns. The behavior above rests on user reports and the bundled skill text ("to see the person's current tabs").

## 6. localhost, file:// and claude.ai pages

### Takeaway
localhost is a first-class documented use. file:// URLs have been buggy (`navigate` prepends `https://`), so serve prototypes over `http://localhost` instead. claude.ai pages were blocked in one 2026 extension version, and a user reports them working again by June 2026. Artifact pages specifically are unverified.

### Cited Findings
- Documented example: "open localhost:3000, try submitting the form with invalid data, and check if the error messages appear correctly". Claude "navigates to your local server". — [Claude Code docs](https://code.claude.com/docs/en/chrome)
- file:// bug: `navigate` turns `file:///path` into `https://file///path` → chrome-error. Turning on "Allow access to file URLs" doesn't help. One related report is marked resolved, but no fix is confirmed. — [claudeissues #68659](https://claudeissues.com/issue/68659-bug-claude-in-chrome-mcp-navigate-prepends-https-to-file-urls-chrome-error-same); [claudeissues #33911](https://claudeissues.com/issue/33911-bug-incorrect-file-url-scheme-uses-https-instead-of-file-protocol-for-local-html)
- claude.ai: issue #50157 reported claude.ai blocked in extension v1.0.68 (spring 2026). On 27 Jun 2026, a commenter said claude.ai and normal HTTPS sites navigate fine, and only `chrome://` and `chrome-extension://` are hard-blocked. — [GitHub #55580](https://github.com/anthropics/claude-code/issues/55580) [unverified: a single user report]
- Dev subdomains have sometimes been caught by server-side blocks (#43279), and once all sites were blocked in Cowork mode (#41034). — cited in [GitHub #55580](https://github.com/anthropics/claude-code/issues/55580)

### Inferences
- For throwaway prototypes, run `python3 -m http.server` (or the dev server) and point Claude at `http://localhost:PORT`, not file://.
- For claude.ai artifacts, Claude Code's own `Artifact` read action returns the page source without a browser. Use Chrome only when you need the rendered or visual check. That the rendered artifact page loads in Claude in Chrome is plausible but [unverified]. Artifact content renders on a separate sandbox origin, and I didn't confirm the extension can read inside it.

### Gaps
- No official statement on file:// support or on claude.ai or artifact-domain access.

## 7. Known limitations, reliability complaints and speed

### Takeaway
It works best for quick visual checks and logged-in sessions. It is screenshot-heavy and slower than DOM/accessibility tools like Playwright MCP, with no headless mode and no parallel runs. Connections drop when the extension's service worker goes idle. Linux connection bugs are common. Web Store rating is 3.6/5.

### Cited Findings
- Documented failure modes: the service worker goes idle in long sessions ("Receiving end does not exist", fixed with `/chrome` > Reconnect extension, which restarts the connection only from v2.1.290); "No tab available"; modal dialogs block everything; you must sign in to the same organization as Claude Code. — [Claude Code docs](https://code.claude.com/docs/en/chrome)
- Web Store: version 1.0.109, updated 23 Nov 2026, rated 3.6/5 from about 2K ratings, listed as "24M users" (ambiguous). — [Chrome Web Store](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn)
- [older] Feb 2026 test of v1.0.54 beta: "Disconnects mid-session randomly", a text-input bug that drops the first character, broken multi-line text, speed "Medium", "wasn't production-ready". Pros: real cookies, zero config. — [dev.to, Mar 2026](https://dev.to/minatoplanb/i-tested-every-browser-automation-tool-for-claude-code-heres-my-final-verdict-3hb7)
- Third-party comparisons say it relies on screenshots, is slow and token-heavy, and has no headless or parallel mode. The common advice is Playwright MCP for E2E/CI, Claude in Chrome for visual checks and logged-in sessions, and Chrome DevTools MCP for performance and network debugging. — [Steve Kinney: runtime tools compared](https://stevekinney.com/courses/self-testing-ai-agents/runtime-tools-compared); [techstackups comparison](https://techstackups.com/comparisons/we-tried-different-ways-to-give-claude-code-access-to-a-web-browser/) (search-snippet level; not read in full)
- Support's performance advice: close unneeded tabs, split complex tasks, and wait for heavy JavaScript pages to load. — [Support: Troubleshooting](https://support.claude.com/en/articles/12902405-claude-in-chrome-troubleshooting)
- Tab group problems: groups dissolve when tabs close; `tabs_context_mcp` gives a misleading "not connected" error when no group exists. — [claudeissues #31308](https://claudeissues.com/issue/31308-bug-claude-in-chrome-mcp-tab-group-dissolves-unexpectedly-when-closing-tabs); [#27542](https://claudeissues.com/issue/27542-claude-in-chrome-no-chrome-extension-connected-is-a-misleading-error-when-tab-gr)
- GIFs and screenshots capture everything visible, including account details. Review them before sharing. — [Claude Code docs](https://code.claude.com/docs/en/chrome)

### Inferences
- For repeatable localhost UI testing, especially on Ubuntu, a headless tool (Playwright MCP or CLI) is likely more reliable and cheaper. Keep Claude in Chrome for "look at it in my real browser" checks, GIF demos and anything that needs your sign-ins.

### Gaps
- No measured latency benchmark for Claude in Chrome actions. Speed claims are qualitative.
- Reliability data from late 2026 is thin. Most detailed complaints are from early to mid 2026 (beta or v1.0.5x–1.0.6x).
