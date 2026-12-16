---
name: trivy-security-scan
description: >-
  Comprehensive vulnerability (CVE), secret, IaC misconfiguration, SBOM, and
  license scanner using Aqua Security Trivy (`trivy` CLI). Scans local
  codebases (`trivy fs`), remote git repos (`trivy repo`), container images
  (`trivy image`), and Kubernetes manifests (`trivy config`). Use when asked
  to "scan for CVEs", "check dependencies for vulnerabilities", "scan secrets",
  "audit Dockerfile/Terraform/K8s config", "generate SBOM", or `/trivy`.
argument-hint: "[fs | repo | image | config | sbom] [target]"
od:
  mode: utility
  category: security
---

# `/trivy` — Trivy Vulnerability, Secret & IaC Scanner

Uses the local `trivy` binary (`brew install trivy`) to catch CVEs in OS/app dependencies, hardcoded secrets, and IaC misconfigurations before deploying or shipping.

## Commands

```bash
# 1. Codebase scan (dependencies + secrets + IaC misconfigs, HIGH/CRITICAL only)
trivy fs --scanners vuln,secret,misconfig --severity HIGH,CRITICAL --exit-code 1 .

# 2. Machine-readable JSON for agent triage
trivy fs --scanners vuln,secret,misconfig --format json --output /tmp/trivy.json .

# 3. Remote Git repository scan (before cloning/installing untrusted skills or repos)
trivy repo --scanners vuln,secret --severity HIGH,CRITICAL <git-url>

# 4. Container image scan (Dockerfile / Cloud Run / RunPod worker images)
trivy image --severity HIGH,CRITICAL <image:tag>

# 5. Generate CycloneDX SBOM
trivy fs --format cyclonedx --output sbom.cdx.json .
```

## Pairing with `security-scan` & `verification-loop`
- `security-scan` (AgentShield) audits **agent/MCP/hooks/permissions configs** (`~/.claude`, `mcp_config.json`, rules).
- `trivy-security-scan` audits **application code, lockfiles, Dockerfiles, Terraform/K8s IaC, secrets, and container images**.
- Fix findings at the root (upgrade patched lockfile versions, move secrets to env/vaults, tighten IaC), then re-run until `HIGH,CRITICAL` exits `0`.
