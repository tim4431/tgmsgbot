import os
import sys
import argparse
import requests


def send_notification():
    # 1. 修改：将 required 设为 False
    parser = argparse.ArgumentParser(description="Send a Telegram notification.")
    parser.add_argument(
        "-s", "--message", required=False, help="The message string to send"
    )

    args = parser.parse_args()

    # 2. 修改：逻辑优先级：命令行参数 > 环境变量
    # 这样既兼容你以前的脚本，又支持新的环境变量方式
    msg_content = args.message or os.environ.get("MESSAGE")

    # 获取凭据
    bot_token = os.environ.get("BOT_TOKEN")
    chat_id = os.environ.get("CHAT_ID")

    if not bot_token or not chat_id:
        print("Error: BOT_TOKEN and CHAT_ID environment variables are required.")
        sys.exit(1)

    if not msg_content:
        print("Error: No message provided. Use -s or set MESSAGE environment variable.")
        sys.exit(1)

    # Telegram API URL
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

    payload = {"chat_id": chat_id, "text": msg_content, "parse_mode": "Markdown"}

    try:
        # 使用 json=payload 而不是 data=payload
        # 处理包含特殊字符和长文本的 Markdown 时，JSON 提交更稳定
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        print(f"✅ Notification sent via {'CLI' if args.message else 'Env Var'}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to send notification: {e}")
        if hasattr(e, "response") and e.response is not None:
            print(f"Server response: {e.response.text}")
        sys.exit(1)


if __name__ == "__main__":
    send_notification()
