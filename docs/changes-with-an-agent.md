# Changes with a coding agent

In Redly you change the product by pointing at it. This guide follows one change from a comment to a merged pull request.

## 1. Ask

Three ways to ask, all on the real screen:

- **A comment.** Circle a spot on a screen and write what should change. It becomes a task for the agent.
- **Tap-to-edit.** Tap an element and say the change, for example "make this button the accent colour". The agent gets only the file that drew that element and a crop of the screen.
- **The chat.** Describe the change in the project's chat. See [The project chat](chat.md).

You can answer the agent where you asked: a reply in the comment's thread, or on the task's card, is the agent's next message.

## 2. The agent works on your Mac

The Runner (in the Redly Mac app, or the `redly` command line tool) takes the task and starts your coding agent, Claude Code or Codex, in a checkout of your repository.

- The agent starts with the screen's picture, the file and line that draw it, the comment and the project's brand kit.
- It runs the project's own checks: type check, tests, build.
- Then the Runner captures the changed screens again.
- Tasks about one screen go in turn, each on top of the one before. Tasks about different screens run side by side (three at once by default, up to four).

## 3. Before and After

When the run ends, the screen shows **Before** and **After** side by side.

- The places that changed are framed for a moment as the result opens.
- The task's card says what the agent did in plain words, and what a second agent noticed when it reviewed the pictures.
- When the same element exists on other screens of the flow and was left as it was, the card says so and offers **Change them too**.

## 4. A working version, then one pull request

A finished change is in at once. Changes add up into a working version of your product on your Mac:

- The next task starts from all of them, so the pictures and the simulator show the sum.
- **Undo** takes one change back out; the others stay.
- A change that no longer fits on the others says so, and **Redo it** has the agent make it again on the files as they are now.
- **Make PR** sends them all to your repository as one pull request, when you decide. Your usual review and CI apply.

## What it costs

The agent runs on your own Claude plan or AI key, so your provider bills the work. Redly shows the cost of each run and one morning report: what was done, what failed, what it cost, which flows changed.

## Limits to know

- Agent tasks need a Runner of yours that is on. There is no hosted Runner yet.
- iOS changes need a Mac with Xcode; Android changes need the Android SDK; web changes need Node.
- A task runs on the Mac of the person who made it, never on a teammate's. A team can share one Mac that stays on.

Source of truth: <https://redly.app/docs/tap-to-edit> and <https://redly.app/docs/runner>.
