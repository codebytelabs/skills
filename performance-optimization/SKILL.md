---
name: performance-optimization
description: Provides patterns and practices for profiling, caching, lazy loading, bundle analysis, database query optimization, and frontend rendering performance.
---

## Performance Optimization Guide

### Frontend Performance

#### Initial Load
- Target < 3s Time to Interactive on 4G.
- Keep initial JS bundle < 200KB gzipped.
- Use `next/dynamic` or React.lazy for code splitting.
- Preload critical assets with `<link rel="preload">`.
- Use `<link rel="modulepreload">` for JS entry points.

#### Rendering
- Minimize main-thread work — offload to Web Workers where possible.
- Use `will-change` sparingly and remove after animation completes.
- Debounce / throttle scroll, resize, and input event handlers.
- Avoid layout thrashing — batch DOM reads and writes.

#### Images & Media
- Use modern formats: WebP, AVIF with JPEG fallbacks.
- Serve responsive images with `srcset` and `sizes`.
- Lazy-load below-the-fold images with `loading="lazy"`.
- Use a CDN for all static assets.

#### Caching Strategies
- Use Service Workers for app-shell caching (PWA).
- Set aggressive cache headers for static assets (`immutable`).
- Use SWR or TanStack Query for server state with stale-while-revalidate.
- Memoize expensive computations with `useMemo` and `React.memo`.

### Backend Performance

#### Database
- Add indexes for all query patterns identified in slow-query logs.
- Use connection pooling (PgBouncer, SQLAlchemy pool).
- Cache hot queries in Redis / Memcached with TTL.
- Use read replicas for analytical / reporting queries.

#### API Design
- Use pagination for all list endpoints (cursor-based preferred).
- Implement request debouncing / deduplication.
- Use JSON over verbose formats; compress responses with gzip / brotli.
- Rate-limit expensive endpoints to prevent abuse.

#### Async Processing
- Move heavy work to background jobs (Bull, Celery, Sidekiq).
- Use webhooks instead of polling when possible.
- Batch operations to reduce round-trips.

### Network Optimization
- Enable HTTP/2 or HTTP/3 on the server.
- Use connection keep-alive for API calls.
- Minimize CORS preflight by keeping requests simple.
- Use a CDN with edge caching for global latency reduction.

### Profiling & Measurement
- Use Lighthouse CI in the pipeline.
- Profile React with React DevTools Profiler.
- Profile Node.js with `--prof` or clinic.js.
- Profile Python with `cProfile` or py-spy.
- Set up RUM (Real User Monitoring) with tools like Sentry or Datadog.

### Bundle Analysis
- Run `webpack-bundle-analyzer` or `@next/bundle-analyzer` monthly.
- Identify and eliminate duplicate dependencies.
- Replace heavy libraries with lighter alternatives when possible.
- Tree-shake unused code — ensure ESM imports.

### Anti-Patterns
- Do not optimize prematurely — measure first.
- Do not add caching until you understand invalidation needs.
- Do not use `useMemo` for cheap calculations — it adds overhead.
- Do not ignore mobile performance — test on real devices.
