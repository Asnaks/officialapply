from app.services.link_extractor import LinkExtractor


def test_extract_absolute_url():
    html = """
    <a href="https://example.com/apply">Apply Now</a>
    """

    extractor = LinkExtractor()
    links = extractor.extract(html, "https://example.com/article")

    assert len(links) == 1
    assert links[0].text == "Apply Now"
    assert links[0].url == "https://example.com/apply"


def test_extract_relative_url():
    html = """
    <a href="/jobs/123">Apply Now</a>
    """

    extractor = LinkExtractor()
    links = extractor.extract(html, "https://example.com/careers/article")

    assert len(links) == 1
    assert links[0].url == "https://example.com/jobs/123"


def test_extract_multiple_links():
    html = """
    <a href="/job/1">Job 1</a>
    <a href="/job/2">Job 2</a>
    <a href="https://example.org/job/3">Job 3</a>
    """

    extractor = LinkExtractor()
    links = extractor.extract(html, "https://example.com/article")

    assert len(links) == 3


def test_ignore_anchor_without_href():
    html = """
    <a>Click Here</a>
    <a href="/valid">Valid Link</a>
    """

    extractor = LinkExtractor()
    links = extractor.extract(html, "https://example.com/article")

    assert len(links) == 1
    assert links[0].url == "https://example.com/valid"


def test_ignore_unsupported_schemes():
    html = """
    <a href="javascript:void(0)">JavaScript</a>
    <a href="mailto:test@example.com">Email</a>
    <a href="tel:+123456789">Phone</a>
    <a href="https://example.com/apply">Apply</a>
    """

    extractor = LinkExtractor()
    links = extractor.extract(html, "https://example.com/article")

    assert len(links) == 1
    assert links[0].url == "https://example.com/apply"


def test_normalize_whitespace_in_link_text():
    html = """
    <a href="/apply">
        Apply
        Now
    </a>
    """

    extractor = LinkExtractor()
    links = extractor.extract(html, "https://example.com/article")

    assert len(links) == 1
    assert links[0].text == "Apply Now"


def test_empty_link_text():
    html = """
    <a href="/apply"></a>
    """

    extractor = LinkExtractor()
    links = extractor.extract(html, "https://example.com/article")

    assert len(links) == 1
    assert links[0].text == ""


def test_ignore_empty_href():
    html = """
    <a href="">Empty</a>
    <a href="   ">Whitespace</a>
    <a href="/valid">Valid</a>
    """

    extractor = LinkExtractor()
    links = extractor.extract(html, "https://example.com/article")

    assert len(links) == 1
    assert links[0].url == "https://example.com/valid"
