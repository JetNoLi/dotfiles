# Planning canvas: handover to the work machine

Written 2026-11-28 on the Mac, task `dotfiles--planning-canvas`. This is for a Claude session on the work machine to pick up. It holds requirements only. Nothing is built.

## The idea

An interactive space for refining requirements with Claude. v1 is one part of it: an architecture and diagram **canvas**. You can click a node, edit it, comment on it and ask questions about it, and Claude edits the diagram too. A second part, an interactive prototyping space, is left for later.

The canvas is a **component** that a page mounts (the family page, the review page, a plan page), not a page of its own. It is tied to a wb task, and usually to a task family.

## Why the work machine

- The first real build goes on the work machine's `wb-store`. The family, review and task pages are there, and so is the comment delivery the canvas reuses.
- The Mac has no wb-store until the store is ported at verdict time (`docs/roadmap.md`).
- claude.ai pages are used only on the Mac and only for personal repos, so at work the canvas has to be served locally by wb-store.

## Settled (Jet's answers, grilling round 1)

| Question | Answer |
|---|---|
| Which machine first | Settle the UI and flow by prototyping on the Mac, then build on the work machine's wb-store. |
| Scope | v1 is the canvas only. Revisit the prototyping space after one real use. |
| What a node is | A typed record is the direction: kind, title, status, description, links to a task and to repo files. Still to refine (see "Open" below). |
| Who answers a comment on a node | The task's own Claude session, through the review page's delivery (turn end, session start or idle prompt, held while the last turn ends with "Needs you"). The session may use sub-agents for research or reply directly. The same session makes Claude's edits to the diagram. |
| Where the diagram lives | A text file next to the task's file. wb-store reads and writes it, and Claude edits it with normal file tools. |
| Layout | Automatic layered layout (ELK or dagre style) with drag-to-pin: a node you drag stays where you put it, and layout passes move everything else. |
| First real use | Chosen on the work machine. |

## What the prototype showed

The prototype is a single HTML file. It is kept on the branch `prototype/planning-canvas-nodes` at `prototypes/planning-canvas-nodes.html`. Open it in a browser; it loads nothing but Google Fonts. It compares three node shapes:
- A: plain text.
- B: a typed record.
- C: a node that is a wb task.

It also compares three layouts (Hand, Auto + pin, Auto only), with a button that simulates Claude adding nodes.

Jet's verdict:
- B has the most promise.
- **The side inspector doesn't work.** Editing many text fields by hand with unclear vocabulary is a chore. Whatever replaces it should need less typing. One option to test is Claude filling the fields from the conversation and Jet only correcting them.
- C can't draw actors, existing systems or open questions, so it doesn't fit the job.
- With a hand layout, every Claude edit leaves Jet to tidy up. Auto + pin avoids that.

## Facts already checked

- **tldraw** runs without a licence key in development, and it counts plain HTTP, `localhost` or loopback addresses, and non-production builds as development. A wb-store page on `http://localhost` is therefore fine. A production key is needed only for HTTPS on a real domain with `NODE_ENV=production`. Sources: https://tldraw.dev/sdk-features/license-key and https://tldraw.dev/community/license.
- **Excalidraw** is MIT-licensed.
- The family DAG plan (`docs/plans/2026-09-23-001-feat-family-dag-view-plan.md` in the work repo) already draws a read-only inline-SVG graph of a family. It may be a starting point for the renderer.

## Open: the next round of questions

Jet wants the UX worked out through three user scenarios. Walk through each one before deciding the editor and the engine:

1. **Planning an architecture** for something new.
2. **Refactoring something:** first a picture of what exists, then restructuring it. This raises the question of who draws the first picture from the code, and how.
3. **A diagram of its own,** for example a GCP workflow drawn from its `workflow.yml`, as against diagrams that sit inside a page as one or more sections. This raises the question of whether a diagram generated from a source file is read-only or can be edited back into the file.

Questions that depend on those scenarios:
- **Editor:** inline editing on the canvas, a lighter panel, or Claude-filled fields that Jet confirms. Which fields are shown by default.
- **Node vocabulary:** a fixed list of kinds and statuses, or one per diagram. The prototype used component, service, store, actor, question and proposed, agreed, built. Jet found that vocabulary unclear.
- **Engine:** tldraw, Excalidraw, or SVG drawn by our own code with an ELK layout. Typed nodes plus auto-layout may suit our own renderer better than a freehand whiteboard engine.
- **Mount API:** how a host page mounts the canvas (a web component, or a script pointed at a diagram file), and how many diagrams one task can have.
- **Edit sync:** what happens when the page and Claude write the file at the same moment, and how open pages learn of changes.

## How to continue

- Grill the scenarios with Jet one round at a time, recommending an answer for each question. Matt Pocock's `grilling` and `prototype` skills are vendored in JetNoLi/dotfiles PR #21 if the work machine wants them.
- Record each settled answer in the task's Decisions with `wb decision`.
- Don't start building until Jet confirms the grilling has reached a shared understanding.
