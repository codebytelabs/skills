---
name: ios-sim-auto
description: >-
  Auto-orchestrate Apple Simulator testing via serve-sim whenever the user is
  building, fixing, or verifying an iOS/iPad/watchOS/Expo-iOS app. Use even when
  the user does not mention simulator testing. Triggers on SwiftUI, Xcode,
  UIKit, Expo iOS, React Native iOS, simctl, TestFlight prep.
od.mode: utility
od.category: development
triggers: iOS app, SwiftUI, Xcode, simulator, Expo iOS, React Native iOS, UIKit, watchOS, iPadOS
---

# iOS Simulator Auto-Testing

Policy wrapper around upstream [`serve-sim`](../serve-sim/SKILL.md).  
**User preference:** do simulator verification yourself — do **not** ask the user to tap/boot/screenshot unless blocked.

Announce: `[Skill: ios-sim-auto → serve-sim]`

## When this activates (no explicit ask needed)

Any of:

- Editing/building `.swift` / Xcode / SwiftUI / UIKit / SwiftData
- Expo / React Native with iOS target
- “build the screen”, “fix the bug”, “does it work”, UI polish on Apple platforms
- Workspace looks like an iOS app (`*.xcodeproj`, `*.xcworkspace`, `ios/`, Expo `app.json` ios block)

Skip when: Android-only, pure web, docs-only, or user says `skip sim` / `no simulator`.

## Mandatory loop (after a meaningful UI/code change)

1. **Read** `~/skills/serve-sim/SKILL.md` (and refs as needed).
2. **Prereqs:** run `~/skills/serve-sim/scripts/check-prereqs.sh` once per session if not done.
3. **Boot:** if no booted device → `xcrun simctl list devices available` → boot a sensible iPhone (prefer already-created) → open Simulator if needed. Do not wait for the user.
4. **Install/launch** the app under test (`xcodebuild` / `simctl install` / `simctl launch` / Expo). Prefer existing project scripts.
5. **Stream:** `npx serve-sim --detach -q` → capture `url` / `streamUrl`. Surface URL once. Prefer browser MCP / Cursor browser on that URL when visual check helps.
6. **Drive:** AX tree (`GET …/ax` or skill refs) → `serve-sim tap` (not `gesture` for taps) → type/buttons as needed. Use `-q` for JSON.
7. **Verify** the change (happy path + one failure path if cheap). Report what you saw/did.
8. **Cleanup:** `npx serve-sim --kill` when done with the testing pass (unless user wants stream left up).

## Do not

- Ask the user to “open Simulator and tap …” if you can do it.
- Guess tap coords when AX lookup fails — say target not found, then try another strategy.
- Leave orphan helpers on ports 3100/3200 across unrelated tasks.
- Use this for Android (`adb`) or real devices (`devicectl`) — out of scope.

## Pair with

| Concern | Skill |
|---------|--------|
| SwiftUI / HIG / Liquid Glass UI design | `swiftui-design`, `apple-hig`, `liquid-glass` |
| Design routing | `design-router` |
| Low-level CLI details | `serve-sim` |
