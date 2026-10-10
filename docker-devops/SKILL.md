---
name: docker-devops
description: Guides Docker containerization, multi-stage builds, Docker Compose orchestration, CI/CD integration, and DevOps best practices for development and production.
---

## Docker & DevOps Best Practices

### Dockerfile Principles
- Use official base images from Docker Hub or distroless images from Google.
- Pin image versions to specific tags, never `latest` in production.
- Use multi-stage builds to minimize final image size.
- Run containers as non-root user (`USER app`).
- Copy only necessary files — use `.dockerignore` aggressively.

### Multi-Stage Build Example
```dockerfile
# Build stage
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

# Production stage
FROM node:20-alpine
WORKDIR /app
COPY --from=builder /app/dist ./dist
COPY --from=builder /app/node_modules ./node_modules
COPY package.json ./
USER node
EXPOSE 3000
CMD ["node", "dist/main.js"]
```

### Docker Compose
- Use `docker-compose.yml` for local development and integration tests.
- Define health checks for all services.
- Use environment files (`.env`) for configuration, not hardcoded values.
- Mount source code as volumes in dev; copy in production.
- Use `depends_on` with `condition: service_healthy` for startup order.

### Image Security
- Scan images with Trivy, Snyk, or Clair in CI.
- Use minimal base images (Alpine, distroless, Chainguard).
- Remove package managers and shells from production images when possible.
- Sign images with Docker Content Trust or Cosign.

### Container Runtime
- Set resource limits (`--memory`, `--cpus`) to prevent runaway containers.
- Use read-only root filesystems (`--read-only`) where possible.
- Drop unnecessary capabilities (`--cap-drop=ALL`).
- Use dedicated networks; avoid default bridge network for multi-service apps.

### CI/CD Integration
- Build and tag images with git SHA in CI.
- Push to a registry only after tests pass.
- Use layer caching (`cache-from`, `cache-to` with BuildKit).
- Run integration tests in ephemeral Compose stacks in CI.

### Orchestration (Kubernetes / Docker Swarm)
- Define deployments with liveness and readiness probes.
- Use ConfigMaps and Secrets for configuration, never env vars in manifests.
- Set HorizontalPodAutoscaler for traffic-based scaling.
- Use rolling updates with `maxSurge` and `maxUnavailable`.

### Logging & Monitoring
- Log to stdout/stderr — let the container runtime handle collection.
- Use structured logging (JSON) for machine parsing.
- Export metrics in Prometheus format on a `/metrics` endpoint.
- Set up alerting for high restart counts, memory usage, and error rates.

### Anti-Patterns
- Do not run multiple processes in one container (use a process manager or separate containers).
- Do not store data inside containers — use volumes or external storage.
- Do not expose unused ports.
- Do not bake secrets into images.
