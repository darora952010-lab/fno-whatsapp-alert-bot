import os
import requests

def send_whatsapp_alert(message):
    token = os.getenv("WHATSAPP_TOKEN")
    phone_id = os.getenv("PHONE_NUMBER_ID")
    recipient = os.getenv("RECIPIENT_NUMBER")
    api_version = os.getenv("WHATSAPP_API_VERSION")

    url = f"https://graph.facebook.com/{api_version}/{phone_id}/messages"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    payload = {
        "messaging_product": "whatsapp",
        "to": recipient,
        "type": "text",
        "text": {"body": message}
    }

    response = requests.post(
        url, headers=headers, json=payload, timeout=20
    )

    print(response.status_code, response.text)
    response.raise_for_status()


if __name__ == "__main__":
    send_whatsapp_alert(
        "🚀 FNO BREAKOUT BOT CONNECTED SUCCESSFULLY!"
    )
