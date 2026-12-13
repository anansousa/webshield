import requests
import pandas as pd
import os
from datetime import datetime
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

# -----------------------------------------------
# LIST OF URLS TO AUDIT
# Add or remove URLs from this list as needed
# -----------------------------------------------
URLS = [
    "https://google.com",
    "https://github.com",
    "https://facebook.com",
    "https://reddit.com",
    "https://example.com",
    "https://cloudflare.com",
]

# -----------------------------------------------
# SECURITY HEADERS TO CHECK
# -----------------------------------------------
SECURITY_HEADERS = [
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Referrer-Policy",
    "Permissions-Policy",
]


def get_grade(score, total):
    """Return a letter grade based on headers present."""
    ratio = score / total
    if ratio == 1.0:
        return "A"
    elif ratio >= 0.67:
        return "B"
    elif ratio >= 0.33:
        return "C"
    else:
        return "F"


def get_grade_color(grade):
    """Return a color based on the grade."""
    if grade == "A":
        return Fore.GREEN
    elif grade == "B":
        return Fore.CYAN
    elif grade == "C":
        return Fore.YELLOW
    else:
        return Fore.RED


def audit_url(url):
    """Audit a single URL for security headers."""
    try:
        response = requests.get(url, timeout=10, allow_redirects=True)
        headers = response.headers

        result = {"url": url, "status_code": response.status_code}

        present_count = 0
        for header in SECURITY_HEADERS:
            present = header in headers
            result[header] = "YES" if present else "MISSING"
            if present:
                present_count += 1

        result["headers_present"] = present_count
        result["headers_total"] = len(SECURITY_HEADERS)
        result["grade"] = get_grade(present_count, len(SECURITY_HEADERS))
        result["checked_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        return result

    except requests.exceptions.ConnectionError:
        return _error_result(url, "Connection failed")
    except requests.exceptions.Timeout:
        return _error_result(url, "Request timed out")
    except Exception as e:
        return _error_result(url, str(e))


def _error_result(url, reason):
    """Return an error result for a URL that could not be reached."""
    result = {"url": url, "status_code": "ERROR"}
    for header in SECURITY_HEADERS:
        result[header] = "ERROR"
    result["headers_present"] = 0
    result["headers_total"] = len(SECURITY_HEADERS)
    result["grade"] = "F"
    result["checked_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return result


def print_result(result):
    """Print a single audit result to the terminal."""
    url = result["url"]
    grade = result["grade"]
    present = result["headers_present"]
    total = result["headers_total"]
    color = get_grade_color(grade)

    print(f"\n  {color}[{grade}] {url}{Style.RESET_ALL}")
    print(f"      Headers present: {present}/{total}")

    for header in SECURITY_HEADERS:
        status = result[header]
        if status == "YES":
            print(f"      {Fore.GREEN}+ {header}{Style.RESET_ALL}")
        elif status == "MISSING":
            print(f"      {Fore.RED}- {header}{Style.RESET_ALL}")
        else:
            print(f"      {Fore.WHITE}? {header} (error){Style.RESET_ALL}")


def main():
    print(Fore.CYAN + "\nWebShield - HTTP Security Header Analyzer")
    print(Fore.CYAN + f"  Auditing {len(URLS)} URLs...\n")

    results = []

    for i, url in enumerate(URLS):
        print(f"  [{i+1}/{len(URLS)}] Checking {url}...")
        result = audit_url(url)
        results.append(result)
        print_result(result)

    # Save results to CSV
    os.makedirs("output", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"output/webshield_report_{timestamp}.csv"

    df = pd.DataFrame(results)
    df.to_csv(output_file, index=False)

    # Summary
    print(Fore.CYAN + f"\n  Audit complete. Report saved to: {output_file}\n")
    print(f"  {'URL':<40} {'Grade':<8} {'Score'}")
    print(f"  {'-'*55}")

    for result in results:
        grade = result["grade"]
        color = get_grade_color(grade)
        score = f"{result['headers_present']}/{result['headers_total']}"
        print(f"  {result['url']:<40} {color}{grade:<8}{Style.RESET_ALL} {score}")

    print()


if __name__ == "__main__":
    main()
