"""LinkedIn'in giriş yapmadan herkese açık iş arama sayfasından ilan çeker.

Hesabınla giriş YAPILMAZ, yani hesabın risk altında değildir. Yine de
LinkedIn otomatik erişimi sevmez: istekleri az ve aralıklı tutuyoruz.
"""

import re
import time
from urllib.parse import urlencode

import requests
from bs4 import BeautifulSoup

from .models import Job

SEARCH_URL = "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search"
PAGE_SIZE = 10
MAX_PAGES = 3

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"
    ),
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

_JOB_ID_RE = re.compile(r"(?:jobPosting:|/jobs/view/(?:[^/?]*-)?)(\d{6,})")


def build_url(keywords: str, location: str, posted_within: int,
              remote_only: bool = False, start: int = 0) -> str:
    params = {
        "keywords": keywords,
        "location": location,
        "f_TPR": f"r{posted_within}",  # son N saniye
        "sortBy": "DD",                 # en yeni önce
        "start": start,
    }
    if remote_only:
        params["f_WT"] = "2"
    return f"{SEARCH_URL}?{urlencode(params)}"


def _text(card, selector: str) -> str:
    el = card.select_one(selector)
    return " ".join(el.get_text(" ", strip=True).split()) if el else ""


def parse_cards(html: str) -> list[Job]:
    soup = BeautifulSoup(html, "html.parser")
    jobs: list[Job] = []
    for card in soup.select("li"):
        root = card.select_one("[data-entity-urn]") or card
        link = card.select_one("a.base-card__full-link, a[href*='/jobs/view/']")
        haystack = (root.get("data-entity-urn") or "") + " " + (link.get("href") if link else "")
        m = _JOB_ID_RE.search(haystack)
        if not m:
            continue
        job_id = m.group(1)
        title = _text(card, ".base-search-card__title, h3")
        if not title:
            continue
        jobs.append(Job(
            id=job_id,
            title=title,
            company=_text(card, ".base-search-card__subtitle, h4"),
            location=_text(card, ".job-search-card__location"),
            url=f"https://www.linkedin.com/jobs/view/{job_id}/",
            posted=_text(card, "time"),
        ))
    return jobs


def _get_with_retry(session: requests.Session, url: str,
                    waits: tuple[int, ...] = (4, 10)) -> requests.Response | None:
    """LinkedIn ara sıra 429 döner; biraz bekleyip tekrar dene."""
    for wait in (*waits, None):
        resp = session.get(url, headers=HEADERS, timeout=20)
        if resp.status_code != 429:
            return resp
        if wait is None:
            return None
        time.sleep(wait)


def fetch(search: dict, posted_within: int, session: requests.Session | None = None) -> list[Job]:
    session = session or requests.Session()
    found: dict[str, Job] = {}
    for page in range(MAX_PAGES):
        url = build_url(search["keywords"], search.get("location", ""), posted_within,
                        search.get("remote_only", False), start=page * PAGE_SIZE)
        resp = _get_with_retry(session, url)
        if resp is None:
            print("LinkedIn şu an 429 (çok fazla istek) diyor; sonraki turda tekrar denenecek.")
            break
        if resp.status_code >= 400:
            # Sayfa sonuna gelindiğinde LinkedIn bazen 400 döner.
            break
        cards = parse_cards(resp.text)
        if not cards:
            break
        for job in cards:
            found.setdefault(job.id, job)
        if len(cards) < PAGE_SIZE:
            break
        time.sleep(1.5)
    return list(found.values())
