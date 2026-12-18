from job_bot import linkedin
from job_bot.__main__ import run_once
from job_bot.filters import keep
from job_bot.models import Job
from job_bot.state import SeenStore

SAMPLE = """
<li>
  <div class="base-card base-search-card job-search-card" data-entity-urn="urn:li:jobPosting:4100000001">
    <a class="base-card__full-link" href="https://tr.linkedin.com/jobs/view/junior-java-developer-at-acme-4100000001?position=1"></a>
    <div class="base-search-card__info">
      <h3 class="base-search-card__title">  Junior Java Developer </h3>
      <h4 class="base-search-card__subtitle"><a>Acme Teknoloji</a></h4>
      <div class="base-search-card__metadata">
        <span class="job-search-card__location">İstanbul, Türkiye</span>
        <time class="job-search-card__listdate--new" datetime="2026-12-18">3 dakika önce</time>
      </div>
    </div>
  </div>
</li>
<li>
  <div class="base-card" data-entity-urn="urn:li:jobPosting:4100000002">
    <a class="base-card__full-link" href="https://tr.linkedin.com/jobs/view/4100000002"></a>
    <h3 class="base-search-card__title">Senior Backend Engineer</h3>
    <h4 class="base-search-card__subtitle">Big Corp</h4>
    <span class="job-search-card__location">Ankara</span>
  </div>
</li>
<li><div>reklam / boş kart</div></li>
"""

CFG = {
    "searches": [{"keywords": "java", "location": "Istanbul"}],
    "title_keywords": ["java", "backend", "yazılım"],
    "exclude_keywords": ["senior"],
    "exclude_companies": ["spam ik"],
    "max_notifications_per_run": 10,
    "delay_between_searches": 0,
}


def test_parse_cards():
    jobs = linkedin.parse_cards(SAMPLE)
    assert [j.id for j in jobs] == ["4100000001", "4100000002"]
    j = jobs[0]
    assert j.title == "Junior Java Developer"
    assert j.company == "Acme Teknoloji"
    assert j.location == "İstanbul, Türkiye"
    assert j.posted == "3 dakika önce"
    assert j.url == "https://www.linkedin.com/jobs/view/4100000001/"


def test_build_url():
    url = linkedin.build_url("java OR kotlin", "Turkey", 3600, remote_only=True)
    assert "f_TPR=r3600" in url and "sortBy=DD" in url and "f_WT=2" in url
    assert "keywords=java+OR+kotlin" in url


def test_filters():
    mk = lambda t, c="X": Job("1", t, c, "", "")
    assert keep(mk("Junior Java Developer"), CFG)
    assert keep(mk("YAZILIM UZMANI"), CFG)      # Türkçe büyük harf
    assert not keep(mk("Senior Java Developer"), CFG)
    assert not keep(mk("Muhasebe Uzmanı"), CFG)
    assert not keep(mk("Java Dev", "Spam İK Danışmanlık"), CFG)


class FakeNotifier:
    def __init__(self):
        self.sent = []

    def send(self, job):
        self.sent.append(job.id)
        return True


def test_run_once_dedupes(tmp_path, monkeypatch):
    monkeypatch.setattr(linkedin, "fetch", lambda s, w, sess=None: linkedin.parse_cards(SAMPLE))
    store = SeenStore(tmp_path / "seen.json")
    n = FakeNotifier()
    assert run_once(CFG, store, n) == 1
    assert n.sent == ["4100000001"]
    # İkinci tur: aynı ilanlar tekrar gelmemeli, kayıt dosyadan okunmalı.
    assert run_once(CFG, SeenStore(tmp_path / "seen.json"), n) == 0
    assert n.sent == ["4100000001"]
