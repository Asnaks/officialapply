
# OfficialApply

A tool that identifies and verifies the official company application page from public job articles.

---

# Project Overview

OfficialApply helps job seekers find the authentic company careers page from job postings found on the internet. Instead of applying through third-party websites, users can quickly navigate to the official application page, reducing the risk of scams and outdated listings.

---

# Problem Statement

Job seekers often find it difficult to determine which "Apply" button leads to the actual company careers page.

Instead of manually opening several links, users can provide a single public job article URL, and OfficialApply will analyze the page to identify the most likely official application destination.

---

# Objectives

- Analyze a single public job article URL provided by the user.
- Extract candidate application links from the webpage.
- Resolve redirect chains safely.
- Classify links into categories such as:
    - Official Company Careers Page
    - Third-Party Job Portal
    - Advertisement
    - Unknown
- Display the redirect path for transparency.
- Provide a confidence score for the detected official application page.

---

# Features (Planned)

- Analyze a public job article URL
- Extract all candidate "Apply" links
- Resolve HTTP and JavaScript redirects
- Verify official company domains
- Detect third-party job portals
- Display redirect chains
- Confidence scoring
- Clean and responsive user interface

---

# Tech Stack

## Backend

- Python
- FastAPI
- Playwright
- BeautifulSoup4
- HTTPX
- Pydantic
- tldextract

## Frontend

- HTML
- CSS
- Bootstrap
- JavaScript

## Development Tools

- Git
- GitHub
- VS Code
- Pytest
- Ruff
- Black

---

# Architecture

**Coming Soon**

The architecture diagram and system design will be added as the project evolves.

---

# Roadmap

- [x] Initialize repository
- [x] Create project structure
- [x] Configure virtual environment
- [x] Build minimal FastAPI application
- [ ] Implement URL extraction
- [ ] Implement company detection
- [ ] Verify official domains
- [ ] Build frontend
- [ ] Add database support
- [ ] Deploy application

---

# Folder Structure

```text
officialapply/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── utils/
│   │   └── main.py
│   │
│   ├── tests/
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
├── docs/
├── .github/
├── README.md
├── LICENSE
└── .gitignore
```

---

# Future Improvements

- AI-powered company recognition
- Browser extension for one-click verification
- Chrome and Edge support
- Bulk verification of job listings
- Mobile application
- Multi-language support
- Company trust scoring
- Analytics dashboard

---

## License

This project is licensed under the MIT License.