
import argparse
import re
from pathlib import Path
from collections import Counter
from datetime import datetime

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


FAILURE_PATTERNS = {
    "Maven Test Failure": {
        "pattern": r"maven.*test|tests run:.*failures:",
        "cause": "One or more automated application tests are failing.",
        "action": "Run mvn clean test, inspect failed tests and fix application code or test configuration."
    },

    "Docker Authentication Failure": {
        "pattern": r"docker.*(push|pull)|unauthorized|authentication required|insufficient_scope",
        "cause": "Docker Hub rejected the supplied credentials or repository permissions.",
        "action": "Verify Jenkins dockerhub-creds username and access token. Ensure Read & Write permission."
    },

    "Kubernetes Deployment Rollback": {
        "pattern": r"new deployment failed|previous working version has been restored|automatic rollback",
        "cause": "The new Kubernetes deployment failed its rollout or health check, triggering a rollback to the previous working version.",
        "action": "Verify the restored deployment using kubectl rollout status and kubectl get pods. Inspect kubectl describe deployment and pod logs to identify why the new version failed."
    },

    "Kubernetes Deployment Failure": {
        "pattern": r"kubernetes|rollout|progress deadline|imagepullbackoff|crashloopbackoff|timed out waiting for the condition",
        "cause": "Kubernetes deployment did not become healthy within the expected time.",
        "action": "Check kubectl describe deployment, pod status, pod logs, image availability and health probes."
    },

    "Build Compilation Failure": {
        "pattern": r"compilation error|compilation failure|cannot find symbol",
        "cause": "Application compilation failed because of source code or dependency issues.",
        "action": "Inspect compiler errors and verify Java version, Maven configuration and dependencies."
    },

    "Network Failure": {
        "pattern": r"connection refused|connection timed out|network is unreachable",
        "cause": "A required service or network endpoint could not be reached.",
        "action": "Check service availability, host, port, firewall rules and network connectivity."
    }
}


def classify_error(line):
    for category, details in FAILURE_PATTERNS.items():
        if re.search(details["pattern"], line, re.IGNORECASE):
            return category, details

    return "Unknown Failure", {
        "cause": "The error does not match a known failure pattern.",
        "action": "Inspect the complete Jenkins console output and investigate the failing stage."
    }


def analyze_log(log_path, report_path):
    path = Path(log_path)

    if not path.exists():
        raise FileNotFoundError(f"Log file not found: {path}")

    lines = path.read_text(
        encoding="utf-8-sig",
        errors="replace"
    ).splitlines()

    errors = [
        line.strip()
        for line in lines
        if (
            re.search(
                r"\b(error|failed|failure|exception|fatal)\b",
                line,
                re.IGNORECASE
            )
            and not re.search(
                r"\bfailed\s*=\s*0\b",
                line,
                re.IGNORECASE
            )
            and not re.search(
                r"^\s*(\[Pipeline\]\s*error|Finished:\s*FAILURE)\s*$",
                line,
                re.IGNORECASE
            )
        )
    ]

    if not errors:
        print("No failure messages found.")
        return

    categorized = {}

    for line in errors:
        category, details = classify_error(line)
        categorized.setdefault(category, []).append((line, details))

    counts = Counter({
        category: len(items)
        for category, items in categorized.items()
    })

    # Machine Learning: TF-IDF and cosine similarity
    if len(errors) > 1:
        vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),
            stop_words="english"
        )

        matrix = vectorizer.fit_transform(errors)
        similarity = cosine_similarity(matrix)

        average_similarity = (
            similarity.sum() - len(errors)
        ) / (len(errors) * (len(errors) - 1))
    else:
        similarity = None
        average_similarity = 0.0

    report = [
        "# AI-Based Jenkins Log Analysis Report",
        "",
        f"Generated: {datetime.now()}",
        f"Source log: {path}",
        "",
        "## Summary",
        f"- Total log lines: {len(lines)}",
        f"- Failure messages: {len(errors)}",
        f"- Failure categories: {len(counts)}",
        f"- Average error similarity: {average_similarity:.2f}",
        "",
        "## Failure Analysis"
    ]

    for category, count in counts.most_common():
        details = categorized[category][0][1]

        report.extend([
            "",
            f"### {category}",
            f"- Recurrences: {count}",
            f"- Possible root cause: {details['cause']}",
            f"- Recommended corrective action: {details['action']}",
            "- Example messages:"
        ])

        for line, _ in categorized[category][:3]:
            report.append(f"  - `{line}`")

    report.extend([
        "",
        "## Similarity Analysis",
        "TF-IDF and cosine similarity compare Jenkins error messages."
    ])

    if similarity is not None:
        for i in range(len(errors)):
            for j in range(i + 1, len(errors)):
                score = similarity[i, j]

                if score >= 0.20:
                    report.append(
                        f"- Similarity {score:.2f}: "
                        f"`{errors[i]}` <-> `{errors[j]}`"
                    )

    report.extend([
        "",
        "## Important Note",
        "Root causes and corrective actions are automated suggestions. "
        "Validate them against Jenkins console output and application evidence."
    ])

    output = Path(report_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(report), encoding="utf-8")

    print("\nAI LOG ANALYSIS SUMMARY")
    print("-----------------------")
    print(f"Total failures: {len(errors)}")

    for category, count in counts.most_common():
        print(f"{category}: {count}")

    print(f"\nAverage similarity: {average_similarity:.2f}")
    print(f"Report generated: {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="AI-based Jenkins log analyzer"
    )

    parser.add_argument("--log", required=True, help="Path to Jenkins log file")
    parser.add_argument("--report", required=True, help="Path to output Markdown report")

    args = parser.parse_args()

    analyze_log(args.log, args.report)
