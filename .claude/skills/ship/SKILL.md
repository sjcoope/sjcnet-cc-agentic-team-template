---
name: ship
description: Build, verify, and deploy the project. Delegates to the ops agent and the deployment-agent to run the app, validate CI, containerize, and execute a safe deploy with health checks and rollback. Use after the review gate passes and the change is committed.
---

# Ship — build, verify, deploy

The deployment path, owned by Ops.

## Steps
1. **Build & run.** Delegate to the **ops** agent. Use `/run` to launch the app and `/verify` to confirm the change behaves correctly in the real app, not just in tests.
2. **CI green.** Ensure `.github/workflows/` runs build + test + lint + security on the change and is passing.
3. **Package.** Containerize or bundle as the target requires (Dockerfile, artifact, store build).
4. **Deploy.** Lean on the `deployment-agent` for the rollout: validate pre-deploy requirements, prefer progressive/zero-downtime rollout, attach health checks, and confirm an instant rollback path. Abort and roll back if error rates exceed thresholds.
5. **Report** the deployed version, where it landed, and how to roll back.

## Rules
- Secrets come from the platform's secret store, never from committed config.
- Stay language/target-agnostic — detect the toolchain and deploy target rather than assuming one.
- This skill writes only Ops-owned paths; application changes are out of scope here.
