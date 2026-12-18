"""Kullanım:
    python -m job_bot                 # bir tur çalış, çık (GitHub Actions için)
    python -m job_bot --loop 300      # 5 dakikada bir, durdurulana kadar
    python -m job_bot --dry-run       # Telegram'a göndermeden ekrana yaz
"""

import argparse
import time
from datetime import datetime
from pathlib import Path

import requests
import yaml

from . import linkedin
from .filters import keep
from .notify import Notifier
from .state import SeenStore

BASE = Path(__file__).resolve().parent.parent


def run_once(cfg: dict, store: SeenStore, notifier: Notifier) -> int:
    session = requests.Session()
    window = int(cfg.get("posted_within_seconds", 3600))
    new_jobs = []
    for i, search in enumerate(cfg.get("searches", [])):
        if i:
            time.sleep(cfg.get("delay_between_searches", 3))
        try:
            jobs = linkedin.fetch(search, window, session)
        except Exception as exc:  # bir arama bozulursa diğerleri devam etsin
            print(f"Arama hatası ({search.get('keywords')}): {exc}")
            continue
        for job in jobs:
            if job.id in store or any(j.id == job.id for j in new_jobs):
                continue
            if keep(job, cfg):
                new_jobs.append(job)
            else:
                store.add(job.id)  # uymayan ilanı bir daha kontrol etme

    limit = int(cfg.get("max_notifications_per_run", 15))
    sent = 0
    # LinkedIn en yeniyi başa koyar; ters çevirince sohbette en yeni en altta olur.
    for job in reversed(new_jobs[:limit]):
        if notifier.send(job):
            store.add(job.id)
            sent += 1
    store.save()
    stamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{stamp}] {len(new_jobs)} yeni uygun ilan, {sent} bildirim gönderildi.")
    return sent


def main() -> None:
    ap = argparse.ArgumentParser(description="LinkedIn yeni ilan botu")
    ap.add_argument("--config", default=str(BASE / "config.yaml"))
    ap.add_argument("--state", default=str(BASE / "data" / "seen.json"))
    ap.add_argument("--loop", type=int, metavar="SANIYE",
                    help="Her SANIYE'de bir tekrar çalış (ör. 300 = 5 dk)")
    ap.add_argument("--dry-run", action="store_true",
                    help="Telegram'a gönderme, ekrana yaz")
    args = ap.parse_args()

    cfg = yaml.safe_load(Path(args.config).read_text(encoding="utf-8"))
    store = SeenStore(Path(args.state))
    notifier = Notifier(dry_run=args.dry_run)
    if notifier.dry_run:
        print("Deneme modu: bildirimler sadece ekrana yazılacak.")

    while True:
        run_once(cfg, store, notifier)
        if not args.loop:
            break
        time.sleep(args.loop)


if __name__ == "__main__":
    main()
