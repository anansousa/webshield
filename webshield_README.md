# WebShield

A Python CLI tool that audits websites for missing HTTP security headers — automating what a security engineer would check manually before flagging a site as vulnerable.

---

## Problem It Solves

Security teams need to verify that web properties are configured securely — but checking headers manually in a browser, one site at a time, doesn't scale. WebShield takes a list of URLs, audits each one against 6 industry-standard security headers, grades the results, and exports a report in seconds.

---

## What It Does

- Accepts a list of URLs as input
- Makes an HTTP request to each site and reads the response headers
- Checks for 6 critical security headers defined by OWASP best practices
- Grades each site A, B, C, or F based on how many headers are present
- Prints a color-coded report in the terminal
- Exports results to a timestamped CSV file

---

## The 6 Headers It Checks

| Header | Why It Matters |
|--------|---------------|
| `Strict-Transport-Security` | Forces HTTPS, prevents downgrade attacks |
| `Content-Security-Policy` | Prevents cross-site scripting (XSS) attacks |
| `X-Frame-Options` | Prevents clickjacking |
| `X-Content-Type-Options` | Prevents MIME sniffing attacks |
| `Referrer-Policy` | Controls what information is shared when clicking links |
| `Permissions-Policy` | Restricts access to camera, microphone, and location |

---

## Grading Scale

| Grade | Headers Present | Risk Level |
|-------|----------------|------------|
| A | 6 / 6 | Excellent |
| B | 4 - 5 / 6 | Good |
| C | 2 - 3 / 6 | Needs Work |
| F | 0 - 1 / 6 | Critical Risk |

---

## Example Output

```
WebShield - HTTP Security Header Analyzer
  Auditing 6 URLs...

  [1/6] Checking https://google.com...

  [B] https://google.com
      Headers present: 4/6
      + Strict-Transport-Security
      - Content-Security-Policy
      + X-Content-Type-Options
      - X-Frame-Options
      + Referrer-Policy
      + Permissions-Policy

  Audit complete. Report saved to: output/webshield_report_20261213_091422.csv

  URL                                      Grade    Score
  -------------------------------------------------------
  https://google.com                       B        4/6
  https://github.com                       A        6/6
  https://example.com                      F        1/6
```

---

## How to Run It

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/webshield.git
cd webshield
```

### 2. Install dependencies

```bash
pip3 install requests pandas colorama
```

### 3. Run the audit

```bash
python3 webshield.py
```

To audit different sites, open `webshield.py` and edit the `URLS` list at the top of the file.

---

## Run the Tests

```bash
pip3 install pytest
python3 -m pytest test_webshield.py -v
```

---

## Project Structure

```
webshield/
├── webshield.py          # Main audit script
├── test_webshield.py     # Unit tests
├── requirements.txt      # Python dependencies
├── output/               # Generated CSV reports land here
└── README.md             # You are here
```

---

## Dependencies

| Library | Purpose |
|---------|---------|
| `requests` | Makes HTTP requests to each URL |
| `pandas` | Builds and exports the results to CSV |
| `colorama` | Color-coded terminal output |

---

## No API Key Required

Unlike many security tools, WebShield requires no API key, no account, and no paid service. It makes the same HTTP request a browser makes when visiting a site — security headers are intentionally public information designed to be read by anyone.

---

## What I Learned Building This

- How HTTP responses work and what information they carry beyond the page content
- The OWASP top security headers and what vulnerabilities each one prevents
- How to build a grading system based on weighted scoring
- How to write unit tests in Python using `unittest` and `pytest`
- How to handle network errors gracefully so the script never crashes on a bad URL

---

## Background

I built this as a weekend project to deepen my Python skills and explore web security engineering. I work in platform support at The Trade Desk, where I deal with advertiser and publisher domains regularly — automating security audits across a list of domains is a real use case in that environment. This tool gave me hands-on experience with HTTP, security headers, automated testing, and Python project structure.

---

## What's Next

- [ ] Accept URLs from a `.txt` file as CLI input
- [ ] Add a `--fail-on-grade` flag to exit with an error code if any site scores below a threshold (useful for CI/CD pipelines)
- [ ] Generate an HTML report with a visual dashboard alongside the CSV
- [ ] Add checks for additional headers like `Cross-Origin-Opener-Policy` and `Cross-Origin-Resource-Policy`
- [ ] Support scanning internal IP addresses for internal tool audits

---

## Author

**Ana Sousa**
Platform Support Analyst @ The Trade Desk
[LinkedIn](https://www.linkedin.com/in/YOUR_PROFILE) · [GitHub](https://github.com/YOUR_USERNAME)

---

## License

MIT License — free to use, modify, and distribute.
