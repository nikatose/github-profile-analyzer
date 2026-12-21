def analyze_profile(user, repositories):
    public_repos = user.get("public_repos", 0)

    total_stars = sum(
        repo.get("stargazers_count", 0)
        for repo in repositories
    )

    total_forks = sum(
        repo.get("forks_count", 0)
        for repo in repositories
    )

    average_stars = (
        total_stars / len(repositories)
        if repositories else 0
    )

    top_repositories = sorted(
        repositories,
        key=lambda repo: repo.get("stargazers_count", 0),
        reverse=True
    )[:5]

    return {
        "username": user.get("login", ""),
        "public_repositories": public_repos,
        "total_stars": total_stars,
        "total_forks": total_forks,
        "average_stars": round(average_stars, 2),
        "top_repositories": [
            {
                "name": repo.get("name", ""),
                "stars": repo.get("stargazers_count", 0),
                "forks": repo.get("forks_count", 0),
                "language": repo.get("language")
            }
            for repo in top_repositories
        ]
    }
