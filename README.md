# GitHub Profile Analyzer

A Python tool for analyzing public GitHub profiles and repository statistics.

## Features

- Fetch public GitHub profile information
- Retrieve public repositories
- Calculate total repository stars
- Calculate total forks
- Calculate average stars per repository
- Show programming language statistics
- Identify top repositories
- Export analysis results to JSON
- Automated unit tests with GitHub Actions

## Technologies

- Python 3
- GitHub REST API
- JSON
- urllib
- unittest
- GitHub Actions

## How It Works

The application retrieves public profile and repository
data through the GitHub REST API.

It processes the collected information and generates
a structured JSON report.

No authentication token is required for basic public
profile analysis.

## Run

Set the GITHUB_USERNAME environment variable to the
GitHub username you want to analyze.

Then run:

python -m src.main

The command makes live requests to the GitHub API and
writes `github_report.json` to the current directory.

## Tests

Run:

python -m unittest discover -s tests -v

The automated test suite uses mocked API responses,
so it does not depend on network access or GitHub API
rate limits.

## Limitations

The current version retrieves up to 100 recently
updated repositories.

Private repositories and private account activity
are not included.

Unauthenticated GitHub API requests are subject
to rate limits.

## License

MIT
