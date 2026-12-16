---
description: Scan codebase, git repo, Docker image, or IaC config for CVEs, secrets, and misconfigurations using Aqua Security Trivy.
---

# /trivy — Trivy Security & Vulnerability Scan

Read and follow `~/skills/trivy-security-scan/SKILL.md`.

## Quick Execution
1. Announce `[Skill: trivy-security-scan]`.
2. Run `trivy fs --scanners vuln,secret,misconfig --severity HIGH,CRITICAL <target>` (or `trivy image` / `trivy repo` depending on target).
3. Summarize actionable findings by severity with exact package upgrade / secret removal / IaC fixes, apply fixes if requested, and re-scan to verify exit `0`.
