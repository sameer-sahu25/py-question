"""
Question 243 - Medium
Q: Send query parameters to an API and display filtered results.
Solution for Python Logic-Building Question Bank
"""

# requires requests: pip install requests
try:
    import requests
except ImportError:
    requests = None

API_URL = "https://jsonplaceholder.typicode.com/comments"


def fetch_filtered(params):
    """Send query parameters and return the filtered JSON list."""
    if requests is None:
        print("The 'requests' library is not installed. "
              "Run: pip install requests")
        return None
    try:
        response = requests.get(API_URL, params=params, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as err:
        print("Network request failed:", err)
        return None


if __name__ == "__main__":
    # Filter comments by postId using query parameters.
    params = {"postId": 1}
    print(f"GET {API_URL} with params {params}")

    results = fetch_filtered(params)
    if results is not None:
        print(f"Returned {len(results)} filtered comment(s):")
        for item in results[:3]:  # show only the first few
            print(f"  id={item['id']} postId={item['postId']} "
                  f"email={item['email']}")
    else:
        print("Could not retrieve filtered results "
              "(offline, blocked, or requests missing).")
