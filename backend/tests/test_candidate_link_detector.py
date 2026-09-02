from app.services.candidate_link_detector import CandidateLinkDetector
from app.services.link_extractor import Link


def test_apply_now_with_job_url():
    links = [
        Link(
            text="Apply Now",
            url="https://company.com/jobs/123",
        )
    ]

    detector = CandidateLinkDetector()
    candidates = detector.detect(links)

    assert len(candidates) == 1
    assert candidates[0].score >= 30
    assert "apply" in candidates[0].reasons[0].lower()


def test_apply_here_with_job_url():
    links = [
        Link(
            text="Apply Here",
            url="https://company.com/job/123",
        )
    ]

    detector = CandidateLinkDetector()
    candidates = detector.detect(links)

    assert len(candidates) == 1
    assert candidates[0].score >= 30


def test_careers_url_without_apply_text():
    links = [
        Link(
            text="Click Here",
            url="https://company.com/careers/software-engineer",
        )
    ]

    detector = CandidateLinkDetector()
    candidates = detector.detect(links)

    assert len(candidates) == 1
    assert candidates[0].score >= 30


def test_jobs_url():
    links = [
        Link(
            text="View Position",
            url="https://company.com/jobs/123",
        )
    ]

    detector = CandidateLinkDetector()
    candidates = detector.detect(links)

    assert len(candidates) == 1


def test_facebook_link_is_not_candidate():
    links = [
        Link(
            text="Facebook",
            url="https://facebook.com/company",
        )
    ]

    detector = CandidateLinkDetector()
    candidates = detector.detect(links)

    assert len(candidates) == 0


def test_privacy_link_is_not_candidate():
    links = [
        Link(
            text="Privacy Policy",
            url="https://company.com/privacy",
        )
    ]

    detector = CandidateLinkDetector()
    candidates = detector.detect(links)

    assert len(candidates) == 0


def test_contact_link_is_not_candidate():
    links = [
        Link(
            text="Contact Us",
            url="https://company.com/contact",
        )
    ]

    detector = CandidateLinkDetector()
    candidates = detector.detect(links)

    assert len(candidates) == 0


def test_unrelated_link_is_not_candidate():
    links = [
        Link(
            text="Read More",
            url="https://company.com/news/article",
        )
    ]

    detector = CandidateLinkDetector()
    candidates = detector.detect(links)

    assert len(candidates) == 0


def test_empty_link_text():
    links = [
        Link(
            text="",
            url="https://company.com/jobs/123",
        )
    ]

    detector = CandidateLinkDetector()
    candidates = detector.detect(links)

    assert len(candidates) == 1


def test_matching_is_case_insensitive():
    links = [
        Link(
            text="APPLY NOW",
            url="https://company.com/jobs/123",
        )
    ]

    detector = CandidateLinkDetector()
    candidates = detector.detect(links)

    assert len(candidates) == 1


def test_multiple_positive_signals():
    links = [
        Link(
            text="Apply Now",
            url="https://company.com/careers/jobs/123",
        )
    ]

    detector = CandidateLinkDetector()
    candidates = detector.detect(links)

    assert len(candidates) == 1
    assert candidates[0].score >= 70
    assert len(candidates[0].reasons) >= 2


def test_positive_and_negative_signals():
    links = [
        Link(
            text="Apply Now",
            url="https://facebook.com/company/jobs/123",
        )
    ]

    detector = CandidateLinkDetector()
    candidates = detector.detect(links)

    assert len(candidates) == 0
