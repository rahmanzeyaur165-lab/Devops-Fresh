# AI-Based Jenkins Log Analysis

## Project Overview

This project implements an AI-based Jenkins log analysis system that automatically analyzes Jenkins build logs, identifies recurring failures, categorizes errors, suggests possible root causes, and recommends corrective actions.

The system is integrated into the Jenkins CI/CD pipeline of the Smart Incident Management Platform.

After a Jenkins build completes, the pipeline retrieves its console log, runs the Python-based AI analyzer, generates a Markdown report, and archives the report as a Jenkins build artifact.

## Objectives

- Automatically analyze Jenkins build logs.
- Identify and categorize recurring failures.
- Detect similar error messages using machine learning.
- Suggest possible root causes.
- Recommend corrective actions.
- Generate readable Markdown reports.
- Integrate automated analysis into the Jenkins CI/CD pipeline.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Log analysis |
| scikit-learn | Machine learning and similarity analysis |
| TF-IDF | Convert error messages into numerical features |
| Cosine Similarity | Compare error messages |
| Jenkins | CI/CD automation |
| Docker | Container image creation |
| Kubernetes | Application deployment |
| Git and GitHub | Source code management |
| Markdown | Analysis reports |

## Project Structure

```text
task-06-ai-jenkins-log-analysis/
│
├── src/
│   └── log_analyzer.py
│
├── logs/
│   └── sample-jenkins-build.log
│
├── reports/
│   ├── analysis-report.md
│   ├── build-30-analysis.md
│   ├── build-31-analysis.md
│   └── build-32-analysis.md
│
├── .gitignore
├── requirements.txt
└── README.md
```

Note: The `.venv` directory and downloaded Jenkins build logs are excluded from Git using `.gitignore`.

## Supported Failure Categories

The analyzer identifies the following failure categories:

1. Maven Test Failure
2. Docker Authentication Failure
3. Kubernetes Deployment Rollback
4. Kubernetes Deployment Failure
5. Build Compilation Failure
6. Network Failure
7. Unknown Failure

## How AI Log Analysis Works

### 1. Log Collection

The system retrieves Jenkins console output through the Jenkins REST endpoint.

### 2. Failure Detection

Python regular expressions identify error and failure messages in the logs.

### 3. Failure Categorization

Detected errors are grouped into predefined failure categories.

### 4. Similarity Analysis

The system uses TF-IDF vectorization and cosine similarity to compare error messages and identify similar patterns.

### 5. Root Cause Analysis

For recognized failure categories, the analyzer provides possible root causes and recommended corrective actions.

### 6. Report Generation

The analyzer generates a Markdown report containing:

- Total log lines
- Failure message count
- Failure categories
- Recurrence counts
- Possible root causes
- Recommended corrective actions
- Example error messages
- Similarity analysis

## Installation

### Prerequisites

- Python 3
- pip
- Jenkins
- Git

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Analyzer

### Analyze Sample Jenkins Log

```bash
python src/log_analyzer.py --log logs/sample-jenkins-build.log --report reports/analysis-report.md
```

### Analyze Build #30

```bash
python src/log_analyzer.py --log logs/build-30.log --report reports/build-30-analysis.md
```

### Analyze Build #31

```bash
python src/log_analyzer.py --log logs/build-31.log --report reports/build-31-analysis.md
```

The Jenkins integration automatically generates reports for new builds.

## Jenkins CI/CD Integration

The AI analyzer is integrated into the `Incident-Management-CI-CD` Jenkins pipeline.

After the main pipeline completes:

1. Jenkins switches to the WSL Ubuntu agent.
2. The pipeline retrieves the current build's console log.
3. Jenkins authenticates using the `jenkins-api-token` credential.
4. The Python analyzer processes the downloaded log.
5. A build-specific Markdown report is generated.
6. Jenkins archives the report as a build artifact.

### Jenkins Configuration

The integration uses:

- Jenkins credential ID: `jenkins-api-token`
- Docker Hub credential ID: `dockerhub-creds`
- WSL agent label: `wsl-ubuntu`
- Python virtual environment: `~/ai-log-analyzer-venv`

Credentials and access tokens are stored securely in Jenkins and are not included in the source code.

## Validation Results

### Local Sample Log Analysis

The sample log was successfully analyzed.

- Total failures detected: 6
- Maven Test Failure: 2
- Docker Authentication Failure: 2
- Kubernetes Deployment Failure: 2
- Average similarity: 0.24

### Build #30 Analysis

Build #30 included a deployment failure and automatic Kubernetes rollback.

- Total failures detected: 5
- Docker Authentication Failure: 2
- Kubernetes Deployment Rollback: 2
- Kubernetes Deployment Failure: 1
- Average similarity: 0.13

The report identified deployment rollback and Docker authentication errors.

### Build #31 Analysis

- Total failures detected: 2
- Docker Authentication Failure: 2
- Average similarity: 0.11

The pipeline completed successfully despite the detected authentication retry errors.

### Build #32 — Jenkins AI Integration Validation

The AI log analysis integration was successfully tested through the `Incident-Management-CI-CD` Jenkins pipeline.

| Validation Item | Result |
|---|---|
| Jenkins Build | #32 |
| Pipeline Status | SUCCESS |
| Console Log Retrieval | Successful |
| Total Log Lines | 729 |
| Failure Messages Detected | 2 |
| Failure Category | Docker Authentication Failure |
| Average Error Similarity | 0.11 |
| Markdown Report Generation | Successful |
| Artifact Archiving | Successful |

**Detected Docker errors:**

- `unauthorized: incorrect username or password`
- `insufficient_scope: authorization failed`

**Possible root cause:**

Docker Hub rejected the supplied credentials or the repository permissions were insufficient.

**Recommended corrective action:**

Verify the Jenkins `dockerhub-creds` username and access token. Ensure that the token has Read & Write permissions for the Docker Hub repository.

**Generated report:**

`reports/build-32-analysis.md`

The report was successfully archived in Jenkins Build #32.

## Limitations

- Root-cause analysis currently uses predefined failure patterns.
- Similarity analysis compares error messages but does not independently prove their root causes.
- Unknown errors are categorized as Unknown Failure.
- Recommendations must be validated against the actual Jenkins console output and application evidence.

## Future Improvements

- Integrate a Large Language Model (LLM) for deeper root-cause analysis.
- Add more failure categories and patterns.
- Maintain historical failure trends.
- Generate automated notifications for critical failures.
- Improve recommendations using historical build data.

## Final Outcome

The project successfully demonstrates AI-assisted Jenkins log analysis integrated into a real CI/CD pipeline.

The system can retrieve Jenkins logs, detect and categorize failures, compare error messages, suggest possible root causes, recommend corrective actions, generate Markdown reports, and archive those reports in Jenkins.

**Task 6: AI-Based Jenkins Log Analysis — Implemented and successfully validated with Jenkins Build #32.**

---

*Note: Automated root causes and corrective actions are suggestions. They should be verified against the actual build logs and system evidence.*