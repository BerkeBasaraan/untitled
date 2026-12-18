from .models import Job


def _norm(s: str) -> str:
    # Türkçe büyük İ/I harflerini doğru küçült.
    return s.replace("İ", "i").replace("I", "ı").lower()


def _contains_any(text: str, words: list[str]) -> list[str]:
    t = _norm(text)
    return [w for w in words if _norm(w) in t]


def keep(job: Job, cfg: dict) -> bool:
    if _contains_any(job.title, cfg.get("exclude_keywords", [])):
        return False
    if _contains_any(job.company, cfg.get("exclude_companies", [])):
        return False
    wanted = cfg.get("title_keywords", [])
    if wanted and not _contains_any(job.title, wanted):
        return False
    return True
