---
name: liquid-glass
description: >-
  Apple Liquid Glass design — native SwiftUI/UIKit/AppKit adoption and web
  CSS/SVG approximations. Use for iOS 26+, macOS glass chrome, glassEffect,
  glass button styles, Icon Composer layers, or web liquid-glass UI. Triggers:
  liquid glass, glassmorphism, glass effect, WWDC glass, iOS 26 UI.
od.mode: design-system
od.category: design-systems
triggers: "liquid glass", "glass effect", "glassmorphism", "glassEffect", "iOS 26 design", "WWDC glass"
upstream: "https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass"
---

# Liquid Glass

Apple's dynamic material combining glass optics + fluidity. Functional layer for **controls and navigation** — not decoration on every surface.

**References in this skill:**
- `references/apple-adoption.md` — native checklist (from Apple HIG tech overview)
- `references/web-css.md` — CSS/SVG patterns (web fallback)
- `references/archisvaze-patterns.md` — interactive web demo patterns

---

## When to use

| Context | Approach |
|---------|----------|
| SwiftUI / UIKit / AppKit app | **Native system APIs** (preferred) |
| macOS / iOS chrome (bars, sheets, buttons) | System components + `.glass` styles |
| Marketing web / PWA mimicking Apple | CSS `backdrop-filter` + SVG displacement (progressive) |
| Custom control needing glass | Sparingly — one focal element max |

**Pair with:** `swiftui-design`, `apple-hig`, `design-router`

---

## Native rules (non-negotiable)

1. **Use system frameworks** — standard `NavigationStack`, `TabView`, toolbars, sheets adopt Liquid Glass on latest SDKs automatically when rebuilt with newest Xcode.
2. **Remove custom bar backgrounds** — custom backgrounds on split views, tab bars, toolbars fight system glass and scroll-edge effects. Let the system paint chrome.
3. **Prefer system button styles** — don't hand-roll glass on buttons:
   - SwiftUI: `.buttonStyle(.glass)`, `.glassProminent`, `.glass(_:)`
   - UIKit: `UIButton.Configuration.glass()`, `.prominentGlass()`, `.clearGlass()`
   - AppKit: `NSButton.BezelStyle.glass`
4. **Custom glass sparingly** — SwiftUI `glassEffect(_:in:)`, UIKit `UIGlassEffect`, AppKit `NSGlassEffectView` only on **important functional** elements.
5. **Scroll edge effect** — content under bars must stay legible; use `safeAreaBar` / `UIScrollEdgeElementContainerInteraction` for custom bars.
6. **Concentric shapes** — use `ConcentricRectangle`, `cornerConfiguration` so controls nest visually with hardware curvature.
7. **Accessibility** — test Reduce Transparency, Reduce Motion, Increased Contrast; system components adapt automatically.
8. **App icons** — layered foreground/middle/background; use **Icon Composer**; don't bake blur/mask into assets.

### SwiftUI quick patterns

```swift
// System glass button (preferred)
Button("Continue") { }
    .buttonStyle(.glassProminent)

// Custom view — use sparingly
Text("Preview")
    .padding()
    .glassEffect(.regular, in: .rect(cornerRadius: 16))

// Navigation — no custom toolbar background
NavigationStack {
    ContentView()
        .toolbar { ToolbarItem(placement: .primaryAction) { ... } }
}
```

### UIKit quick patterns

```swift
var config = UIButton.Configuration.filled()
config = .glass()
config = .prominentGlass()
button.configuration = config
```

---

## Web implementation (approximation)

Native Liquid Glass is **not** available on the web. Approximate with progressive enhancement:

1. **Baseline:** `backdrop-filter: blur()` + semi-transparent `oklch()` fill + subtle border.
2. **Enhanced:** inline SVG filter (`feTurbulence` + `feDisplacementMap` + `feSpecularLighting`) referenced via `backdrop-filter: url(#filter)` or `filter`.
3. **Fallback:** `@supports not (backdrop-filter: blur(1px))` → solid surface + shadow.

See `references/web-css.md` for copy-paste snippets.

### Web guardrails

- `contain: strict` + `will-change: transform` on glass nodes (GPU layers).
- Respect `prefers-reduced-motion` — disable displacement animations.
- Text on glass: `isolation: isolate`, sufficient contrast, avoid animating displacement under body text.
- Firefox: displacement may not apply — blur-only fallback.
- Don't stack multiple glass panels — matches Apple's "no crowding" rule.

---

## Design review checklist

- [ ] Bars/toolbars use system chrome (no custom `.background` on nav)
- [ ] ≤1 custom glass focal element per screen
- [ ] Tested Reduce Transparency / Increased Contrast
- [ ] Icon uses layers + Icon Composer (native apps)
- [ ] Web: fallback without SVG filters
- [ ] Web: INP acceptable (no huge full-screen filters)

---

## Sources

- [Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass) (Apple)
- [Applying Liquid Glass to custom views](https://developer.apple.com/documentation/SwiftUI/Applying-Liquid-Glass-to-custom-views) (SwiftUI)
- [CSS Liquid Glass examples](https://freefrontend.com/css-liquid-glass/) (web patterns)
- [archisvaze/liquid-glass](https://github.com/archisvaze/liquid-glass) (interactive web demo)
