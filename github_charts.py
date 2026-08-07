import streamlit as st
import plotly.express as px
import pandas as pd


def show_language_chart(github):

    if not github["languages"]:
        return

    df = pd.DataFrame({
        "Language": list(github["languages"].keys()),
        "Count": list(github["languages"].values())
    })

    fig = px.pie(
        df,
        values="Count",
        names="Language",
        hole=0.55,
        title="Most Used Languages"
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="white"
    )

    st.plotly_chart(fig, use_container_width=True)


def show_top_projects(github):

    st.subheader("🏆 Top GitHub Projects")

    projects = sorted(
        github["projects"],
        key=lambda x: x["stars"],
        reverse=True
    )

    for repo in projects[:5]:

        st.markdown(f"""
### 📦 {repo['name']}

⭐ Stars : {repo['stars']}

💻 Language : {repo['language']}

🔗 {repo['url']}

---
""")