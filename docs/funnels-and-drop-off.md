# Funnels and drop-off: find where users leave and fix it

Most analytics tools show a funnel as a chart, far from the screens it is about. Redly shows the numbers on the screens themselves, next to the comments and the tasks, and can turn a finding into a change in the code.

## What you see

- **On every arrow of the map:** how many people go on from one screen to the next.
- **On every screen:** how many people reach it, and how many leave there.
- **Funnels.** Pick screens on the map in the order people go through them: sign-up, onboarding, checkout, a sales funnel on a website. Each step shows its share of the step before and how many were lost, and the step that loses the most people is marked.
- **Insights and trends:** how the numbers move over time.
- **For a website:** with Google Search Console connected, how the site is found in Google: clicks, impressions and the queries behind them.

## Where the numbers come from

| Source | What Redly reads | Setup |
|---|---|---|
| PostHog | Screen views and events. One PostHog project per Redly project | Settings, Integrations, PostHog |
| Firebase Analytics | Screen views from the GA4 Data API or the BigQuery export, once a day; the last 30 days at the start | A read-only key of your Google project |
| Google Search Console | Clicks, impressions and queries of a website | Connect your Google account |

Your app needs no new code. Screen names that match a screen's name or capture key place themselves on the map; you map the rest once.

## From a number to a fix

1. Open the funnel and find the step marked as losing the most people.
2. Open that screen. Its comments, its tasks and its versions are on the same page, so you can see what changed there and when.
3. Redly proposes one change for each place where people leave. One press gives it to the coding agent as a task.
4. The agent changes the code on your Mac and comes back with Before and After. See [Changes with a coding agent](changes-with-an-agent.md).
5. After the release, the same arrow shows whether more people go on.

## Ask your own assistant

The MCP tool `get_dropoff` gives the same numbers to Claude, Cursor or Codex: per screen, per arrow and per funnel. "Which step of checkout loses the most people, and which file draws it?" is one question. See [The MCP server](mcp.md).

## Plans

| Plan | Analytics |
|---|---|
| Free | A preview: 7 days, 1 funnel |
| Solo | Views and comments per screen, 30 days |
| Team, with a Product seat | Funnels, the conversion map, insights and trends (Builder seats get a preview) |

Related: [PostHog, Firebase and Search Console](integrations/analytics.md).
