import streamlit as st
from github_analyzer import get_github_data
from github_charts import show_language_chart, show_top_projects
from github_utils import calculate_github_score, top_language

def github_section():

    st.divider()

    st.markdown("""
    <div class="hero-card">
        <h2>🐙 GitHub Profile Analysis</h2>
        <p>Analyze your GitHub profile with AI</p>
    </div>
    """, unsafe_allow_html=True)

    username = st.text_input(
        "GitHub Username",
        placeholder="e.g. torvalds"
    )

    if username == "":
        return None

    github = get_github_data(username)

    if github is None:
        st.error("GitHub User Not Found")
        return None

    st.success("GitHub Profile Loaded Successfully")

    c1, c2 = st.columns([1, 3])

    with c1:
        st.image(github["avatar"], width=120)

    with c2:
        st.subheader(github["name"])
        st.write(f"@{github['username']}")
        st.write(github["bio"] if github["bio"] else "No bio available.")

    st.divider()

    m1, m2, m3, m4 = st.columns(4)

    m1.metric("Repositories", github["public_repos"])
    m2.metric("Followers", github["followers"])
    m3.metric("Following", github["following"])
    m4.metric("⭐ Stars", github["stars"])
    
    github_score = calculate_github_score(github)

    language = top_language(github)

    st.divider()

    c1, c2 = st.columns(2)

    c1.metric("🏆 GitHub Score", f"{github_score}/100")

    c2.metric("💻 Top Language", language)
    
    show_language_chart(github)

    show_top_projects(github)
    
    return github