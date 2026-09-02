from dataclasses import dataclass
from typing import ClassVar

from app.services.link_extractor import Link


@dataclass
class CandidateLink:
    text: str
    url: str
    score: int
    reasons: list[str]


class CandidateLinkDetector:
    """Identify links that are potentially related to job applications."""

    CANDIDATE_THRESHOLD = 30

    POSITIVE_TEXT_SIGNALS: ClassVar[dict[str, int]] = {
        "apply": 50,
        "application": 40,
    }

    POSITIVE_URL_SIGNALS: ClassVar[dict[str, int]] = {
        "/careers": 30,
        "/jobs": 30,
        "/job": 15,
        "/recruitment": 20,
    }

    NEGATIVE_SIGNALS: ClassVar[dict[str, int]] = {
        "facebook": -50,
        "instagram": -50,
        "twitter": -50,
        "youtube": -50,
        "privacy": -40,
        "terms": -40,
        "contact": -30,
        "about": -30,
        "subscribe": -30,
        "share": -30,
    }

    def detect(self, links: list[Link]) -> list[CandidateLink]:
        """Return links that meet the candidate score threshold."""
        candidates = []

        for link in links:
            score = 0
            reasons = []

            text = link.text.lower()
            url = link.url.lower()

            for signal, points in self.POSITIVE_TEXT_SIGNALS.items():
                if signal in text:
                    score += points
                    reasons.append(f"Link text contains '{signal}'")
                    break

            for signal, points in self.POSITIVE_URL_SIGNALS.items():
                if signal in url:
                    score += points
                    reasons.append(f"URL contains '{signal}'")
                    break

            strong_negative_signal = False

            for signal, points in self.NEGATIVE_SIGNALS.items():
                if signal in url or signal in text:
                    score += points
                    reasons.append(f"Contains negative signal '{signal}'")

                    if signal in {
                        "facebook",
                        "instagram",
                        "twitter",
                        "youtube",
                    }:
                        strong_negative_signal = True

            if score >= self.CANDIDATE_THRESHOLD and not strong_negative_signal:
                candidates.append(
                    CandidateLink(
                        text=link.text,
                        url=link.url,
                        score=score,
                        reasons=reasons,
                    )
                )

        return candidates
