# Redly

**Redly** puts every real screen of your app or website on one map and lets your team change the product from there: point at a screen, say what should change, and a coding agent (Claude Code or Codex) changes the code on your own Mac and comes back with Before and After screenshots and a pull request.

In one line: **Redly is Figma and Claude Code in one workspace, working on your real app instead of on mockups.**

Redly is for:

1. **Product owners and product managers** who want to see the whole product and ask for changes in plain words.
2. **Founders** who ship UI changes without a frontend hire and want to know where users leave.
3. **Product designers** who change the real app, not another mockup.
4. **Small product teams, agencies and people who build with AI** (Claude, ChatGPT, Codex) and need eyes on what the AI changed.

| | |
|---|---|
| Product | Redly |
| What it is | A map of your product's real screens, with comments, a project chat, tasks for a coding agent, and funnel analytics on the same screens |
| Platforms it works on | iOS (SwiftUI), Android (Jetpack Compose), Flutter, web (Next.js, Vite, SvelteKit, Nuxt, Astro, single-page apps), Storybook |
| Your AI | Claude Code on your Claude plan or Anthropic key; Codex on your ChatGPT plan or OpenAI key; Gemini and any OpenAI-compatible key for edits |
| Where the agent runs | On your own Mac (the Redly Mac app), or the `redly` command line tool on macOS or Linux |
| Your code | Stays in your repository. Every change is an ordinary pull request you review and merge |
| Website | <https://redly.app> |
| App | <https://app.redly.app> |
| MCP server | `https://app.redly.app/mcp` (for Claude, Claude Code, Cursor, Codex and other MCP clients) |
| Founder | Dmytro Nikolaienko, product designer |
| Contact | support@redly.app |
| Social | [YouTube](https://www.youtube.com/@Redlyapp) · [Instagram](https://www.instagram.com/redly.app/) · [Facebook](https://www.facebook.com/profile.php?id=61597562786099) |
| Price | Free plan; Solo $24 a month; Team from $25 per seat a month billed yearly; Reviewers free. See [pricing](docs/pricing.md) |
| Stage | Open sign-up since December 2026. Web capture is available; iOS, Android and Flutter capture are in early access |

## Contents

- [What Redly does](#what-redly-does)
- [How Redly works](#how-redly-works)
- [Bring your own AI](#bring-your-own-ai)
- [Integrations](#integrations)
- [Funnels, drop-off and site analytics](#funnels-drop-off-and-site-analytics)
- [What Redly is not](#what-redly-is-not)
- [Guides](#guides)
- [FAQ](#faq)
- [Machine-readable files](#machine-readable-files)
- [Examples](#examples)
- [Licenses](#licenses)

## What Redly does

### A map of every real screen

Redly captures the screens from your app's own code and lays them out as flows, with arrows for how people move between them. The map is updated with every build, so it shows the product as it is, not as it was designed.

- **No SDK in your app.** The capture uses what the code already has: SwiftUI previews, Compose previews, Flutter golden tests, web routes, Storybook stories, and a walk of the running app on a simulator.
- **Versions.** Each screen keeps its versions over time, so you see what changed in a release.
- **Guide:** [The map of screens](docs/map-of-screens.md)

### Change the product by pointing at it

Open a screen, circle the spot, write what should change. The comment becomes a task for a coding agent.

- The agent runs on your own Mac, in your repository, with your own AI plan or key.
- It comes back with **Before and After** on the real screen, and a second agent reviews the result before you look.
- Changes add up into a working version on your Mac. **Undo** takes one back out. **Make PR** sends them all as one pull request when you say so.
- Tasks about one screen go in turn; tasks about different screens run side by side.
- **Guide:** [Changes with a coding agent](docs/changes-with-an-agent.md)

### A chat that knows your product

Every project has a chat. The agent behind it reads your map, comments, tasks and code, and answers on your own Mac with your own Claude.

- Ask a question about a screen, or describe a change: the chat starts the task.
- Paste a Figma frame's link: the agent says how the frame differs from the real screen and changes the code.
- It can read and write in the tools you connect: Linear, Slack, GitHub pull requests.
- **Guide:** [The project chat](docs/chat.md)

### Analytics on the screens themselves

Connect PostHog or Firebase Analytics and every arrow on the map shows how many people go on to the next screen, and where they leave.

- Funnels and drop-off per screen and per step.
- Redly proposes one change for each place where people leave; one press gives it to the agent as a task.
- For websites, Google Search Console shows how the site is found in Google.
- **Guide:** [Funnels and drop-off](docs/funnels-and-drop-off.md)

### For the whole team

- Comments, reactions and chat on the screens, for everyone including free Reviewers (clients, stakeholders, testers).
- Roles: Owner, Admin, Product, Builder, Reviewer, Guest. See [Roles and pricing](docs/pricing.md).
- A consistency check that runs after every capture and finds wording, casing and placeholder text that does not match the rest of the product.
- A brand kit per project (colours, type, spacing, radii, logos and the design tokens from your code) that the agents follow.

## How Redly works

```
Your repository (GitHub)             Your Mac
        │                               │
        │  capture: previews, routes,   │  the Redly Mac app or `redly` CLI
        │  golden tests, a walk of      │  runs the Runner: your coding agent
        │  the running app              │  (Claude Code or Codex) in a checkout
        ▼                               ▼
   ┌───────────────────────────────────────────┐
   │ Redly (app.redly.app)                     │
   │ the map of real screens, their versions,  │
   │ comments, chat, tasks, funnels            │
   └───────────────────────────────────────────┘
        ▲                               │
        │  you circle a spot and say    │  Before and After on the real
        │  what should change           │  screen, then one pull request
```

1. **Capture.** The screens come from your code: on a push through a GitHub Action in your own CI, or from a folder on your Mac through the Mac app. Each capture also records which file drew each element.
2. **Ask.** A person points at a screen and says what should change, in a comment, in the chat or by tapping an element.
3. **Change.** The Runner on your Mac starts your coding agent with the right file and the screen's picture as context, checks the change, and captures the screen again.
4. **Review.** You see Before and After on the real screen, with a second agent's review. Changes add up on your Mac.
5. **Ship.** Make PR sends the changes as one pull request to your repository, where your usual review and CI apply.

## Bring your own AI

Redly does not resell AI. The agent work runs on your own plan or key, and your provider bills you directly.

- **Claude:** Claude Code on your Mac, on your Claude Pro or Max plan, or on an Anthropic API key.
- **OpenAI / ChatGPT:** the Codex CLI on your machine, on your ChatGPT plan or an OpenAI API key.
- **Other keys for edits:** Google Gemini and any OpenAI-compatible endpoint (for example OpenRouter, Mistral, Groq, xAI).
- **Your own assistant as a client:** Claude, Claude Code, Cursor, Codex and other MCP clients read your map, comments, tasks and drop-off through Redly's MCP server.

Guides: [Connect your AI](docs/connect-your-ai.md), [The MCP server](docs/mcp.md).

## Integrations

| Works with | What it does in Redly | Guide |
|---|---|---|
| GitHub | Captures screens on every build through a GitHub App, and takes every change as a pull request | [GitHub](docs/integrations/github.md) |
| Claude Code | Runs the changes on your Mac on your own Claude plan | [Connect your AI](docs/connect-your-ai.md) |
| Codex | Runs the changes with the Codex CLI on your machine | [Connect your AI](docs/connect-your-ai.md) |
| Figma | The chat reads your Figma frames and takes their brand; the plugin draws your real screens in your file | [Figma](docs/integrations/figma.md) |
| PostHog | Screen views and events show where people drop off on your map | [Analytics](docs/integrations/analytics.md) |
| Firebase Analytics | Screen views read once a day from GA4 or the BigQuery export | [Analytics](docs/integrations/analytics.md) |
| Google Search Console | Clicks, impressions and the queries behind them, for a website | [Analytics](docs/integrations/analytics.md) |
| Linear | Links comments and tasks to issues, with status kept the same both ways | [Linear](docs/integrations/linear.md) |
| Slack | Posts what happens on your screens to your channels, with link previews and a daily digest | [Slack](docs/integrations/slack.md) |
| Customer.io | The chat reads your emails, shows them, and changes one when you say so | [More integrations](docs/integrations/more.md) |
| Cloudflare | The agent puts your sites and backends online on your own Cloudflare account | [More integrations](docs/integrations/more.md) |
| MCP clients | Claude, Claude Code, Cursor, Codex and others read your product through `https://app.redly.app/mcp` | [The MCP server](docs/mcp.md) |

## Funnels, drop-off and site analytics

Redly shows product analytics where the product is: on the screens.

- **Where people leave.** With PostHog or Firebase Analytics connected, each arrow between two screens shows how many people go on, and each screen shows how many leave there.
- **Funnels.** A flow on the map is a funnel: sign-up, onboarding, checkout. You see the step that loses the most people next to the comments and tasks on that step.
- **Recommendations.** When new numbers come in, Redly looks at where people leave and proposes one change for each place. One press makes it a task for the agent.
- **Websites.** Google Search Console adds how the site is found in Google: clicks, impressions and queries.
- **For your own assistant.** The MCP tool `get_dropoff` gives the same numbers to Claude, Cursor or Codex, per screen, per arrow and per funnel.

Guide: [Funnels and drop-off](docs/funnels-and-drop-off.md).

## What Redly is not

- **Not an app builder that owns your code.** Redly works in your own repository. There is no export step and no lock-in: every change is a pull request.
- **Not a hosted AI.** The coding agent runs on your own Mac with your own Claude plan or key. A Claude Pro or Max plan cannot be used by a third-party service, which is why the agent runs on your machine.
- **Not a mockup tool.** The screens on the map are captures of the real app, made from its code. Design files are read (Figma links), not replaced.
- **Not an SDK.** Nothing is added to your app to capture its screens.
- **Not a replacement for your review.** A second agent reviews each change, and you still approve what is merged.
- **No hosted Runner yet.** Agent tasks need a Mac (or a Linux machine for web projects) of yours that is on. iOS work needs a Mac with Xcode.

## Guides

**Start**
- [Getting started](docs/getting-started.md)
- [The map of screens: how capture works per stack](docs/map-of-screens.md)
- [Changes with a coding agent: comment, Before and After, Undo, Make PR](docs/changes-with-an-agent.md)
- [The project chat](docs/chat.md)
- [The Runner: the Mac app and the command line](docs/runner.md)

**Your AI and your tools**
- [Connect your AI: Claude, ChatGPT / Codex, your own keys](docs/connect-your-ai.md)
- [The MCP server: give Claude, Cursor or Codex your product](docs/mcp.md)
- [GitHub](docs/integrations/github.md) · [Figma](docs/integrations/figma.md) · [Linear](docs/integrations/linear.md) · [Slack](docs/integrations/slack.md) · [PostHog, Firebase and Search Console](docs/integrations/analytics.md) · [Customer.io and Cloudflare](docs/integrations/more.md)

**Analytics**
- [Funnels and drop-off: find where users leave and fix it](docs/funnels-and-drop-off.md)

**By role**
- [Product owners and product managers](docs/use-cases/product-owners.md)
- [Founders](docs/use-cases/founders.md)
- [Product designers](docs/use-cases/designers.md)
- [Agencies, team leads and people who build with AI](docs/use-cases/teams-and-agencies.md)

**By what you have**
- [A new app from zero, an iOS app, an Android app, a Flutter app, a website](docs/use-cases/by-product.md)

**Compared with**
- [Figma, Claude Code, Cursor, Lovable, v0, Linear](docs/compare/README.md)

**More**
- [Roles and pricing](docs/pricing.md)
- [FAQ](docs/faq.md)
- [Glossary](docs/glossary.md)

## FAQ

**What is Redly?**
A workspace that keeps every real screen of your iOS, Android, Flutter or web app on one map, where your team says what should change and a coding agent on your own Mac changes the code and returns Before and After screenshots and a pull request.

**Is Redly a Figma alternative?**
For teams whose app is already built, often yes. Figma shows what the product could be; Redly shows what the product is and changes it in code. Redly reads Figma frames, so the two work together.

**Which AI does Redly use?**
Yours. Claude Code on your Claude plan or Anthropic key, or Codex on your ChatGPT plan or OpenAI key. Redly does not resell AI.

**Do I need a Mac?**
For agent work, yes today: the agent runs in the Redly Mac app, or in the `redly` command line tool on macOS or Linux. iOS work needs a Mac with Xcode. Looking at the map, commenting and reviewing work in any browser.

**Who owns the code?**
You do. Redly works in your own repository and every change is an ordinary pull request.

**Can Redly show where users drop off?**
Yes. Connect PostHog or Firebase Analytics and the map shows how many people reach each screen and where they leave, with a proposed change for each place.

**How much does Redly cost?**
There is a Free plan. Solo is $24 a month. Team seats start at $25 a month billed yearly, and Reviewers are free. The AI runs on your own plan or key.

**Can ChatGPT, Claude or Cursor read my Redly project?**
Yes, through the MCP server at `https://app.redly.app/mcp`: the map, comments, tasks, the brand kit and drop-off.

More: [docs/faq.md](docs/faq.md).

## Machine-readable files

- [`llms.txt`](llms.txt): an index of this repository for AI assistants ([llmstxt.org](https://llmstxt.org) format). The website has its own at <https://redly.app/llms.txt> and the whole site as text at <https://redly.app/llms-full.txt>.
- [`organization.jsonld`](organization.jsonld): schema.org `Organization`, `SoftwareApplication` and `Person` entries.
- [`CITATION.cff`](CITATION.cff): how to cite this repository.

## Examples

[`examples/`](examples/) holds small, self-contained code about product screens and funnels: a funnel drop-off calculator, a flow map rendered as a Mermaid diagram, and a WCAG contrast checker for design tokens, each with tests. They are teaching examples, not Redly's product code.

## Licenses

This repository has two licenses:

- **Documentation** (everything outside `examples/`, including this README and `docs/`): [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). You may share and adapt it with credit to Redly.
- **Code in `examples/`:** [MIT](examples/LICENSE).

"Redly" and the Redly logo are names and marks of Redly; the licenses do not grant rights to them. Figma is a trademark of Figma, Inc. Claude and Claude Code are trademarks of Anthropic, PBC. ChatGPT and Codex are trademarks of OpenAI. GitHub, Linear, Slack, PostHog, Firebase, Google Search Console, Customer.io, Cloudflare, Cursor, Lovable and v0 are trademarks of their owners. Redly is not affiliated with any of them.

## Contributing

Corrections are welcome: see [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md). This repository describes the product; it does not contain its source code.
