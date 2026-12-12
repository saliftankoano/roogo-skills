---
name: roogo-mobile
description: >-
  Selectors and quirks for driving the Roogo mobile app in a simulator or on a
  device during development (Expo Tools overlay, tab bar covering rows, Hôtel
  tile async check, .env.local values, currency input dropping digits). Use
  before automating, testing or recording the Roogo app. Not for building app
  features.
---

- The floating Expo Tools button overlays the home Profile button. Disable Tools button in Expo’s menu before tapping Profile or recording.
- The profile sign-out row can be under the floating tab bar even when the UI tree calls it visible. Force an upward swipe first; scroll-to-fully-visible alone does not account for the overlay.
- The French property tile is `Hôtel`, not `Hôtels`. Hotel selection does an asynchronous backend check: wait for the `/ nuit` suffix or an eligibility alert before continuing.
- Expo virtual environment values may come from `.env.local` despite the process environment override. Check the served bundle’s virtual env value; point EXPO_PUBLIC_API_URL at the local web server and restart/reload when needed.
- The formatted currency input may drop digits under very fast automated typing. Enter digits in separate actions with short delays, then assert the visible amount.
- QA identities and Keychain credential references live in the Roogo vault’s Hotel QA accounts and test access note. Keep login outside product recordings.
