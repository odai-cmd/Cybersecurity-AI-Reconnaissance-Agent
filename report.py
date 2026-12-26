
from datetime import datetime


def generate_report(findings, ai_analysis=""):
    report = []

    report.append("CYBERSECURITY ASSESSMENT REPORT")
    report.append("=" * 45)

    report.append(
        f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )

    report.append("\n1. SCAN SUMMARY")
    report.append("-" * 30)
    report.append(f"Recognized open services: {len(findings)}")

    report.append("\n2. DETECTED SERVICES")
    report.append("-" * 30)

    if not findings:
        report.append("No recognized open services detected.")

    for item in findings:
        report.append(
            f"\nService: {item['service']}"
            f"\nPort: {item['port']}"
            f"\nPotential Risk: {item['risk']}"
            f"\nRecommended Action: {item['action']}"
        )

    report.append("\n3. ASSESSMENT LIMITATIONS")
    report.append("-" * 30)
    report.append(
        "An open port confirms that a service was detected as open "
        "in the supplied scan. It does not independently confirm "
        "a vulnerability or successful exploitation."
    )

    report.append("\n4. AI ANALYSIS")
    report.append("-" * 30)
    report.append(ai_analysis or "AI analysis was not available.")

    report.append("\n5. CONCLUSION")
    report.append("-" * 30)
    report.append(
        "Further authorized security testing is required to validate "
        "the potential risks identified in this assessment."
    )

    return "\n".join(report)
