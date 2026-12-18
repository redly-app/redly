# Redly with PostHog, Firebase Analytics and Google Search Console

Redly reads the analytics you already have and puts the numbers on your screens. Your app needs no new code.

## PostHog

- Screen views and events from PostHog show where people drop off on your map.
- One PostHog project per Redly project.
- Connect it in Settings, Integrations, PostHog.

## Firebase Analytics

- Screen views are read once a day from the GA4 Data API or the BigQuery export. The last 30 days come in at the start.
- The key you give is read-only, and your Google project keeps its data.
- Screen names that match a screen's name or capture key place themselves on the map; you map the rest once.

## Google Search Console

- For a website: how it is found in Google. Clicks, impressions and the queries behind them, in Insights.
- Connect your Google account in Settings, Integrations.

## What you do with the numbers

See [Funnels and drop-off](../funnels-and-drop-off.md): every arrow shows how many people go on, a funnel marks the step that loses the most, and Redly proposes a change for each place where people leave.

Source of truth: <https://redly.app/with/firebase>.
