import re


def get_resume_score(result):

    match = re.search(r"Resume Score.*?(\d+)", result, re.IGNORECASE)

    if match:
        return int(match.group(1))

    return 0


def get_ats_score(result):

    match = re.search(r"ATS.*?(\d+)", result, re.IGNORECASE)

    if match:
        return int(match.group(1))

    return 0


def get_skill_counts(result):

    matching = 0
    missing = 0

    # Matching Skills Count
    if "Matching Skills" in result:

        section = result.split("Matching Skills")[1]

        if "Missing Skills" in section:
            section = section.split("Missing Skills")[0]

        matching = len([
            line for line in section.split("\n")
            if line.strip().startswith("-")
            or line.strip().startswith("•")
            or line.strip().startswith("*")
        ])

    # Missing Skills Count
    if "Missing Skills" in result:

        section = result.split("Missing Skills")[1]

        if "Strengths" in section:
            section = section.split("Strengths")[0]

        missing = len([
            line for line in section.split("\n")
            if line.strip().startswith("-")
            or line.strip().startswith("•")
            or line.strip().startswith("*")
        ])

    return matching, missing
# ===============================
# COMBINED DEVELOPER SCORE
# ===============================

def get_developer_score(
    resume_score,
    ats_score,
    github_score
):

    final_score = (

        (resume_score * 0.4) +

        (ats_score * 0.3) +

        (github_score * 0.3)

    )


    return round(final_score)