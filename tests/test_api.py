import json
import unittest
from unittest.mock import MagicMock, patch
from urllib.parse import parse_qs, urlparse

from src.api import fetch_repositories, fetch_user


class TestGitHubApi(unittest.TestCase):
    def setUp(self):
        self.response = MagicMock()
        self.response.__enter__.return_value = self.response
        self.response.read.return_value = json.dumps(
            {"login": "test-user"}
        ).encode("utf-8")

    @patch("src.api.urllib.request.urlopen")
    def test_fetch_user_decodes_json_and_quotes_username(self, urlopen):
        urlopen.return_value = self.response

        result = fetch_user("user name")

        self.assertEqual(result, {"login": "test-user"})
        request = urlopen.call_args.args[0]
        self.assertEqual(
            request.full_url,
            "https://api.github.com/users/user%20name",
        )
        self.assertEqual(
            request.get_header("User-agent"),
            "github-profile-analyzer",
        )
        self.assertEqual(urlopen.call_args.kwargs["timeout"], 15)

    @patch("src.api.urllib.request.urlopen")
    def test_fetch_repositories_requests_latest_hundred(self, urlopen):
        self.response.read.return_value = b"[]"
        urlopen.return_value = self.response

        result = fetch_repositories("test-user")

        self.assertEqual(result, [])
        request = urlopen.call_args.args[0]
        parsed_url = urlparse(request.full_url)
        self.assertEqual(
            parsed_url.path,
            "/users/test-user/repos",
        )
        self.assertEqual(
            parse_qs(parsed_url.query),
            {"per_page": ["100"], "sort": ["updated"]},
        )
        self.assertEqual(urlopen.call_args.kwargs["timeout"], 15)


if __name__ == "__main__":
    unittest.main()
