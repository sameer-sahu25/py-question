"""
Question 242 - Medium
Q: Handle timeout, connection error and unsuccessful HTTP status codes.
Solution for Python Logic-Building Question Bank
"""

# requires requests: pip install requests
try:
    import requests
except ImportError:
    requests = None

OK_URL = "https://jsonplaceholder.typicode.com/posts/1"
NOT_FOUND_URL = "https://jsonplaceholder.typicode.com/posts/999999"
BAD_HOST_URL = "https://this-host-does-not-exist-12345.example"


def get_status(url, timeout=3):
    """Return a status description, handling all common error cases."""
    if requests is None:
        return "ERROR: 'requests' not installed. Run: pip install requests"
    try:
        response = requests.get(url, timeout=timeout)
        if response.status_code == 200:
            return f"OK (200) - {len(response.text)} bytes"
        return f"Unsuccessful status: {response.status_code}"
    except requests.exceptions.Timeout:
        return "ERROR: request timed out"
    except requests.exceptions.ConnectionError:
        return "ERROR: connection error (host unreachable / DNS failure)"
    except requests.exceptions.RequestException as err:
        return f"ERROR: unexpected request failure: {err}"


if __name__ == "__main__":
    for url in [OK_URL, NOT_FOUND_URL, BAD_HOST_URL]:
        print(f"GET {url}")
        print("   ->", get_status(url))
