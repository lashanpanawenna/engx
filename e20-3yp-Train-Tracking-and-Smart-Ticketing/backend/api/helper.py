from .models import Card, Passenger, Transaction

import requests

# You can later make this dynamic per station if ESP32s have different IPs
ESP32_IP = "192.168.8.106"  # replace with your ESP32 Serial Monitor IP
ESP32_URL = f"http://{ESP32_IP}/command"

def push_to_esp32(payload):
    try:
        response = requests.post(ESP32_URL, json=payload, timeout=5)
        print("ESP32 response:", response.text)
        return True
    except requests.exceptions.RequestException as e:
        print("Failed to send to ESP32:", e)
        return False
