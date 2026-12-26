\# Cybersecurity AI Reconnaissance Agent



\## Overview



The Cybersecurity AI Reconnaissance Agent is a locally hosted AI-powered security analysis project developed using Python, Ollama, and FastAPI.



The system accepts Nmap scan results, identifies recognized open services, maps potential security risks, and generates a structured cybersecurity assessment report with assistance from a locally running AI model.



\## Features



\- Local AI inference using Ollama.

\- Nmap scan result parsing.

\- Automatic identification of recognized open ports.

\- Security risk mapping and remediation recommendations.

\- AI-assisted security explanations.

\- Automated cybersecurity report generation.

\- Local browser-based dashboard using FastAPI.



\## Technologies Used



| Technology | Purpose |

|---|---|

| Python | Core development |

| Ollama | Local AI model execution |

| MiniCPM5 2B | Language model |

| FastAPI | Web application |

| Uvicorn | Local application server |

| Requests | Ollama API communication |



\## System Architecture



1\. \*\*Input:\*\* User provides Nmap scan results.

2\. \*\*Reconnaissance Agent:\*\* Parses scan data and identifies recognized open services.

3\. \*\*AI Analysis:\*\* Ollama analyzes the identified services and provides explanations.

4\. \*\*Report Agent:\*\* Generates a structured security assessment.

5\. \*\*Dashboard:\*\* Displays the results through a local web interface.



\## Project Structure



```text

Cybersecurity\_AI\_Agent/

│

├── app.py

├── recon\_agent.py

├── report.py

├── test\_ollama.py

├── requirements.txt

├── screenshots/

│   ├── 01\_ollama\_setup.png

│   ├── 02\_local\_ai\_response.png

│   ├── 03\_python\_environment.png

│   ├── 04\_web\_dashboard.png

│   ├── 05\_security\_analysis.png

│   └── 06\_uvicorn\_server.png

│

└── venv/

```



\## Installation



\### 1. Install Ollama



Download Ollama from https://ollama.com/



\### 2. Download the AI model



```powershell

ollama pull hf.co/openbmb/MiniCPM5-2B-GGUF:Q4\_K\_M

```



\### 3. Create a Python virtual environment



```powershell

python -m venv venv

```



Activate it:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### 4. Install dependencies



```powershell

pip install -r requirements.txt

```



\## Running the Project



Start Ollama and run:



```powershell

uvicorn app:app --host 127.0.0.1 --port 8000 --reload

```



Open the dashboard:



http://127.0.0.1:8000



Paste authorized Nmap scan results and click \*\*Analyze Scan\*\*.



\## Screenshots



\### 1. Ollama Setup

!\[Ollama Setup](screenshots/01\_ollama\_setup.png)



\### 2. Local AI Response

!\[Local AI Response](screenshots/02\_local\_ai\_response.png)



\### 3. Python Environment

!\[Python Environment](screenshots/03\_python\_environment.png)



\### 4. Web Dashboard

!\[Web Dashboard](screenshots/04\_web\_dashboard.png)



\### 5. Security Analysis

!\[Security Analysis](screenshots/05\_security\_analysis.png)



\### 6. Uvicorn Server

!\[Uvicorn Server](screenshots/06\_uvicorn\_server.png)



\## Assessment Limitations



Open ports indicate detected network services, not confirmed vulnerabilities. Further authorized testing is required to validate potential security issues.



\## Learning Outcomes



\- Implemented local AI inference using Ollama.

\- Integrated Python with a local AI API.

\- Developed a multi-component cybersecurity analysis workflow.

\- Built a browser-based application using FastAPI.

\- Generated automated security assessment reports.



\## Responsible Use



This project is intended for educational purposes and authorized security assessments. Only analyze systems for which permission has been granted.



\## Author



Odai Mohsen Wahib

