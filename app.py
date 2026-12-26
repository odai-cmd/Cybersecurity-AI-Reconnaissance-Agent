
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from recon_agent import parse_scan, analyze_with_ai
from report import generate_report

app = FastAPI(title="Cybersecurity AI Reconnaissance Agent")


class ScanRequest(BaseModel):
    scan: str


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
    <head>
        <title>Cybersecurity AI Agent</title>
    </head>
    <body style="font-family:Arial; max-width:850px; margin:40px auto;">
        <h1>Cybersecurity Reconnaissance Agent</h1>
        <p>Paste your authorized Nmap scan results below.</p>

        <form id="scanForm">
            <textarea id="scan" rows="12"
            style="width:100%;"
            placeholder="Paste Nmap results here..."></textarea>
            <br><br>
            <button type="submit">Analyze Scan</button>
        </form>

        <h2>Analysis Results</h2>
        <pre id="results"
        style="white-space:pre-wrap; background:#eee; padding:15px;"></pre>

        <script>
        document.getElementById("scanForm").onsubmit = async (e) => {
            e.preventDefault();

            const scan = document.getElementById("scan").value;
            const results = document.getElementById("results");

            results.textContent = "Analyzing...";

            const response = await fetch("/analyze", {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({scan})
            });

            const data = await response.json();
            results.textContent = data.report;
        };
        </script>
    </body>
    </html>
    """


@app.post("/analyze")
def analyze(request: ScanRequest):
    findings = parse_scan(request.scan)

    ai_analysis = ""

    if findings:
        ai_analysis = analyze_with_ai(findings)

    report = generate_report(findings, ai_analysis)

    return {"report": report}