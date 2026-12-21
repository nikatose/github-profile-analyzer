import json
import os

from src.api import fetch_user, fetch_repositories
from src.analyzer import analyze_profile


def main():
    username = os.getenv("GITHUB_USERNAME", "octocat")

    print("=" * 45)
    print("GITHUB PROFILE ANALYZER")
    print("=" * 45)

    try:
        user = fetch_user(username)
        repositories = fetch_repositories(username)

        report = analyze_profile(user, repositories)

        print(json.dumps(report, indent=4))

        with open("github_report.json", "w") as file:
            json.dump(report, file, indent=4)

        print("\nReport saved to github_report.json")

    except Exception as error:
        print(f"Analysis failed: {error}")
        raise


if __name__ == "__main__":
    main()
