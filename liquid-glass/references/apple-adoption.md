# Apple Liquid Glass — Adoption Checklist

Source: [Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass)

## Visual refresh

- Liquid Glass = optical glass + fluidity; functional layer for controls/navigation.
- Rebuild with **latest Xcode + SDKs**; run on latest OS releases to see system adoption.
- **Remove** custom backgrounds on: `NavigationStack`, `NavigationSplitView`, toolbars, tab bars, split views.
- Test: Light/Dark, Tinted icons, Reduce Transparency, Reduce Motion, Increase Contrast.

## App icons

- Layered design (foreground / middle / background).
- Simplified solid semi-transparent overlapping shapes.
- System applies reflection, refraction, shadow, blur — don't bake into PNG.
- Use **Icon Composer** (Xcode / Apple Design Resources).
- Center content; respect platform mask (rounded rect vs circle).

## Controls

- Standard controls morph on interaction (slider knob → glass, buttons → menus).
- Avoid hard-coded control metrics — use system controls for auto dimension updates.
- Judicious color on controls; prefer system semantic colors with light/dark/high-contrast variants.
- No crowding: don't layer multiple glass elements on each other.

## Navigation

- Tab bars and sidebars float with glass; content extends beneath.
- Prefer standard tab/sidebar APIs over fully custom chrome.

## Key APIs

| Layer | Glass on custom views | Buttons |
|-------|----------------------|---------|
| SwiftUI | `glassEffect(_:in:)` | `.buttonStyle(.glass)`, `.glassProminent` |
| UIKit | `UIGlassEffect` | `UIButton.Configuration.glass()` |
| AppKit | `NSGlassEffectView` | `NSButton.BezelStyle.glass` |

## Don't

- Overuse custom glass on every card/button.
- Fight scroll-edge legibility effects.
- Ignore accessibility settings in custom glass implementations.
