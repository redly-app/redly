# The project chat

Every project in Redly has a chat. The agent behind it is Claude Code running on your own Mac, on your own Claude plan, with your product in front of it: the map of screens, the comments, the tasks and the code.

## What to ask

- **A question about the product.** "What is on the checkout screen?", "Where does the back button on Payment go?", "Why did task #12 fail?"
- **A change.** "Make the Continue button the same on every step of onboarding." The chat starts the task and comes back with Before and After.
- **A change from a design.** Paste a Figma frame's link. The agent reads the frame, says how it differs from the screen your app shows, and changes the code.
- **A new flow or a new product.** Describe it. For a new product the agent first draws three concepts as pictures; you choose one and say what to build next.
- **The day's work.** "Start the day" reads what is open and plans it; "End the day" says what was done.

On a screen's page the chat knows which screen you are on, and it knows the comments by the numbers their pins show: "on comment 2, do the same on the other screens" works.

## What it can do, with your permission

The chat asks before it writes anything outside the conversation. You allow once, or always for that kind of action.

- Start, answer, stop and accept tasks.
- Read comments and reply to them in your name.
- Open, update and merge pull requests by your team's rules.
- Read and create Linear issues; read and post in Slack; read Customer.io emails.
- Open the app in the simulator or the site in a browser on your Mac.

## One chat, many tickets

A conversation can hold many tasks at once. Each has its own card in the chat with its status, pictures and buttons, and the chat goes on while they run.

## Where it runs

On your Mac, through the Redly Mac app. The chat needs a Mac of yours online to answer; reading the conversation works in any browser.

Related: [Changes with a coding agent](changes-with-an-agent.md), [Connect your AI](connect-your-ai.md). Background: <https://redly.app/blog/figma-link-to-code>.
