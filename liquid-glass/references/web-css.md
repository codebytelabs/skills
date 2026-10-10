# Web Liquid Glass — CSS/SVG Patterns

Progressive enhancement for marketing sites and PWAs. Not pixel-perfect vs native.

## Tier 1 — Baseline glassmorphism

```css
.glass-panel {
  background: oklch(1 0 0 / 0.12);
  border: 1px solid oklch(1 0 0 / 0.25);
  border-radius: 20px;
  backdrop-filter: blur(20px) saturate(1.4);
  -webkit-backdrop-filter: blur(20px) saturate(1.4);
  box-shadow:
    0 8px 32px oklch(0 0 0 / 0.12),
    inset 0 1px 0 oklch(1 0 0 / 0.35);
}

@supports not (backdrop-filter: blur(1px)) {
  .glass-panel {
    background: oklch(0.98 0 0 / 0.92);
    backdrop-filter: none;
  }
}
```

## Tier 2 — SVG displacement (Apple-like refraction)

```html
<svg aria-hidden="true" width="0" height="0" style="position:absolute">
  <filter id="liquid-glass" x="-20%" y="-20%" width="140%" height="140%">
    <feTurbulence type="fractalNoise" baseFrequency="0.008" numOctaves="2" seed="2" result="noise"/>
    <feDisplacementMap in="SourceGraphic" in2="noise" scale="6" xChannelSelector="R" yChannelSelector="G"/>
  </filter>
</svg>
```

```css
.glass-liquid {
  contain: strict;
  will-change: transform;
  isolation: isolate;
  border-radius: 24px;
  background: oklch(1 0 0 / 0.1);
  backdrop-filter: blur(16px) saturate(1.5);
  filter: url(#liquid-glass);
}

@media (prefers-reduced-motion: reduce) {
  .glass-liquid { filter: none; }
}
```

## Tier 3 — Specular highlight (optional)

Add `feSpecularLighting` after displacement for wet-edge highlights. Keep filter region small — full-viewport filters hurt INP.

## Performance

- Limit glass nodes to chrome (nav, modal, FAB) — not every list row.
- `contain: strict` on glass containers.
- Avoid animating `feDisplacementMap scale` on large areas during scroll.

## Inspiration

- [freefrontend.com/css-liquid-glass](https://freefrontend.com/css-liquid-glass/) — 15+ snippets
- [github.com/archisvaze/liquid-glass](https://github.com/archisvaze/liquid-glass) — iOS 26-style interactive demo
