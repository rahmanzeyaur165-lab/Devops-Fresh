

\# AI-Based Jenkins Log Analysis



\## Project Overview



This project implements an AI-assisted Jenkins log analysis system for identifying recurring build failures, suggesting possible root causes, and recommending corrective actions.



It uses Python, Regular Expressions, TF-IDF Vectorization, and Cosine Similarity to analyze Jenkins console logs and generate Markdown reports.



\## Objectives



\- Analyze Jenkins build console logs.

\- Identify recurring failures.

\- Classify common DevOps errors.

\- Determine possible root causes.

\- Recommend corrective actions.

\- Compare error messages using machine learning.

\- Generate readable Markdown reports.



\## Technology Stack



| Technology | Purpose |

|---|---|

| Python 3.13 | Main programming language |

| Scikit-learn | Machine learning and text similarity |

| TF-IDF | Convert error messages into numerical vectors |

| Cosine Similarity | Compare error messages |

| Regular Expressions | Detect and classify failures |

| PowerShell | Local execution environment |

| Jenkins | CI/CD build log source |



\## Project Structure



```text

task-06-ai-jenkins-log-analysis/

│

├── logs/

│   ├── sample-jenkins-build.log

│   ├── build-30.log

│   └── build-31.log

│

├── reports/

│   ├── analysis-report.md

│   ├── build-30-analysis.md

│   └── build-31-analysis.md

│

├── src/

│   └── log\_analyzer.py

│

├── requirements.txt

└── README.md

```



\## Failure Categories



The analyzer currently supports:



1\. Maven Test Failure

2\. Docker Authentication Failure

3\. Kubernetes Deployment Rollback

4\. Kubernetes Deployment Failure

5\. Build Compilation Failure

6\. Network Failure

7\. Unknown Failure



For every detected category, the system provides:

\- Possible root cause

\- Recommended corrective action

\- Example error messages

\- Number of recurrences



\## Machine Learning Approach



\### TF-IDF



TF-IDF converts text error messages into numerical vectors based on their term importance.



\### Cosine Similarity



Cosine Similarity compares error messages and identifies how similar they are.



This helps identify repeated or related Jenkins failures.



\## Installation



\### 1. Create a virtual environment



```powershell

python -m venv .venv

```



\### 2. Activate the environment



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



\### 3. Install dependencies



```powershell

pip install -r requirements.txt

```



\## Usage



Run the analyzer against a Jenkins console log:



```powershell

python .\\src\\log\_analyzer.py --log .\\logs\\sample-jenkins-build.log --report .\\reports\\analysis-report.md

```



Analyze Build #30:



```powershell

python .\\src\\log\_analyzer.py --log .\\logs\\build-30.log --report .\\reports\\build-30-analysis.md

```



Analyze Build #31:



```powershell

python .\\src\\log\_analyzer.py --log .\\logs\\build-31.log --report .\\reports\\build-31-analysis.md

```



\## Validation Results



\### Jenkins Build #30



Build #30 was used to validate a deliberately failed Kubernetes deployment and its rollback behavior.



Detected messages:



| Category | Count |

|---|---:|

| Docker Authentication Failure | 2 |

| Kubernetes Deployment Rollback | 2 |

| Kubernetes Deployment Failure | 1 |

| Total | 5 |



The analyzer identified the deployment failure and rollback messages.



\### Jenkins Build #31



Build #31 completed successfully.



The analyzer detected two historical Docker authentication error messages from earlier retries. These messages did not indicate that the final Jenkins build had failed.



Jenkins Build #31 successfully deployed the application.



\## Reports



Generated reports are stored in the `reports/` directory in Markdown format.



Reports include:

\- Build log summary

\- Failure categories

\- Recurrence counts

\- Possible root causes

\- Recommended corrective actions

\- Similarity analysis



\## Current Limitations



\- Jenkins console logs are currently downloaded manually.

\- Analysis is currently started manually through the Python CLI.

\- Root causes are rule-based suggestions, not guaranteed diagnoses.

\- Historical error messages may appear in successful builds.

\- TF-IDF and cosine similarity measure text similarity; they do not independently prove a shared root cause.



\## Future Improvements



\- Integrate automatic log collection with Jenkins.

\- Run log analysis automatically after every build.

\- Publish analysis reports as Jenkins build artifacts.

\- Add more failure patterns.

\- Introduce historical failure tracking and trend analysis.

\- Improve recommendations using verified build outcomes.



\## Conclusion



This project demonstrates an AI-assisted DevOps log analysis workflow that identifies common Jenkins failures, highlights recurring messages, suggests possible root causes, and generates actionable reports.



It helps DevOps engineers investigate pipeline failures more efficiently.
