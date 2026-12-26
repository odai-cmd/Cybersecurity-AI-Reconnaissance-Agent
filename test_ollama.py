
import requests

url = "http://localhost:11434/api/generate"

payload = {
    "model": "hf.co/openbmb/MiniCPM5-2B-GGUF:Q4_K_M",
    "prompt": "Explain what Nmap does in cybersecurity. Use only 3 sentences.",
    "stream": False
}

try:
    response = requests.post(url, json=payload, timeout=180)
    response.raise_for_status()

    result = response.json()
    print("\nAI RESPONSE:\n")
    print(result["response"])

except requests.exceptions.RequestException as error:
    print("Connection error:", error)
