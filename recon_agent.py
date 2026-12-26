
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "hf.co/openbmb/MiniCPM5-2B-GGUF:Q4_K_M"

SECURITY_CHECKS = {
    22: {
        "service": "SSH",
        "risk": "Weak authentication or unrestricted remote access.",
        "action": "Use SSH keys and restrict access to trusted IPs."
    },
    80: {
        "service": "HTTP",
        "risk": "Unencrypted traffic may expose transmitted data.",
        "action": "Redirect HTTP traffic to HTTPS."
    },
    443: {
        "service": "HTTPS",
        "risk": "Weak TLS configuration or expired certificates.",
        "action": "Maintain valid certificates and secure TLS settings."
    },
    3306: {
        "service": "MySQL",
        "risk": "Unauthorized access to an exposed database.",
        "action": "Restrict database access to trusted hosts."
    }
}


def parse_scan(scan):
    findings = []

    for line in scan.strip().splitlines():
        parts = line.split()

        if len(parts) < 3:
            continue

        port_state = parts[0].split("/")

        if len(port_state) != 2:
            continue

        if parts[1] != "open":
            continue

        try:
            port = int(port_state[0])
        except ValueError:
            continue

        if port in SECURITY_CHECKS:
            findings.append({
                "port": port,
                **SECURITY_CHECKS[port]
            })

    return findings


def analyze_with_ai(findings):
    prompt = (
    "Analyze these cybersecurity findings in simple English. "
    "Write no more than 120 words. "
    "Explain that open ports are confirmed observations, "
    "but vulnerabilities are not confirmed. "
    "Give a brief explanation of each service. "
    "Do not repeat the full report:\n"
    + str(findings)
)
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False,
                "think": False,
                "options": {"temperature": 0, "num_predict": 350}
            },
            timeout=240
        )

        response.raise_for_status()
        return response.json().get("response", "No AI analysis.")

    except requests.exceptions.RequestException as error:
        return f"AI analysis unavailable: {error}"


if __name__ == "__main__":

    sample_scan = """
    PORT     STATE SERVICE
    22/tcp   open  ssh
    80/tcp   open  http
    443/tcp  open  https
    3306/tcp open  mysql
    """

    findings = parse_scan(sample_scan)

    print("\nCYBERSECURITY RECONNAISSANCE AGENT")
    print("=" * 45)

    print("\nSTRUCTURED SECURITY FINDINGS")

    for item in findings:
        print(f"\n{item['service']} (Port {item['port']})")
        print("Risk:", item["risk"])
        print("Action:", item["action"])

    print("\nAI ANALYSIS")
    print("=" * 45)
    print(analyze_with_ai(findings))
