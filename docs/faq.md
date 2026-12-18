# FAQ

## What Redly is

**What is Redly?**
Redly is a workspace that keeps every real screen of your iOS, Android, Flutter or web app on one map. Your team says what should change on a screen, and a coding agent (Claude Code or Codex) changes the code on your own Mac and returns Before and After screenshots and a pull request.

**How is Redly different from Figma?**
Figma holds designs. Redly holds the screens of the app you shipped, captured from its code and updated with every build, and changes them in the code. Redly reads Figma frames, so an approved design can be brought into the app from a link.

**How is Redly different from Claude Code or Cursor?**
Claude Code and Cursor are coding tools for a terminal or an editor. Redly is the visual side: it shows every screen, lets anyone on the team point at what should change, runs the coding agent for them and shows the result on the real screen. Redly runs Claude Code; it does not replace it.

**How is Redly different from Lovable, v0 or Bolt?**
Those build a new app from a prompt, in their own environment. Redly works on the app you already have, in its own repository, on iOS, Android, Flutter and the web. It can also start a new app from a description, in a folder on your Mac that you own.

**Who is Redly for?**
Product owners and product managers, founders, product designers, small product teams, agencies, and people who build their own apps with AI.

## AI

**Which AI does Redly use?**
Yours. Claude Code on your Claude Pro or Max plan or an Anthropic key, or the Codex CLI on your ChatGPT plan or an OpenAI key. For small edits also Google Gemini or any OpenAI-compatible key.

**Where does the coding agent work on my code?**
In a checkout on your own machine, with your own AI plan or key. Redly's servers keep the screenshots, the map, comments, tasks and which file drew which element. With the GitHub App installed, Redly reads the repositories you allowed, as any GitHub App does, to set up capture and open pull requests.

**Can my own assistant read my Redly project?**
Yes. Add the MCP server `https://app.redly.app/mcp` to Claude, Claude Code, Cursor, Codex or another MCP client. See [The MCP server](mcp.md).

**Can I use Redly with ChatGPT?**
For changes to code, through Codex, OpenAI's coding agent, on your ChatGPT plan. As a client, any assistant that supports remote MCP servers with OAuth can connect to Redly's MCP server.

## Platforms

**Which platforms does Redly work with?**
iOS (SwiftUI), Android (Jetpack Compose), Flutter and the web (Next.js, Vite, SvelteKit, Nuxt, Astro, single-page apps), plus Storybook. Web capture is available; iOS, Android and Flutter are in early access. React Native is planned.

**Do I need a Mac?**
For agent work, yes today: the Redly Mac app, or the `redly` command line tool on macOS or Linux. iOS work needs a Mac with Xcode. The map, comments, chat history and review work in any browser. A team can share one Mac that stays on.

**Do I have to add an SDK to my app?**
No. The capture uses what the code already has: previews, routes, stories and tests.

**What about screens behind a sign-in?**
The walk of the running app can sign in with test accounts you add in the Mac app. They stay in your Mac's Keychain.

## Changes

**How do I ask for a change?**
Circle a spot on a screen and write what should change, tap an element, or describe it in the project's chat.

**How do I review what the agent did?**
Before and After on the real screen, with the changed places framed, the agent's own summary, and a second agent's review. Then Make PR, and your usual review on GitHub.

**Can I undo a change?**
Yes. Until Make PR, every change is kept on your Mac and Undo takes it back out.

**Who owns the code?**
You do. Redly works in your repository and every change is an ordinary pull request.

## Analytics

**Can Redly show where users drop off?**
Yes. Connect PostHog or Firebase Analytics. Every arrow of the map shows how many people go on, and a funnel marks the step that loses the most.

**Does Redly recommend what to fix?**
Yes. When new numbers come in, Redly proposes one change for each place where people leave, and one press gives it to the agent as a task.

**Does it work for websites and sales funnels?**
Yes. A website's pages are on the map like an app's screens, a funnel can be any path through them, and Google Search Console adds how the site is found in Google.

## Price

**How much does Redly cost?**
Free to start. Solo is $24 a month. Team seats start at $25 a month billed yearly. Reviewers are free. See [Roles and pricing](pricing.md).

**Is the AI included?**
No. It runs on your own plan or key and your provider bills it. Redly shows the cost of every run.

## Company

**Who makes Redly?**
Redly is founded by Dmytro Nikolaienko, a product designer. Contact: support@redly.app.

**Where is the product?**
Website <https://redly.app>, app <https://app.redly.app>, Mac app <https://redly.app/download>.
