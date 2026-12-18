# Connect your AI: Claude, ChatGPT / Codex, your own keys

Redly does not resell AI. You bring your own, and your provider bills you directly. This guide says which AI does what.

## Two kinds of AI work

| Work | What runs it | What you need |
|---|---|---|
| **Changes to your code** (a comment, the chat, a task) | A coding agent on your own machine: Claude Code or the Codex CLI, started by the Runner | A Claude plan or Anthropic key for Claude Code; a ChatGPT plan or OpenAI key for Codex |
| **Small edits by tap-to-edit and other API calls** | Your own provider key, kept encrypted in the workspace | An Anthropic, OpenAI or Google Gemini key, or any OpenAI-compatible endpoint (OpenRouter, Mistral, Groq, xAI) |

Chat answers and summaries work before you add a key, on the AI answers included in your plan.

## Claude (Claude Code)

1. Install Claude Code on your Mac and sign in with your Claude Pro or Max plan, or set an Anthropic API key.
2. In Redly, open Settings, Integrations, Claude and press **Connect Claude**. The Mac app checks that Claude Code is installed and signed in.
3. Ask for a change. The Runner starts Claude Code in a checkout of your repository.

A Claude Pro or Max plan cannot be used by a third-party service. It works only through your own Runner on your own Mac, which is how Redly uses it.

## ChatGPT and OpenAI (Codex)

1. Install the Codex CLI and sign in with your ChatGPT plan, or set an OpenAI API key.
2. Start the Runner with Codex among its agents (the Mac app finds it; on the command line `redly runner start --agents claude_code,codex`).
3. Give a task to Codex: pick it as the task's agent.

## Your own assistant as a client (MCP)

Claude (claude.ai and the desktop app), Claude Code, Cursor, Codex and any other MCP client can read your Redly project: the map, the comments, the tasks, the brand kit and where users drop off. See [The MCP server](mcp.md).

## Keys and budgets

- Owners and Admins add keys in Settings, AI keys. Redly tests a key when it is saved and then shows only its last 4 characters.
- Keys are encrypted per workspace and never shown again.
- Owners, Admins and Product people can set budgets. Each task shows an estimate before it runs and its cost after.

## Which model

Redly picks a model and effort for each task by its size and lets you choose your own on any task or in the chat. A change a person sends back is retried one step up.

Source of truth: <https://redly.app/docs/ai-keys>, <https://redly.app/with/claude-code>, <https://redly.app/with/codex>.
