# Glossary

**Map.** Every screen of a project laid out as flows, with arrows for how people move between screens.

**Flow.** A group of screens people go through in order: sign-up, onboarding, checkout. A flow can be read as a funnel.

**Screen.** One real screen of the app or one page of the website, captured from the code, with its versions.

**Capture.** Making the screens from the code: previews, routes, stories, golden tests and a walk of the running app. Runs on a Runner or in CI.

**Version.** One capture of a screen at one commit. A push to the main branch adds versions; a pull request adds preview versions.

**Comment.** A note pinned on a spot of a screen. Its pin has a number. A comment can become a task.

**Task.** A piece of work with an owner (a coding agent or a person), a model, an estimate and a status.

**Coding agent.** Claude Code or the Codex CLI, started by the Runner on your machine, in your repository.

**Runner.** The part of Redly on your machine that takes tasks, runs the agent and takes the screenshots. In the Mac app or the `redly` command line tool.

**Before and After.** The same screen captured before and after a change, side by side.

**Working version.** The changes kept on your Mac, one on another, before they are sent as a pull request.

**Undo.** Takes one change out of the working version.

**Make PR.** Sends the working version's changes to your repository as one pull request.

**Tap-to-edit.** Tap an element on a screen and say the change; the agent gets only the file that drew it.

**Project chat.** A conversation with an agent that knows the project's screens, comments, tasks and code.

**Brand kit.** A project's colours, type, spacing, radii, logos and the design tokens from its code. Agents follow it.

**Funnel.** Screens in the order people go through them, with how many reach each one.

**Drop-off.** The people who reach a screen and do not go on to the next.

**Reviewer.** A free role for stakeholders, clients and testers: they look and comment.

**MCP.** Model Context Protocol. Redly's MCP server gives your own AI assistant your projects: `https://app.redly.app/mcp`.

**Bring your own key (BYOK).** The AI runs on your own plan or provider key; Redly does not resell it.
