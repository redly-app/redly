# The Runner: the Mac app and the command line

The Runner is the part of Redly that runs on your machine. It takes queued tasks, starts your coding agent in a checkout of your repository, takes Before and After screenshots and reports back.

Your code and your AI plan never leave your machine for this: the Runner starts Claude Code or Codex locally and reads their usage.

## The Mac app

Download: <https://redly.app/download>. It holds the Runner, captures apps from a folder on your Mac, opens the iOS Simulator and connects Claude Code.

- **Tasks at once:** three by default, up to four (Settings, Runner).
- **What it can check:** web projects on any Mac; iOS with Xcode installed; Android with the Android SDK; Flutter with Flutter installed.
- **Sleep:** the Mac has to be on for tasks to leave the queue.

## A Mac for the team

A task runs on the Mac of the person who made it, never on a teammate's. For a team where some people are on Windows or in a browser, one person gives a Mac that stays on to the team (a Mac mini in the office): Settings, Integrations, Runner, **Give this Mac to the team**. It then takes everyone's tasks, on the Claude plan signed in on it, up to four at a time.

## The command line

The same Runner runs from a terminal on macOS or Linux.

| Command | What it does |
|---|---|
| `redly login` | Signs in through the browser and keeps a runner token for this machine |
| `redly login --token <token>` | Keeps a runner token made in Settings, API tokens (for CI or a machine without a browser) |
| `redly runner start` | Takes queued tasks until stopped. `--slots <n>` runs several at once, `--agents claude_code,codex,api` picks the agents, `--once` takes what is queued now and exits |
| `redly runner status` | This machine's Runner: online or not, what it runs, what it can do |
| `redly runner stop` | Gives running tasks back and stops |
| `redly report` | The morning report: what the night's runs did and what they cost |

## The morning report

Tasks can be queued with "Run tonight". In the morning there is one report: what was done, what failed, what it cost and which flows changed.

Source of truth: <https://redly.app/docs/runner>.
