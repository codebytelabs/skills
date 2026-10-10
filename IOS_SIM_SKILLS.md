# iOS Simulator Skills

> Agent-driven Apple Simulator testing via [EvanBacon/serve-sim](https://github.com/EvanBacon/serve-sim).  
> **Auto:** `ios-sim-auto.mdc` + `auto-skill-dispatch.mdc` (`alwaysApply`) on iOS work — no `/serve-sim` required.

| When | Skill / Command |
|------|-----------------|
| Any iOS/SwiftUI/Expo-iOS build or UI fix | `ios-sim-auto` (auto) → `serve-sim` |
| Explicit sim drive / stream | `/serve-sim` or `/ios-sim` |
| Camera / gestures / AX details | `serve-sim` references |
| Design only (no runtime) | `swiftui-design` + `apple-hig` (+ `liquid-glass`) |

Opt out: say `skip sim` / `no simulator`.
