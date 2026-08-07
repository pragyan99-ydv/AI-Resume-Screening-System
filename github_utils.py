def calculate_github_score(github):

    score = 0

    score += min(github["public_repos"] * 2, 30)

    score += min(github["followers"], 20)

    score += min(github["stars"], 20)

    score += min(len(github["languages"]) * 5, 20)

    if github["bio"]:
        score += 10

    return min(score, 100)


def top_language(github):

    if not github["languages"]:
        return "Unknown"

    return max(
        github["languages"],
        key=github["languages"].get
    )