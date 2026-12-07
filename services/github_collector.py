
import httpx

BASE_URL = "https://api.github.com"


def fetch_repositories(topic):
    url = f"{BASE_URL}/search/repositories"

    params = {
        "q": topic,
        "sort": "stars",
        "order": "desc",
        "per_page": 10
    }

    headers = {
        "Accept": "application/vnd.github+json"
    }

    response = httpx.get(
        url,
        params=params,
        headers=headers,
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    return data["items"]
