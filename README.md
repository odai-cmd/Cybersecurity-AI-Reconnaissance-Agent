# Cybersecurity AI Reconnaissance Agent

**A locally hosted AI-powered cybersecurity reconnaissance and security assessment tool built with Python, Ollama, and FastAPI.**

## Overview

The Cybersecurity AI Reconnaissance Agent is a Python-based security analysis application that combines local AI inference with automated Nmap scan analysis.

The application accepts Nmap scan results, identifies recognized open ports and services, maps potential security risks, and generates structured security assessment reports with assistance from a locally running AI model.

It also provides a browser-based dashboard built with FastAPI, allowing users to submit scan results and view the generated analysis.

## Key Features

- **Local AI Inference:** Runs an AI language model locally through Ollama.
- **Nmap Result Parsing:** Processes Nmap scan output.
- **Open Port Detection:** Identifies recognized open ports and associated services.
- **Security Risk Assessment:** Maps potential security concerns to detected services.
- **AI-Assisted Analysis:** Generates explanations of potential security risks.
- **Automated Reporting:** Produces structured cybersecurity assessment reports.
- **Web Dashboard:** Provides a browser-based interface using FastAPI.
- **Privacy-Focused Execution:** Processes AI analysis locally without relying on a cloud AI API.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Ollama | Local AI model execution |
| MiniCPM5 2B | Language model |
| FastAPI | Web application framework |
| Uvicorn | ASGI application server |
| Requests | Communication with the Ollama API |
| Nmap | Network reconnaissance and scanning |

## System Architecture

The application follows a modular processing workflow:

1. **Input:** The user provides Nmap scan results through the web dashboard.
2. **Reconnaissance Agent:** Parses the scan output and identifies recognized open services.
3. **Security Assessment:** Maps potential risks and remediation recommendations.
4. **AI Analysis:** Ollama processes the findings and generates supporting explanations.
5. **Report Generation:** The reporting component creates a structured security assessment.
6. **Dashboard:** FastAPI displays the generated report in the browser.

## Project Structure

```text
Cybersecurity_AI_Agent/
│
├── app.py                  # FastAPI web application
├── recon_agent.py          # Scan parsing and AI analysis
├── report.py               # Security report generation
├── test_ollama.py          # Ollama connectivity test
├── requirements.txt        # Python dependencies
├── .gitignore              # Git exclusion rules
├── README.md               # Project documentation
│
└── screenshots/
    ├── 01_ollama_setup.png
    ├── 02_local_ai_response.png
    ├── 03_python_environment.png
    ├── 04_web_dashboard.png
    ├── 05_security_analysis.png
    └── 06_uvicorn_server.png
```

## Installation and Setup

### Prerequisites

- Windows, Linux, or macOS
- Python 3
- Ollama
- Git
- Nmap

### 1. Install Ollama

Download and install Ollama:

https://ollama.com/

### 2. Download the AI Model

Open PowerShell or your terminal and run:

```powershell
ollama pull hf.co/openbmb/MiniCPM5-2B-GGUF:Q4_K_M
```

### 3. Clone the Repository

```powershell
git clone https://github.com/odai-cmd/Cybersecurity-AI-Reconnaissance-Agent.git
```

Navigate into the project directory:

```powershell
cd Cybersecurity-AI-Reconnaissance-Agent
```

### 4. Create a Virtual Environment

```powershell
python -m venv venv
```

Activate the environment:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```powershell
pip install -r requirements.txt
```

## Running the Application

Make sure Ollama is installed and running, with the required model available.

Start the FastAPI application:

```powershell
uvicorn app:app --host 127.0.0.1 --port 8000 --reload
```

Open your browser and navigate to:

**http://127.0.0.1:8000**

Paste authorized Nmap scan results into the dashboard and select **Analyze Scan** to generate the security assessment.

## Screenshots

### 1. Ollama Setup

![Ollama Setup](screenshots/01_ollama_setup.png)

### 2. Local AI Response

![Local AI Response](screenshots/02_local_ai_response.png)

### 3. Python Environment

![Python Environment](screenshots/03_python_environment.png)

### 4. Web Dashboard

![Web Dashboard](screenshots/04_web_dashboard.png)

### 5. Security Analysis

![Security Analysis](screenshots/05_security_analysis.png)

### 6. Uvicorn Server

![Uvicorn Server](screenshots/06_uvicorn_server.png)

## Assessment Limitations

- The application identifies recognized open ports and services from the supplied scan output.
- Open ports do not automatically indicate vulnerabilities.
- Risk descriptions represent potential security concerns, not confirmed security findings.
- The AI-generated explanations are supplementary and should be manually reviewed.
- Further authorized security testing is necessary to validate vulnerabilities.

## Learning Outcomes

Through this project, I gained practical experience in:

- Implementing local AI inference using Ollama.
- Integrating Python applications with local AI APIs.
- Parsing and analyzing Nmap scan results.
- Developing modular cybersecurity automation components.
- Building web applications using FastAPI.
- Generating structured security assessment reports.
- Applying AI-assisted analysis to cybersecurity workflows.

## Responsible Use

This project is developed for educational purposes and authorized cybersecurity assessments.

Only analyze systems and networks for which you have explicit permission. The tool is intended to support security analysis, not unauthorized access or exploitation.

## Author

**Odai Mohsen Wahib**

Cybersecurity Graduate | Aspiring Red Team Specialist

GitHub: [@odai-cmd](https://github.com/odai-cmd)

---

*Developed as part of my practical learning journey in cybersecurity automation and artificial intelligence.*
