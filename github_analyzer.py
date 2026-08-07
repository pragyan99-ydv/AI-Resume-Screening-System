import requests
from collections import Counter


class GitHubAnalyzer:

    def __init__(self, username):
        self.username = username
        self.base_url = "https://api.github.com/users"

    def fetch_profile(self):

        url = f"{self.base_url}/{self.username}"

        response = requests.get(url)

        if response.status_code != 200:
            return None

        return response.json()

    def fetch_repositories(self):

        url = f"{self.base_url}/{self.username}/repos"

        response = requests.get(url)

        if response.status_code != 200:
            return []

        return response.json()

    def analyze(self):

        profile = self.fetch_profile()

        if not profile:
            return None

        repos = self.fetch_repositories()

        languages = Counter()

        total_stars = 0

        total_forks = 0

        repo_data = []

        for repo in repos:

            lang = repo.get("language")

            if lang:
                languages[lang] += 1

            stars = repo.get("stargazers_count", 0)

            forks = repo.get("forks_count", 0)

            total_stars += stars

            total_forks += forks

            repo_data.append(
                {
                    "name": repo.get("name"),
                    "language": lang,
                    "stars": stars,
                    "forks": forks,
                    "url": repo.get("html_url"),
                    "description": repo.get("description")
                }
            )

        repo_data.sort(
            key=lambda x: x["stars"],
            reverse=True
        )

        return {

            "name": profile.get("name"),

            "username": profile.get("login"),

            "bio": profile.get("bio"),

            "avatar": profile.get("avatar_url"),

            "followers": profile.get("followers"),

            "following": profile.get("following"),

            "public_repos": profile.get("public_repos"),

            "created_at": profile.get("created_at"),

            "profile_url": profile.get("html_url"),

            "languages": dict(languages),

            "stars": total_stars,

            "forks": total_forks,

            "projects": repo_data

        }


def get_github_data(username):

    analyzer = GitHubAnalyzer(username)

    return analyzer.analyze()