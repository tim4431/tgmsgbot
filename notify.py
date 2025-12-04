import os
import sys
import argparse
import requests

def send_notification():
    # Initialize argument parser to handle the -s flag
    parser = argparse.ArgumentParser(description='Send a Telegram notification.')
    parser.add_argument('-s', '--message', required=True, help='The message string to send')

    # Parse arguments
    args = parser.parse_args()

    # Get credentials from Environment Variables
    # We use env vars so we don't hardcode secrets into the image
    bot_token = os.environ.get('BOT_TOKEN')
    chat_id = os.environ.get('CHAT_ID')

    if not bot_token or not chat_id:
        print("Error: BOT_TOKEN and CHAT_ID environment variables are required.")
        sys.exit(1)

    # Telegram API URL
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

    payload = {
        "chat_id": chat_id,
        "text": args.message,
        "parse_mode": "Markdown" # Optional: allows bold/italic text
    }

    try:
        response = requests.post(url, data=payload, timeout=10)
        response.raise_for_status()
        print(f"✅ Notification sent: '{args.message}'")
    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to send notification: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Server response: {e.response.text}")
        sys.exit(1)

if __name__ == "__main__":
    send_notification()