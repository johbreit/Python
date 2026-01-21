import requests
import sys

# =========================
# KONFIGURATION
# =========================
BASE_URL = "https://your-domain.atlassian.net"
API_TOKEN = "YOUR_API_TOKEN"

TESTCASE_KEY = "TEST-123"      # z. B. TEST-123
CUSTOM_FIELD_ID = "cf_10042"   # z. B. cf_10042
VALUE = "hoch"                 # Typ beachten!

# =========================
# REQUEST
# =========================
url = f"{BASE_URL}/rest/zephyr-scale/latest/testcase/{TESTCASE_KEY}"

headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json"
}

payload = {
    "customFields": {
        CUSTOM_FIELD_ID: VALUE
    }
}

response = requests.put(url, headers=headers, json=payload)

# =========================
# AUSGABE
# =========================
print("HTTP Status:", response.status_code)

if response.status_code == 200:
    print("Custom Field erfolgreich gesetzt")
else:
    print("Fehler:")
    print(response.text)
    sys.exit(1)


Beispiele für andere Werte
Multi-Select
VALUE = ["Chrome", "Firefox"]

Number
VALUE = 5

Boolean
VALUE = True

User
VALUE = "accountId:5e8f123abc"

Custom Field löschen
VALUE = None

Optional: Ergebnis prüfen
check_url = f"{BASE_URL}/rest/zephyr-scale/latest/testcase/{TESTCASE_KEY}"
check = requests.get(check_url, headers=headers)
print(check.json()["customFields"])

