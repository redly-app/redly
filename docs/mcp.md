# The MCP server: give Claude, Cursor or Codex your product

Redly runs a remote MCP server at **`https://app.redly.app/mcp`**. Add it to your AI assistant once, sign in with your Redly account, and the assistant can read your projects as you: the map of screens with their source files, the comments pinned on them, the tasks and their pull requests, the brand kit, and where users drop off.

Then ask things like:

- "What is broken on the checkout screen?"
- "Fix what the comments on Sign up say."
- "Which step of onboarding loses the most people?"
- "Which file draws the Payment screen?"

## Add it

**Claude Code**

```
claude mcp add --transport http redly https://app.redly.app/mcp
```

Then run `/mcp` in Claude Code and choose it to sign in. Add `--scope user` to have it in every project on this machine, or `--scope project` to share it with your team in `.mcp.json`.

**Claude (claude.ai and the desktop app)**

1. Open Settings, then Connectors, and choose Add custom connector.
2. Name it Redly and paste `https://app.redly.app/mcp` as the URL.
3. Choose Connect and sign in.

**Cursor**

Add to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a repository), then choose Connect next to it in Cursor's MCP settings:

```json
{
  "mcpServers": {
    "redly": { "url": "https://app.redly.app/mcp" }
  }
}
```

**Codex**

Add to `~/.codex/config.toml`, then sign in from the terminal:

```toml
[mcp_servers.redly]
url = "https://app.redly.app/mcp"
```

```
codex mcp login redly
```

**Any other MCP client**

Any client that speaks Streamable HTTP and OAuth 2.1 works: give it `https://app.redly.app/mcp`. It finds the sign-in on its own.

## Signing in

- The browser opens Redly. Pick the workspace and the access: **Read only**, or **Read, comment and make tasks**.
- The assistant acts as you, with your role in that workspace. If your role changes, its access changes at once.

## Tools

| Tool | What it does | Access |
|---|---|---|
| `list_projects`, `get_project` | Your projects, with each one's brief, platforms and linked repository | Read |
| `list_flows`, `get_flow`, `find_screens` | The map: flows, screens and the arrows between them | Read |
| `get_screen`, `get_screen_image` | One screen: its source file, versions, comments and tasks, and its picture | Read |
| `list_comments` | What people pinned on the screens | Read |
| `list_tasks`, `get_task` | Tasks, their status, pull request and Before and After screenshots | Read |
| `get_dropoff` | Where users drop off: per screen, per arrow and per funnel (on plans with analytics) | Read |
| `get_brand_kit` | Colours, type, spacing, radii, logos and the design tokens from your code | Read |
| `add_comment`, `reply_to_comment` | A comment pinned on a screen, or a reply, as you | Write |
| `create_task` | A task for the coding agent or for a person of the team | Write |

Nothing is deleted or merged over MCP. Every write names you and the connection in the workspace's audit log.

The server is listed in the official MCP Registry as `app.redly/redly`.

Source of truth: <https://redly.app/docs/mcp>.
