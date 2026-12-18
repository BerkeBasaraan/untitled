from dataclasses import dataclass


@dataclass
class Job:
    id: str          # LinkedIn ilan numarası, ör. "3901234567"
    title: str
    company: str
    location: str
    url: str
    posted: str = ""  # LinkedIn'in yazdığı haliyle, ör. "3 dakika önce"
