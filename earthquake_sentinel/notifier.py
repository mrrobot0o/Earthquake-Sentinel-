import os, smtplib, requests, logging
from twilio.rest import Client
from slack_sdk import WebClient

log = logging.getLogger(__name__)

class Notifier:
    @staticmethod
    def email(to: str, subject: str, body: str):
        sender = os.getenv("EMAIL_SENDER")
        pwd = os.getenv("EMAIL_PASS")
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        server.login(sender, pwd)
        server.sendmail(sender, [to], f"Subject: {subject}\n\n{body}")
        server.quit()

    @staticmethod
    def sms(to: str, body: str):
        client = Client(os.getenv("TWILIO_SID"), os.getenv("TWILIO_TOKEN"))
        client.messages.create(body=body, from_=os.getenv("TWILIO_FROM"), to=to)

    @staticmethod
    def discord(msg: str):
        url = os.getenv("DISCORD_WEBHOOK")
        requests.post(url, json={"content": msg})

    @staticmethod
    def slack(channel: str, msg: str):
        client = WebClient(token=os.getenv("SLACK_TOKEN"))
        client.chat_postMessage(channel=channel, text=msg)
