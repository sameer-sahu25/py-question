"""
Question 240 - Easy
Q: Send a GET request to a public API and print the JSON response.
Solution for Python Logic-Building Question Bank
"""

# requires requests: pip install requests
try:
    import requests
except ImportError:
    requests = None

API_URL = "https://jsonplaceholder.typicode.com/posts/1"


def fetch_json(url):
    """Return the parsed JSON from `url`, or None on failure."""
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


if __name__ == "__main__":
    data = fetch_json(API_URL)
    if data is not None:
        print("JSON response:")
        print(data)
    else:
        print("Could not retrieve JSON (offline, blocked, or requests missing).")
