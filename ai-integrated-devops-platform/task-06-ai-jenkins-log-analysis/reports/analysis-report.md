# AI-Based Jenkins Log Analysis Report

Generated: 2026-12-07 11:03:58.373341
Source log: logs\sample-jenkins-build.log

## Summary
- Total log lines: 6
- Failure messages: 6
- Failure categories: 3
- Average error similarity: 0.24

## Failure Analysis

### Maven Test Failure
- Recurrences: 2
- Possible root cause: One or more automated application tests are failing.
- Recommended corrective action: Run mvn clean test, inspect failed tests and fix application code or test configuration.
- Example messages:
  - `[ERROR] Maven test failed: Tests run: 5, Failures: 2`
  - `[ERROR] Maven test failed: Tests run: 5, Failures: 2`

### Docker Authentication Failure
- Recurrences: 2
- Possible root cause: Docker Hub rejected the supplied credentials or repository permissions.
- Recommended corrective action: Verify Jenkins dockerhub-creds username and access token. Ensure Read & Write permission.
- Example messages:
  - `[ERROR] Docker push failed: unauthorized: incorrect username or password`
  - `[ERROR] Docker push failed: unauthorized: incorrect username or password`

### Kubernetes Deployment Failure
- Recurrences: 2
- Possible root cause: Kubernetes deployment did not become healthy within the expected time.
- Recommended corrective action: Check kubectl describe deployment, pod status, pod logs, image availability and health probes.
- Example messages:
  - `[ERROR] Kubernetes rollout failed: deployment exceeded its progress deadline`
  - `[ERROR] Kubernetes rollout failed: deployment exceeded its progress deadline`

## Similarity Analysis
TF-IDF and cosine similarity compare Jenkins error messages.
- Similarity 1.00: `[ERROR] Maven test failed: Tests run: 5, Failures: 2` <-> `[ERROR] Maven test failed: Tests run: 5, Failures: 2`
- Similarity 1.00: `[ERROR] Docker push failed: unauthorized: incorrect username or password` <-> `[ERROR] Docker push failed: unauthorized: incorrect username or password`
- Similarity 1.00: `[ERROR] Kubernetes rollout failed: deployment exceeded its progress deadline` <-> `[ERROR] Kubernetes rollout failed: deployment exceeded its progress deadline`

## Important Note
Root causes and corrective actions are automated suggestions. Validate them against Jenkins console output and application evidence.