import requests

url = "https://automated-email-sender-z51d.onrender.com/"

try:
    response = requests.get(url)
    print(f"Pinged successfully, status: {response.status_code}")
except Exception as e:
    print(f"Ping failed: {e}")
