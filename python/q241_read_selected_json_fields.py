"""
Question 241 - Medium
Q: Read selected fields from a JSON response and display them.
Solution for Python Logic-Building Question Bank
"""

# requires requests: pip install requests
try:
    import requests
except ImportError:
    requests = None

API_URL = "https://jsonplaceholder.typicode.com/users/1"

# Fields we want to display.
SELECTED_FIELDS = ["id", "name", "username", "email"]


def fetch_json(url):
    """Return parsed JSON from `url`, or None on failure."""
    if requests is None:
        print("The 'requests' library is not installed. "
              "Run: pip install requests")
        return None
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as err:
        print("Network request failed:", err)
        return None


def show_selected(data, fields):
    """Print only the requested fields from a dict."""
    for field in fields:
        print(f"{field:>10}: {data.get(field, 'N/A')}")


if __name__ == "__main__":
    data = fetch_json(API_URL)
    if data is not None:
        print(f"Selected fields from {API_URL}:")
        show_selected(data, SELECTED_FIELDS)
    else:
        print("Could not retrieve JSON (offline, blocked, or requests missing).")
