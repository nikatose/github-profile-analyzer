import json
import urllib.parse
import urllib.request


BASE_URL = "https://api.github.com"


def fetch_user(username):
    url = f"{BASE_URL}/users/{urllib.parse.quote(username)}"

    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "github-profile-analyzer"
        }
    )

    with urllib.request.urlopen(request, timeout=15) as response:
        return json.loads(response.read().decode("utf-8"))


def fetch_repositories(username):
    params = urllib.parse.urlencode({
        "per_page": 100,
        "sort": "updated"
    })

    url = (
        f"{BASE_URL}/users/"
        f"{urllib.parse.quote(username)}/repos?{params}"
    )

    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "github-profile-analyzer"
        }
    )

    with urllib.request.urlopen(request, timeout=15) as response:
        return json.loads(response.read().decode("utf-8"))
