---
name: framer-motion
description: Best practices and guidelines for using Framer Motion to create smooth, performant animations in React applications.
---

## Framer Motion Best Practices

### Core Concepts
- Use `motion` components (e.g., `motion.div`, `motion.span`) to wrap elements that need animation.
- Define animations using the `animate`, `initial`, and `exit` props.
- Use `variants` to orchestrate complex, multi-stage animations and coordinate child animations.
- Always wrap components that can be removed from the DOM with `<AnimatePresence>` to enable exit animations.

### Performance Optimization
- Prefer animating transforms (`x`, `y`, `scale`, `rotate`) and `opacity`, as these are hardware-accelerated.
- Avoid animating layout properties like `width`, `height`, `top`, `left`, etc. as they trigger browser reflows. If needed, use the `layout` prop for smooth FLIP animations.
- Use `useReducedMotion()` to respect user accessibility settings and disable/simplify animations when preferred.
- Consider lazy loading features (like `LazyMotion`) for large applications to reduce the initial bundle size.

### Layout Animations
- Use the `layout` prop on motion components to smoothly animate between different CSS layouts.
- Use `layoutId` to animate a component seamlessly between different parts of the DOM (e.g., a shared element transition).

### Gestures and Interactions
- Utilize `whileHover`, `whileTap`, `whileDrag`, and `whileFocus` for simple interaction animations.
- Use `drag` constraints and elastic effects to create natural, physical-feeling interactions.

### Advanced Hooks
- Use `useAnimation` (or `useAnimate` in newer versions) for imperative animation control when declarative props aren't enough.
- Use `useScroll` and `useTransform` to create scroll-linked animations and parallax effects without jank.
- Utilize `useSpring` and `useMotionValue` for fine-grained control over animated values.

### Anti-Patterns
- Do not overuse animations; keep them purposeful and subtle to avoid overwhelming the user.
- Do not animate properties that cause layout thrashing unless absolutely necessary.
- Avoid deeply nesting `AnimatePresence` unless required for complex orchestration.
