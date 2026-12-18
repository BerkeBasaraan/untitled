import html
import os

import requests

from .models import Job


def format_message(job: Job) -> str:
    e = html.escape
    lines = [f"🆕 <b>{e(job.title)}</b>", f"🏢 {e(job.company or '-')}"]
    if job.location:
        lines.append(f"📍 {e(job.location)}")
    if job.posted:
        lines.append(f"🕒 {e(job.posted)}")
    lines.append(f'🔗 <a href="{e(job.url)}">İlana git</a>')
    return "\n".join(lines)


class Notifier:
    """Telegram'a mesaj atar; token yoksa sadece ekrana yazar (deneme modu)."""

    def __init__(self, dry_run: bool = False):
        self.token = os.environ.get("TELEGRAM_BOT_TOKEN", "")
        self.chat_id = os.environ.get("TELEGRAM_CHAT_ID", "")
        self.dry_run = dry_run or not (self.token and self.chat_id)

    def send(self, job: Job) -> bool:
        text = format_message(job)
        if self.dry_run:
            print("---\n" + text)
            return True
        resp = requests.post(
            f"https://api.telegram.org/bot{self.token}/sendMessage",
            json={"chat_id": self.chat_id, "text": text, "parse_mode": "HTML",
                  "disable_web_page_preview": True},
            timeout=20,
        )
        if not resp.ok:
            print(f"Telegram hatası ({resp.status_code}): {resp.text[:200]}")
        return resp.ok
