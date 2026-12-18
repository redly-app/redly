# The map of screens

The map is every real screen of your product, captured from its code, laid out as flows with arrows for how people move between them. It answers "which screens exist, which version is live, and where does this flow really go".

## How screens are captured, per stack

| Stack | How the screens are made | Status |
|---|---|---|
| Web: Next.js, Vite with React Router or TanStack Router, SvelteKit, Nuxt, Astro, single-page apps | Build, start, open every route in a headless browser | Available |
| A live website | Opened by its address; every page is added | Available |
| Storybook (any framework) | Build Storybook and open every story | Available |
| iOS, SwiftUI | Previews and UI-test recipes on a fixed simulator, then a walk of the running app | Early access |
| Android, Jetpack Compose | Screenshot tests of every preview on the JVM, no emulator | Early access |
| Flutter | Golden tests, then a walk of the running app on a simulator | Early access |
| React Native | Golden tests | Later |

Captures run on a Runner of yours (the Mac app or the command line tool) or in your own CI through a GitHub Action. Nothing is added to the app: no SDK.

## What is on the map

- **Flows.** Screens grouped the way people go through them: sign-up, onboarding, checkout, settings.
- **Versions.** A push to the main branch adds new versions of the screens it changed. A pull request adds preview versions next to the current ones.
- **Source.** Each capture records which file drew each element. That is how a change asked on a screen reaches the right file without a search.
- **Comments and tasks**, pinned on the exact spot they are about.
- **Numbers**, when analytics is connected: how many people reach each screen and where they leave. See [Funnels and drop-off](funnels-and-drop-off.md).

## Screens behind a sign-in

The walk of a running app can sign in with test accounts you add in the Mac app. They stay in your Mac's Keychain.

## Keeping the map current

- With the GitHub App: every push and pull request captures in your CI.
- With the Mac app: Capture again takes the screens from the folder on your Mac. A new TestFlight build can be followed automatically.
- After an agent's change: the screens it touched are captured again as part of the change.

## Why not screenshots or a design file

A folder of screenshots is right on the day it is made. A design file is right until the first release that skipped it. A map made from the code is right after every build.

Source of truth: <https://redly.app/docs/capture>.
