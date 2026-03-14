import requests


class msg_handler:
    TELEGRAM_BOT_TOKEN = "8483813602:AAETPa_xxxxxxxxxxxxxxxxxxx"
    TELEGRAM_CHAT_ID = "18xxxxxxxxxxx"

    @classmethod
    def send_to_tg(cls, msg):
        print(msg)

        url = f"https://api.telegram.org/bot{cls.TELEGRAM_BOT_TOKEN}/sendMessage"
        payload = {
            "chat_id": cls.TELEGRAM_CHAT_ID,
            "text": msg
        }

        try:
            resp = requests.post(url, json=payload, timeout=10)
            if resp.status_code == 200:
                print("✅ Telegram 推送成功")
            else:
                print(f"❌ Telegram 推送失败: {resp.status_code} {resp.text}")
        except Exception as e:
            print(f"❌ Telegram 请求异常: {e}")

    @classmethod
    def send_to_wx(cls, msg):
        # 为兼容旧代码，仍然保留这个方法，但实际改成 Telegram 推送
        cls.send_to_tg(msg)

    @classmethod
    def other_notify(cls, msg):
        print(msg)
        pass