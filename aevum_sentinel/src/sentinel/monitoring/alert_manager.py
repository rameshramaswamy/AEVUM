import os
import httpx

class AlertManager:
    def __init__(self):
        self.webhook_url = os.getenv("SLACK_WEBHOOK_URL")

    def send_critical_alert(self, message: str):
        """Dispatches alerts to Slack/Teams/PagerDuty."""
        if not self.webhook_url:
            print(f"ALERT (No Webhook): {message}")
            return
            
        payload = {"text": f"⚠️ *Aevum Critical Sentinel Alert* ⚠️\n{message}"}
        httpx.post(self.webhook_url, json=payload)