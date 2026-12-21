import unittest

from src.analyzer import analyze_profile


class TestProfileAnalyzer(unittest.TestCase):

    def setUp(self):
        self.user = {
            "login": "test-user",
            "public_repos": 2
        }

        self.repositories = [
            {
                "name": "project-one",
                "stargazers_count": 10,
                "forks_count": 3,
                "language": "Python"
            },
            {
                "name": "project-two",
                "stargazers_count": 20,
                "forks_count": 5,
                "language": "JavaScript"
            }
        ]

    def test_total_stars(self):
        result = analyze_profile(self.user, self.repositories)
        self.assertEqual(result["total_stars"], 30)

    def test_total_forks(self):
        result = analyze_profile(self.user, self.repositories)
        self.assertEqual(result["total_forks"], 8)

    def test_average_stars(self):
        result = analyze_profile(self.user, self.repositories)
        self.assertEqual(result["average_stars"], 15)

    def test_top_repository(self):
        result = analyze_profile(self.user, self.repositories)
        self.assertEqual(
            result["top_repositories"][0]["name"],
            "project-two"
        )

    def test_language_statistics(self):
        result = analyze_profile(self.user, self.repositories)
        self.assertEqual(
            result["language_statistics"],
            {
                "Python": 1,
                "JavaScript": 1
            }
        )

    def test_empty_repositories(self):
        result = analyze_profile(self.user, [])
        self.assertEqual(result["total_stars"], 0)
        self.assertEqual(result["average_stars"], 0)
        self.assertEqual(result["language_statistics"], {})


if __name__ == "__main__":
    unittest.main()
