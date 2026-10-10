# archisvaze/liquid-glass — Web Demo Notes

Repo: [github.com/archisvaze/liquid-glass](https://github.com/archisvaze/liquid-glass)

Interactive **iOS 26-style** liquid glass for the web. Use for:

- Prototyping glass chrome before native implementation
- Marketing pages that echo Apple aesthetic
- Understanding displacement + blur layering

## Integration pattern

1. Clone or study the repo's filter + layer stack.
2. Port the minimal filter SVG + CSS variables into your component.
3. Wire mouse/touch tracking only on hero chrome — not global.
4. Gate behind `@supports` and `prefers-reduced-motion`.

## When NOT to port

- Production SaaS data tables (legibility risk)
- Forms with dense text on glass backgrounds
- Low-end Android browsers without backdrop-filter

For shipping Apple apps, always prefer native `glassEffect` / system bars over this web port.
