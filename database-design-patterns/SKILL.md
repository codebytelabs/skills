---
name: database-design-patterns
description: Guides relational and NoSQL database schema design, indexing strategies, query optimization, normalization, and migration best practices.
---

## Database Design Patterns

### Schema Design Principles
- Start with the data access patterns, not the entities.
- Design for the queries you will actually run, not the theoretical ideal.
- Prefer simplicity — avoid over-normalization for read-heavy workloads.
- Use consistent naming: snake_case for tables/columns, plural for tables (`users`, `orders`).

### Normalization
- **1NF**: Atomic values, no repeating groups.
- **2NF**: Remove partial dependencies (relevant for composite keys).
- **3NF**: Remove transitive dependencies — every column depends only on the key.
- Denormalize selectively for read performance, document the trade-off.

### Primary Keys
- Use auto-incrementing integers or UUIDs.
- Prefer UUIDs for distributed systems and security (no guessable IDs).
- Always define primary keys — never rely on hidden row IDs for relationships.

### Foreign Keys & Constraints
- Use foreign keys for referential integrity unless performance demands otherwise.
- Define `ON DELETE` behavior explicitly: `CASCADE`, `SET NULL`, or `RESTRICT`.
- Avoid circular foreign key dependencies.

### Indexing Strategy
- Index all foreign key columns automatically.
- Index columns used in `WHERE`, `JOIN`, `ORDER BY`, and `GROUP BY`.
- Use composite indexes for multi-column queries — order matters (equality first, range last).
- Add partial indexes for filtered queries on large tables.
- Monitor query plans with `EXPLAIN ANALYZE` before and after adding indexes.

### Common Patterns

#### Soft Deletes
```sql
ALTER TABLE users ADD COLUMN deleted_at TIMESTAMP NULL DEFAULT NULL;
-- Queries must always include: WHERE deleted_at IS NULL
```

#### Multi-Tenancy
- **Row-level**: `tenant_id` column on every table. Simple, flexible.
- **Schema-level**: Separate schema per tenant. Better isolation.
- **Database-level**: Separate DB per tenant. Maximum isolation, highest cost.

#### Audit Logging
- Use triggers or application-side event sourcing.
- Store `created_at`, `updated_at`, `created_by`, `updated_by` on every table.

#### Enum Handling
- Prefer lookup tables over database enums for flexibility.
- If using enums, document them and plan for migration strategy.

### Query Optimization
- Select only needed columns — avoid `SELECT *`.
- Use pagination with keyset (cursor) pagination for large datasets.
- Batch inserts instead of one-by-one.
- Avoid N+1 queries — use JOINs or eager loading.
- Use `EXISTS` over `IN` for subqueries when checking membership.

### Migrations
- Every schema change must be a versioned migration.
- Migrations must be backward-compatible during deploy (add column → deploy → start using → remove old).
- Never modify a migration that has already run in production.
- Test migrations against a copy of production data.

### NoSQL Guidelines
- Use document stores (MongoDB, Firestore) when schema is fluid and access patterns are document-centric.
- Denormalize intentionally — embed when read-together, reference when updated independently.
- Use compound keys for range queries in DynamoDB / Cassandra.
- Design for partition key cardinality — avoid hot partitions.

### Security
- Use least-privilege DB users per service.
- Rotate credentials regularly.
- Encrypt sensitive columns at rest (PII, SSN, credit cards).
- Parameterize all queries — never concatenate SQL strings.
