---
name: typescript-best-practices
description: Enforces strict TypeScript patterns including type safety, generics, discriminated unions, utility types, and strict compiler options for robust code.
---

## TypeScript Best Practices

### Compiler Configuration
Enable strict mode in `tsconfig.json`:
```json
{
  "compilerOptions": {
    "strict": true,
    "noImplicitAny": true,
    "strictNullChecks": true,
    "strictFunctionTypes": true,
    "noUncheckedIndexedAccess": true,
    "exactOptionalPropertyTypes": true,
    "noImplicitReturns": true,
    "noFallthroughCasesInSwitch": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true
  }
}
```

### Type Definitions
- Prefer `interface` for object shapes that may be extended.
- Prefer `type` for unions, tuples, mapped types, and utility types.
- Export types that are part of the public API.
- Avoid `any` — use `unknown` when the type is truly not known, then narrow.

### Function Types
- Use explicit return types for public functions — they serve as documentation.
- Prefer arrow functions for callbacks to preserve lexical `this`.
- Use function overloads when parameters determine different return types.

### Generics
- Use generics for reusable utilities, not as a substitute for proper typing.
- Constrain generics with `extends` to ensure they have required properties.
- Name generics descriptively: `TItem`, `TKey`, not just `T`.

```typescript
function groupBy<TItem, TKey extends string | number>(
  items: TItem[],
  keyFn: (item: TItem) => TKey
): Record<TKey, TItem[]> {
  // implementation
}
```

### Discriminated Unions
- Use discriminated unions for state machines and API responses.
- Always include a `kind` or `type` discriminator.

```typescript
type Result<T> =
  | { success: true; data: T }
  | { success: false; error: string };
```

### Null Safety
- Use optional chaining (`?.`) and nullish coalescing (`??`).
- Avoid non-null assertions (`!`) — handle the null case explicitly.
- Use `Map` or `Set` instead of object dictionaries when keys are dynamic.

### Enums
- Prefer string literal unions over numeric enums for serializable values.
- Use `const` objects with `as const` for enum-like behavior without TS enums.

```typescript
const Status = {
  Idle: 'idle',
  Loading: 'loading',
  Success: 'success',
  Error: 'error',
} as const;
type Status = (typeof Status)[keyof typeof Status];
```

### Type Guards
- Write custom type guards for runtime validation:

```typescript
function isStringArray(value: unknown): value is string[] {
  return Array.isArray(value) && value.every((v) => typeof v === 'string');
}
```

### Utility Types
- Leverage built-in utilities: `Partial`, `Required`, `Pick`, `Omit`, `Record`, `ReturnType`, `Parameters`.
- Create custom utilities for repeated patterns.

```typescript
type Nullable<T> = T | null;
type AsyncResult<T> = Promise<{ data: T } | { error: Error }>;
```

### Module Organization
- Use absolute imports with path aliases (`@/components`, `@/utils`).
- Re-export public API from an `index.ts` in each module.
- Keep `.d.ts` files alongside implementations or in a `types/` folder.

### Anti-Patterns
- Do not use `as` type assertions to silence errors — fix the underlying type.
- Do not create massive interfaces with 20+ properties — compose smaller ones.
- Do not use `Function` or `Object` as types — be specific.
- Do not ignore TypeScript errors with `@ts-ignore` or `@ts-expect-error` without a comment explaining why.
