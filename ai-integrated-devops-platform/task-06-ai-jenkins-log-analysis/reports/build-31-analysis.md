# AI-Based Jenkins Log Analysis Report

Generated: 2026-12-07 10:57:41.341105
Source log: logs\build-31.log

## Summary
- Total log lines: 696
- Failure messages: 2
- Failure categories: 1
- Average error similarity: 0.11

## Failure Analysis

### Docker Authentication Failure
- Recurrences: 2
- Possible root cause: Docker Hub rejected the supplied credentials or repository permissions.
- Recommended corrective action: Verify Jenkins dockerhub-creds username and access token. Ensure Read & Write permission.
- Example messages:
  - `[2026-12-05T12:37:49.909Z] Error response from daemon: Get "https://registry-1.docker.io/v2/": unauthorized: incorrect username or password`
  - `[2026-12-05T12:37:52.853Z] failed commit on ref "manifest-sha256:d4d447b12ce1622631324384a2e21d09f3db4eb7eb828539fee51421f2f043d0": server message: insufficient_scope: authorization failed`

## Similarity Analysis
TF-IDF and cosine similarity compare Jenkins error messages.

## Important Note
Root causes and corrective actions are automated suggestions. Validate them against Jenkins console output and application evidence.