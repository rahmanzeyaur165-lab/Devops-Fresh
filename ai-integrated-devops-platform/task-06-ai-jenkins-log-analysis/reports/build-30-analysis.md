# AI-Based Jenkins Log Analysis Report

Generated: 2026-12-07 10:57:13.780499
Source log: logs\build-30.log

## Summary
- Total log lines: 707
- Failure messages: 5
- Failure categories: 3
- Average error similarity: 0.13

## Failure Analysis

### Docker Authentication Failure
- Recurrences: 2
- Possible root cause: Docker Hub rejected the supplied credentials or repository permissions.
- Recommended corrective action: Verify Jenkins dockerhub-creds username and access token. Ensure Read & Write permission.
- Example messages:
  - `[2026-12-05T12:19:12.724Z] Error response from daemon: Get "https://registry-1.docker.io/v2/": unauthorized: incorrect username or password`
  - `[2026-12-05T12:19:15.152Z] failed commit on ref "manifest-sha256:d4d447b12ce1622631324384a2e21d09f3db4eb7eb828539fee51421f2f043d0": server message: insufficient_scope: authorization failed`

### Kubernetes Deployment Rollback
- Recurrences: 2
- Possible root cause: The new Kubernetes deployment failed its rollout or health check, triggering a rollback to the previous working version.
- Recommended corrective action: Verify the restored deployment using kubectl rollout status and kubectl get pods. Inspect kubectl describe deployment and pod logs to identify why the new version failed.
- Example messages:
  - `[2026-12-05T12:21:23.792Z] NEW DEPLOYMENT FAILED!`
  - `ERROR: New deployment failed. Previous working version has been restored.`

### Kubernetes Deployment Failure
- Recurrences: 1
- Possible root cause: Kubernetes deployment did not become healthy within the expected time.
- Recommended corrective action: Check kubectl describe deployment, pod status, pod logs, image availability and health probes.
- Example messages:
  - `[2026-12-05T12:21:23.742Z] error: timed out waiting for the condition`

## Similarity Analysis
TF-IDF and cosine similarity compare Jenkins error messages.
- Similarity 0.35: `[2026-12-05T12:21:23.742Z] error: timed out waiting for the condition` <-> `[2026-12-05T12:21:23.792Z] NEW DEPLOYMENT FAILED!`
- Similarity 0.27: `[2026-12-05T12:21:23.792Z] NEW DEPLOYMENT FAILED!` <-> `ERROR: New deployment failed. Previous working version has been restored.`

## Important Note
Root causes and corrective actions are automated suggestions. Validate them against Jenkins console output and application evidence.