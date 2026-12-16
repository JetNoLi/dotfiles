# The Claude desktop app's built-in browser pane (state as of late November 2026)

Scope: the Browser pane in the Claude desktop app (tools `mcp__Claude_Browser__*`, cloud-linked variant `mcp__remote-devices__Claude_Browser__*`), Claude Code in the desktop app's Code tab, dev-server preview, and computer use. The notes look at four jobs: web research, viewing claude.ai artifact pages, testing UI changes on localhost dev servers, and looking at throwaway prototypes. The user's setup is a personal Mac plus an Ubuntu work machine, mostly running the Claude Code CLI in Ghostty with tmux.

Timeline anchors:
- Dev-server preview in Claude Code desktop: 20 Feb 2026 ([Anthropic blog](https://claude.com/blog/preview-review-and-merge-with-claude-code)).
- External browsing in the Code tab's Browser pane: week 28, 6 to 10 July 2026, Claude Code v2.1.202 to v2.1.206 ([What's new W28](https://code.claude.com/docs/en/whats-new/2026-w28.md)).
- Cowork built-in browser: 26 Aug 2026 ([Anthropic blog](https://claude.com/blog/cowork-built-in-browser)).

## 1. What can the pane do, and what can't it open?

### Takeaway
The pane is a real tabbed Chromium browser in the desktop app's side panel. Claude can navigate, read page text and structure, screenshot, click, type, fill forms, run JavaScript and read console and network output. `preview_start` starts or attaches to dev servers defined in `.claude/launch.json`, and auto-verify checks UI changes after edits. It is built for attended work: it stalls when the pane is hidden. It has no Browser tools at all in SSH sessions.

### Cited Findings
**Opening it and tabs**
- Open it with Cmd+Shift+B (macOS), Ctrl+Shift+B (Windows), or **Browser** in the workspace layout. In a local session, clicking an HTML, PDF or video path in the chat opens it in the pane. The first time you click an external link, the app asks whether links should open in the pane or in your default browser; Cmd/Ctrl-click always goes to the default browser — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)
- It is tabbed, and you can sign in to sites in it, including popup flows such as Google OAuth — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop); [Digital Trends, 10 Jul 2026](https://www.digitaltrends.com/cool-tech/claude-code-can-now-browse-the-web-without-opening-chrome/)
- An element-selection shortcut, Cmd+Shift+S, also exists. You can select visual elements in the preview and send feedback on them to Claude — [Classmethod hands-on, 23 Jul 2026](https://dev.classmethod.jp/en/articles/reona-claude-desktop-browser-function/); [Anthropic blog, Feb 2026](https://claude.com/blog/preview-review-and-merge-with-claude-code)

**What Claude can do in it**
- Outside SSH sessions, Claude can "open pages, read them, click, type, fill in forms, take screenshots, and run JavaScript on a page" — [Claude docs: Built-in browser (3P)](https://claude.com/docs/third-party/claude-desktop/browser)
- The local skill describes the tools as `preview_start`, `tabs_create`, `navigate`, `read_page`, `get_page_text`, `find`, `computer` (which includes screenshots), `form_input`, the console and network readers, and `tabs_context`. `tabs_context` also reports whether the pane is displayed, hidden or not open — local file `~/.claude/skills/synced/.../built-in-browser/SKILL.md` (see section 5)

**Dev-server preview and `preview_start`**
- "In most cases, Claude starts the server automatically after editing project files." It works for frontends and for backends: "Claude can test API endpoints, view server logs, and iterate on issues it finds." A **Dev servers** menu in the Browser header starts and stops servers — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)
- Claude writes `.claude/launch.json` at the root of the selected folder. Its fields are `name`, `runtimeExecutable`/`runtimeArgs`, `program`/`args`, `port` (default 3000), `cwd`, `env`, `autoPort` and `url`. Setting `url` with no command attaches to a server you run yourself. A localhost `url` must be the bare origin, and its port must match the entry's `port`. Subfolders that have their own dev servers aren't detected automatically. Don't put secrets in `env`, because the file gets committed — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)
- Auto-verify is on by default: "It takes screenshots, checks for errors, and confirms changes work before completing its response". This covers DOM inspection, clicking and form filling. Turn it off with `"autoVerify": false` in launch.json or in the pane's ⋮ menu — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)
- Local dev servers and project files need no site approval — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)

**What it can't do or open**
- In SSH sessions, Claude has no Browser pane tools: it can't open the app in the pane or auto-verify, and the Dev servers menu isn't available. You start the server remotely and forward the port (`ssh -N -L 3000:localhost:3000 devbox`) — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)
- In SSH and WSL sessions, HTML previews that load libraries from the web stay empty. Admin policy can also stop scripts in those previews — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)
- The local skill says the pane "cannot open `file://` URLs or `localhost` servers that Claude starts itself, because those run where Claude's shell runs, which is not where the browser pane runs", and to use an artifact instead. The skill is written for Cowork, where the shell runs in a VM, and for cloud sessions. It contradicts the Code-tab docs, which say local Code sessions preview localhost and open local HTML paths in the pane — local SKILL.md vs [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)
- Claude won't "purchase items, create accounts, or bypass CAPTCHAs without your input" — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)
- High-risk sites are blocked by Anthropic's site safety check. That block holds even when an admin has allowlisted the site — [Claude docs: Built-in browser (3P)](https://claude.com/docs/third-party/claude-desktop/browser); [Claude Help Center](https://support.claude.com/en/articles/16607400-use-the-built-in-browser-in-claude-cowork)

**Reliability: the pane "sleeps" in the background**
- Electron's `backgroundThrottling` stops fresh frames while the pane isn't visible, so screenshots hang until they time out. The author's verdict is that the pane is fit for attended frontend checks, while Playwright suits unattended, CI or scheduled jobs. Screenshots are also token-heavy, roughly the size of a full-page JPEG. This comes from reading the bundle of one build (Claude.app 1.22209.0, Chromium 148) and is an inference, not an official statement — [Pasquale Pillitteri, 17 Jul 2026](https://pasqualepillitteri.it/en/news/8265/claude-code-built-in-browser-background)
- Bug reports seen only in search snippets and third-party mirrors (I could not open GitHub, and the mirror site would not resolve):
  - screenshots time out after 30 s while the pane is hidden, and `preview_start` no longer auto-opens the pane (Windows, Jul 2026)
  - the pane is torn down after 30 minutes hidden and not restored (macOS, 7 Sep 2026, open)
  - the GPU process crashes when the pane opens (Windows, #81840)
  - the pane connects to 127.0.0.1, so servers bound only to IPv6 localhost fail on macOS (#30374)
  - the pane is stuck on "Awaiting server..." when the root path returns a 302 (#57471)
  - every session on a project shares one preview pane, with a feature request for per-session tabs (#49477)
  - the app hangs while previewing localhost (#86444)
  - the Browser pane crashes Claude Code when pointed at a port-bound local server through `preview_start` and launch.json (#89425)

  Source: [GitHub issue #27381](https://github.com/anthropics/claude-code/issues/27381) and mirror listings found via search. Status of each is unverified.

### Inferences
- For job 3 (UI testing on localhost) on a Mac: the pane plus launch.json plus auto-verify is the best fit, as long as Claude runs in the desktop Code tab and the pane stays visible.
- For job 4 (throwaway prototypes): plain HTML files open in the pane by clicking the path in a local session. A Vite-style prototype works through launch.json.
- For job 1 (web research): `get_page_text` is the efficient path, though for plain reading WebFetch from the CLI is cheaper and needs no desktop app. The pane earns its place for JS-heavy or signed-in pages.

### Gaps
- I found no official tool reference listing every `mcp__Claude_Browser__*` tool and its parameters. The tool list above comes from the local skill.
- I couldn't confirm whether the hidden-pane throttling has been fixed since July 2026.
- Docs don't say whether the pane can open `chrome://` pages, extensions, or downloads.

## 2. Platforms, and is it desktop-only (not the terminal CLI)? Cloud sessions linked to a computer?

### Takeaway
The pane exists only inside the Claude desktop app: on macOS and Windows, and in the Linux beta for Ubuntu 22.04+ and Debian 12+. A Claude Code CLI session in a terminal doesn't get `mcp__Claude_Browser__*` tools. The CLI's browser route is Claude in Chrome or Playwright MCP. A cloud session linked to a computer reaches the pane through `mcp__remote-devices__Claude_Browser__*`, but only while the desktop app on that computer is open and online. Computer use is macOS and Windows only, so not on Linux, and on the CLI it's macOS only.

### Cited Findings
**Linux**
- A Linux desktop app exists, in beta. It needs a Debian-based distro (Ubuntu 22.04+ or Debian 12+) on x86_64 or arm64, installs from Anthropic's apt repo (`sudo apt install claude-desktop`), and updates through apt. It includes Chat, Cowork and Claude Code with "live app preview" — [Claude Code docs: Desktop on Linux](https://code.claude.com/docs/en/desktop-linux)
- Not in the Linux beta: Computer Use, dictation, and the Quick Entry hotkey on native Wayland (it needs the GlobalShortcuts portal there). Fedora and RHEL are unsupported. Cowork on Linux needs KVM and QEMU, and your user in the `kvm` group — [Claude Code docs: Desktop on Linux](https://code.claude.com/docs/en/desktop-linux)
- The Cowork built-in browser runs on macOS, Windows and Linux (beta) — [Anthropic blog, 26 Aug 2026](https://claude.com/blog/cowork-built-in-browser)
- The Desktop docs' shortcut text names only macOS and Windows keys for the Browser pane. The Linux page doesn't explicitly list "Browser pane" for Code sessions — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)

**Desktop-only, not the CLI**
- The in-app browser change "applies only to the Desktop Code tab, not to every terminal-based Claude Code instance" — [XenoSpectrum, 12 Jul 2026](https://xenospectrum.com/en/claude-code-desktop-built-in-browser-external-web/)
- Desktop runs its own copy of Claude Code with its own version number, separate from the `claude` command in the terminal — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)
- To move a CLI session into Desktop, use `/desktop` or `claude --desktop [--continue | --resume <id>]` (needs Claude Code v2.1.285+). It is available only on macOS and x64 Windows with a Claude subscription, so not on Linux. Inside Desktop, `/resume` lists CLI sessions from that computer and continues the same session — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)
- Direct observation in this research session: a Claude Code CLI session on macOS showed no `mcp__Claude_Browser__*` tools, though the synced `built-in-browser` skill was listed. Having the skill doesn't mean the tools are there — this session's tool list

**Cloud sessions linked to a computer**
- In cloud sessions linked to the person's computer, the tool prefix is `mcp__remote-devices__Claude_Browser__*`. There may first be a single `enable__mcp__remote-devices__Claude_Browser` tool to turn it on. The pane is reachable only while the desktop app is open and online. Approvals can be answered from any device, and a `request_access` tool may be present — local SKILL.md
- With the built-in browser set as the preferred browser, tasks started from web or mobile use the desktop app, which must be open. With Claude in Chrome preferred, the app needn't be open, though the session must be connected to a desktop — [Claude Help Center](https://support.claude.com/en/articles/16607400-use-the-built-in-browser-in-claude-cowork)

**Computer use**
- Desktop computer use: macOS 14+ and Windows; Pro, Max or Ultra only, not Team or Enterprise. Access is tiered by app category: browsers are view-only, terminals and IDEs are click-only, other apps get full access — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)
- CLI computer use: a macOS-only research preview, enabled as the `computer-use` server in `/mcp`. It is "not available on Linux or Windows". Claude prefers MCP, then Bash, then Claude in Chrome, before falling back to computer use — [Claude Code docs: Computer use (CLI)](https://code.claude.com/docs/en/computer-use)

### Inferences
- The user works in a Ghostty/tmux CLI. There, the pane is reachable only by moving the session into the desktop app, with `claude --desktop --continue` on the Mac. On Ubuntu, `/desktop` isn't supported, but Desktop's `/resume` picker should still find CLI sessions; this isn't verified on Linux.
- An Ubuntu desktop app with preview exists, but it's beta and Debian-only. Whether it has the Browser pane for Code sessions is likely but unconfirmed.
- For a remote Ubuntu box used over SSH from a Mac desktop, the pane loses its tools and you have to forward ports by hand.

### Gaps
- No doc explicitly confirms that the Code tab on Linux has the Browser pane, or names the Linux shortcut.
- It's unclear whether a terminal CLI session can drive the desktop pane through Remote Control or remote-devices. No source covers it.

## 3. Profile separation, sign-in persistence, site approvals, and safety vs an extension in the real browser

### Takeaway
The pane has its own profile, kept in the app's own browser storage and separate from your Chrome. It starts clean, with no logins or history. In Code sessions, cookies are cleared when the app quits unless **Keep cookies** is set to Shared or Per session. Cowork keeps sign-ins until you clear them, and can import cookies site by site. The first action Claude takes on a new site needs approval (Allow once, Always allow, or Deny). Safety classifiers review write actions in every mode. Its main safety edge over Claude in Chrome is isolation: Claude never touches your real tabs, passwords or signed-in accounts unless you sign in or import them. Prompt-injection risk is the same.

### Cited Findings
**Profile and sign-ins**
- "Separate from your personal browser, with none of your saved logins or history." **Keep cookies** (⋮ menu) controls whether cookies persist after you quit, and **Clear browsing data** wipes them. In SSH sessions cookies are lost when Desktop quits regardless — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)
- "Sign-ins and cookies from the pane stay in the app's own browser storage on the device." Cowork sessions keep them until **Clear browsing data**. "Code sessions clear them when the app quits, unless the user sets Keep cookies in the pane's menu to Shared or Per session." Pages load directly from the device, so local proxy, firewall and DNS rules apply — [Claude docs: Built-in browser (3P)](https://claude.com/docs/third-party/claude-desktop/browser)
- The local skill says "The built-in browser keeps its own persistent profile, shared across the desktop app's sessions." That matches Cowork. The Code-tab default (cleared on quit) differs — local SKILL.md vs [3P doc](https://claude.com/docs/third-party/claude-desktop/browser)
- Cowork cookie import works site by site from Chrome, Edge, Brave, Chromium or Firefox on macOS and Linux, and from Firefox only on Windows. Safari isn't supported — [Claude Help Center](https://support.claude.com/en/articles/16607400-use-the-built-in-browser-in-claude-cowork). The launch blog differs: Chrome, Edge or Firefox on macOS, and Firefox on Windows and Linux. It also says banking, email and SSO sites are excluded unless you opt in — [Anthropic blog](https://claude.com/blog/cowork-built-in-browser). The help article is likely the newer of the two.

**Site approvals**
- A permission card offers **Allow once**, **Always allow** (saved per site) or **Deny**. Outside Auto and Bypass modes, a domain allowlist is checked before navigating to a new site. In auto mode, safety classifiers review write actions such as typing "in every permission mode." — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)
- Approvals are per subdomain, stored locally, and can be revoked in Settings — [XenoSpectrum](https://xenospectrum.com/en/claude-code-desktop-built-in-browser-external-web/)
- In Auto mode the classifier is the only gate on navigation — [Digital Applied, 12 Jul 2026](https://www.digitalapplied.com/blog/claude-code-desktop-sandboxed-browser-agents-2026) (an agency blog that sells related services)
- Once a site is approved, "Claude can read and interact with its pages as the user sees them, including pages behind the user's sign-in" — [3P doc](https://claude.com/docs/third-party/claude-desktop/browser)

**Safety properties**
- In Cowork, password, one-time-code, card and SSN fields are kept out of screenshots and page reads (Desktop 6.28899.2+). A script Claude runs on the page can still read them — [3P doc](https://claude.com/docs/third-party/claude-desktop/browser)
- The built-in browser uses the same safeguards as Claude in Chrome, including action-vs-request checks. It carries the same prompt-injection risks, and Anthropic advises against using either browser for financial, medical or other people's data — [Claude Help Center](https://support.claude.com/en/articles/16607400-use-the-built-in-browser-in-claude-cowork); [Anthropic blog](https://claude.com/blog/cowork-built-in-browser)
- Isolation internals aren't documented beyond "sandboxed"/"clean profile". Don't assume it matches the Bash sandbox's OS-level isolation — [Digital Applied](https://www.digitalapplied.com/blog/claude-code-desktop-sandboxed-browser-agents-2026)
- Claude in Chrome by contrast works in the user's real Chrome or Edge "with the tabs and sign-ins the user already has there" — [3P doc](https://claude.com/docs/third-party/claude-desktop/browser). Docs guidance: use the pane "for building and testing, or for sites that don't need your identity"; use Claude in Chrome "when Claude should act as you" — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)

**Admin controls**
- `browserExternalPageTools: "disabled"` turns off Claude's tools on external pages. `disableBrowserExternalNavigation` blocks all external navigation; localhost previews still work. The pane follows the same allowlist and blocklist as the Chrome extension — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)

### Inferences
- **Viewing claude.ai artifacts (job 2):** a private artifact needs a claude.ai sign-in inside the pane's own profile, because the pane can't see Chrome's session. In Code sessions that sign-in is lost on quit unless Keep cookies is set to Shared. Inside a Claude Code session, the `Artifact` tool's `read` action returns the page source without any browser. This is inferred from the profile rules, not documented.
- The isolation is a real gain for testing localhost and for throwaway prototypes. It matters less for research on public pages.

### Gaps
- No doc says whether "Shared" vs "Per session" Keep-cookies applies across Code and Cowork sessions.
- The Linux cookie-import source list is inconsistent between two Anthropic pages.

## 4. Cost and plan availability

### Takeaway
I found no separate charge for the pane. It comes with the desktop app, and using it spends ordinary plan usage or tokens; screenshots are expensive in tokens. The Code tab needs a paid plan: Pro, Max, Ultra, Team or Enterprise. Computer use is Pro, Max or Ultra only.

### Cited Findings
- Code-tab 403 errors: "Verify you have an active paid subscription: Pro, Max, Ultra, Team, or Enterprise" — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)
- The Cowork built-in browser comes with Pro, Max and Ultra, and with Team and Enterprise unless an owner turns it off. On Enterprise it is admin-enabled. It is on by default once it reaches an account — [Claude Help Center](https://support.claude.com/en/articles/16607400-use-the-built-in-browser-in-claude-cowork); [Anthropic blog](https://claude.com/blog/cowork-built-in-browser)
- On third-party (Bedrock, Vertex and similar) Desktop deployments, the built-in browser is off by default and enabled with `builtinBrowserEnabled` — [3P doc](https://claude.com/docs/third-party/claude-desktop/browser)
- Computer use: Pro, Max or Ultra only, not Team or Enterprise — [Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop); [CLI computer use](https://code.claude.com/docs/en/computer-use)
- Pane screenshots are large, roughly like a full-page JPEG, and add up — [Pillitteri](https://pasqualepillitteri.it/en/news/8265/claude-code-built-in-browser-background)
- The preview features were "available now to all users" of Claude Code desktop in Feb 2026 — [Anthropic blog](https://claude.com/blog/preview-review-and-merge-with-claude-code)

### Inferences
- On a Pro or Max plan, the four jobs cost nothing extra beyond usage. Preferring `get_page_text` over screenshots keeps usage down.

### Gaps
- No official statement gives the pane's price or whether it has its own usage limits.
- For the Ubuntu work machine: if the employer is on Team or Enterprise, an org owner could disable the pane. I couldn't verify that org's settings.

## 5. The local skill files: what they say, and are they useful?

### Takeaway
Both skills are short, Anthropic-authored, and proprietary-licensed. They're useful as operating rules once the tools are present: how to load the tools, prefer text over screenshots, handle approvals, and report offline. Neither decides which browser to use. That choice is left to a `<browsers>` section of the session prompt or to whichever browser is connected. The built-in-browser skill is written for Cowork and cloud-linked sessions. Its "cannot open localhost" rule is wrong for local Code-tab sessions.

### Cited Findings
Paths:
- `/Users/jethendricks/.claude/skills/synced/4fe9b432-0bca-4308-8321-8a7298830e02_a76a72a2-634f-426b-9f8e-c85f6e8c0f60/built-in-browser/SKILL.md`
- `/Users/jethendricks/.claude/skills/synced/4fe9b432-0bca-4308-8321-8a7298830e02_a76a72a2-634f-426b-9f8e-c85f6e8c0f60/chrome-browser/SKILL.md`
- A sibling, `computer-use/SKILL.md`, is in the same folder.

**built-in-browser SKILL.md**
- Its compatibility line reads: "Cowork in the Claude desktop app, and Cowork Remote or upgraded claude.ai sessions linked to a computer running the desktop app". It doesn't name the Code tab.
- **Visibility:** the pane shares the side panel with artifacts, documents and file previews, one at a time. It keeps working while hidden. Before asking the person to act in it, Claude calls `tabs_context`. If the pane is hidden, Claude asks them to press Cmd+Shift+B or Ctrl+Shift+B, or to click the globe icon.
- **Sign-ins:** "persistent profile, shared across the desktop app's sessions". Treat existing sessions as the person's: never sign out or change credentials.
- **Tabs:** `preview_start` with a `url` opens a new tab and returns a `tabId`. Prefer it over `tabs_create` + `navigate`. Omitting `tabId` targets the active tab.
- **Loading:** load all the tools in one ToolSearch call using the full name prefix, `max_results: 64`.
- **Reading:** prefer `get_page_text`/`read_page` over screenshots. Screenshot only when the layout is the point.
- **Approvals:** wait rather than work around them. A refused site gets reported and skipped. In remote sessions, call `request_access` with scope "once" or "site" and then retry.
- **Cannot open:** `file://` URLs, or localhost servers Claude starts itself. Use an artifact for generated HTML instead.
- **Offline:** if the remote tools can't reach the desktop app, say it looks offline rather than retrying.

**chrome-browser SKILL.md**
- Its compatibility line reads: "Claude Code, Cowork (desktop and remote), and claude.ai sessions upgraded to Cowork Remote, when the Claude in Chrome extension is connected". It explicitly includes the Claude Code CLI.
- It acts in the person's real Chrome "with their existing sign-ins".
- **Loading:** load the core tools in one `select:` ToolSearch call: `tabs_context_mcp`, `navigate`, `computer`, `read_page`, `tabs_create_mcp`, `tabs_close_mcp`. Add console, network, `form_input`, `gif_creator` or `javascript_tool` as the task needs them.
- **Tabs:** call `tabs_context_mcp` first, then work in a new tab. Reuse an existing tab only when asked. Close the tabs you created. Never reuse stale tab IDs.
- **Site permissions:** per site, set in the extension or the app.
- **GIF recording, console filtering:** GIFs via `gif_creator`; filter console output with the `pattern` regex.
- **Dialogs:** avoid JS alert, confirm and prompt dialogs, because they block the extension.
- **When to stop:** stop and ask after 2 or 3 failures.

**Choosing between them**
- Neither skill chooses: each says it "does not decide which browser to use".
- The computer-use skill says to follow a `<browsers>` section of the prompt if one is present, otherwise use whichever browser is connected. If neither is connected, ask the person to connect one rather than falling back to computer use — local `computer-use/SKILL.md`
- The Cowork setting is **Settings > Cowork > Preferred browser**. If you already use Claude in Chrome, it stays the default. If the preferred browser is unavailable, Claude uses the other one and says so — [Claude Help Center](https://support.claude.com/en/articles/16607400-use-the-built-in-browser-in-claude-cowork)

### Inferences
- For the user's terminal-first setup, the chrome-browser skill is the one that applies day to day. The built-in-browser skill matters only after moving a session into Desktop or working from Cowork.
- The skill's localhost and `file://` rule could wrongly steer a Code-tab session away from the pane. Treat it as Cowork/VM-specific.

### Gaps
- The skills give no version or date, so I can't tell how current they are relative to the July to September 2026 changes.

## 6. How people use it for previewing frontend changes; reviews and complaints

### Takeaway
Hands-on write-ups describe a smooth edit-and-check loop in one session: Claude edits code, the dev server reloads, and Claude submits forms and checks the result. Reviewers see it as roughly matching Cursor's browser. The main complaints are about reliability (hidden-pane stalls, crashes on Windows, IPv6 and redirect edge cases), the missing tools over SSH, one preview shared across sessions, and the token cost of screenshots. Write-ups recommend Playwright for unattended or CI work.

### Cited Findings
- **Classmethod hands-on** (Claude Code around v2.1.206): a Vite + React + TS dev server in the Code tab's Browser pane. Claude reproduced an inverted email-validation bug by submitting the form, fixed it, and confirmed "Login successful". "Editing the code and verifying it on screen proceeded continuously within the same Claude session." The author sees heavy overlap with Cursor's browser and frames the choice as one of fit — [Classmethod](https://dev.classmethod.jp/en/articles/reona-claude-desktop-browser-function/)
- **Feb 2026 launch:** Claude "views the webapp UI, reads console logs, catches errors, and keeps iterating" — [Anthropic blog](https://claude.com/blog/preview-review-and-merge-with-claude-code)
- **Pillitteri:**
  - fine for attended frontend checks; unreliable for unattended or background use because of throttling
  - it's false that logins are unsupported: sign-in works
  - turn on "Persist sessions" to keep cookies and local storage across server restarts

  Source: [Pillitteri](https://pasqualepillitteri.it/en/news/8265/claude-code-built-in-browser-background)
- **XenoSpectrum:** the pane widens both productivity and attack surface, since read and write permissions sit in one session. Start with official docs, staging and internal tools, and grant external write permissions case by case — [XenoSpectrum](https://xenospectrum.com/en/claude-code-desktop-built-in-browser-external-web/)
- **Digital Applied:** the pane "is a session tool, not a pipeline". Playwright or Stagehand stay the right choice for CI and regression suites — [Digital Applied](https://www.digitalapplied.com/blog/claude-code-desktop-sandboxed-browser-agents-2026)
- **Bug reports:** see the list in section 1. An SSH-mode bug where "start the dev server" didn't open the preview was filed Feb 2026 and closed Mar 2026 — [GitHub #27381](https://github.com/anthropics/claude-code/issues/27381)

### Inferences
- For the user's job 3, the practical pattern is:
  1. Keep the Browser pane visible.
  2. Check in a `.claude/launch.json` with `autoPort`.
  3. Let auto-verify run.
  4. Bind dev servers to 127.0.0.1 or dual-stack, to avoid the IPv6 bug.

  For headless or regression checks, keep Playwright in the CLI.

### Gaps
- I found no Reddit or Hacker News threads with substantive user reviews; search returned only GitHub issues and their mirrors.
- I couldn't open GitHub issue pages to confirm which bugs are still open as of November 2026.
- I found no first-hand reports on the Linux beta's preview or Browser pane.
