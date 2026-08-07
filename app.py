import streamlit as st
import streamlit.components.v1 as components

import plotly.express as px
import plotly.graph_objects as go


from pdf_reader import extract_resume_text

from ai_analyzer import (
    analyze_resume,
    chat_with_resume
)


from utils import (
    get_resume_score,
    get_ats_score,
    get_skill_counts
)

from github_ui import github_section

# ================= PAGE CONFIG =================


st.set_page_config(

    page_title="AI Resume Screening System",

    page_icon="🤖",

    layout="wide"

)




# ================= LOAD CSS =================


def load_css():

    with open(
        "assets/style.css",
        "r",
        encoding="utf-8"
    ) as f:


        st.markdown(

            f"""
            <style>
            {f.read()}
            </style>
            """,

            unsafe_allow_html=True

        )





def load_background():

    with open(
        "assets/background.html",
        "r",
        encoding="utf-8"
    ) as f:


        html = f.read()



    components.html(

        html,

        height=0,

        scrolling=False

    )




load_css()

load_background()




# ================= CHAT MEMORY =================


if "messages" not in st.session_state:

    st.session_state.messages = []





# ================= SIDEBAR =================


with st.sidebar:


    st.markdown(

    """
    <h1 style="
    color:#38bdf8;
    text-align:center;
    ">

    🤖 AI Resume

    </h1>

    """,

    unsafe_allow_html=True

    )



    st.write(

        "AI Powered ATS Resume Screening Platform"

    )


    st.divider()



    st.subheader(

        "🚀 Features"

    )


    features=[


        "✅ Resume Score",

        "✅ ATS Matching",

        "✅ Skill Analysis",

        "✅ Missing Skills",

        "✅ Job Roles",

        "✅ AI Suggestions",

        "✅ Dashboard",

        "✅ AI Chatbot",

        "✅ Report Download"

    ]



    for item in features:

        st.write(item)




    st.divider()



    st.markdown(

    """
    <div class="hero-card">

    <h3>

    🚀 Developer

    </h3>


    <p>

    Pragyan Yadav

    </p>


    </div>

    """,

    unsafe_allow_html=True

    )





# ================= PREMIUM HERO =================


st.markdown(

"""

<div class="hero-card">


<div class="hero-content">


<h1 class="hero-title">

🤖 AI Resume Intelligence

</h1>



<h2 class="hero-subtitle">

Next Generation ATS Screening Platform

</h2>



<p class="hero-description">

Upload Resume • Analyze Skills • Match Jobs
• Improve Career Using AI

</p>


</div>


</div>

""",

unsafe_allow_html=True

)



st.divider()
# ================= RESUME UPLOAD =================


st.markdown(

"""
<div class="hero-card">

<h2>

📄 Upload Resume

</h2>


<p>

Upload your PDF resume for AI analysis

</p>


</div>

""",

unsafe_allow_html=True

)



uploaded_file = st.file_uploader(

    "Choose Resume PDF",

    type=["pdf"]

)




if uploaded_file:


    text, total_pages = extract_resume_text(

        uploaded_file

    )


    st.success(

        "✅ Resume Uploaded Successfully"

    )



    # ================= RESUME INFO =================


    st.markdown(

    """
    <div class="hero-card">

    <h2>

    📊 Resume Intelligence Report

    </h2>


    </div>

    """,

    unsafe_allow_html=True

    )



    word_count = len(text.split())

    char_count = len(text)



    c1,c2,c3,c4 = st.columns(4)



    with c1:

        st.metric(

            "📄 Pages",

            total_pages

        )


    with c2:

        st.metric(

            "📝 Words",

            word_count

        )


    with c3:

        st.metric(

            "🔤 Characters",

            char_count

        )


    with c4:

        st.metric(

            "📦 Size",

            f"{round(uploaded_file.size/1024,2)} KB"

        )




    st.divider()

    github_data = github_section()


    # ================= JOB DESCRIPTION =================


    st.markdown(

    """
    <div class="hero-card">

    <h2>

    💼 Job Description

    </h2>

    </div>

    """,

    unsafe_allow_html=True

    )




    job_description = st.text_area(

        "Paste Job Description",

        height=200,


        placeholder="""

Example:

Python Developer

Required Skills:

Python

Machine Learning

SQL

Docker

Git

Communication Skills

"""

    )





    st.divider()




    # ================= RESUME PREVIEW =================


    col1,col2 = st.columns(2)




    with col1:


        st.markdown(

        "### 📄 Extracted Resume"

        )


        st.text_area(

            "Resume Text",

            text,

            height=450

        )




    with col2:


        st.markdown(

        """
        <div class="hero-card">


        <h2>

        🤖 AI Status

        </h2>


        <p>

        Resume Ready For Analysis

        </p>


        </div>

        """,

        unsafe_allow_html=True

        )


        st.progress(100)





    st.divider()




    # ================= ANALYZE BUTTON =================


    if st.button(

        "🚀 Start AI Analysis",

        use_container_width=True

    ):



        if job_description.strip()=="":


            st.warning(

                "⚠ Please enter Job Description"

            )


            st.stop()




        with st.spinner(

            "🤖 AI is analyzing your Resume..."

        ):



            result = analyze_resume(

                text,

                job_description,
                github_data
            )



            resume_score = get_resume_score(

                result

            )


            ats_score = get_ats_score(

                result

            )


            matching_skills, missing_skills = get_skill_counts(

                result

            )





        st.divider()




        # ================= SCORE =================



        st.markdown(

        """
        <div class="hero-card">

        <h2>

        📊 Resume Performance

        </h2>


        </div>

        """,

        unsafe_allow_html=True

        )




        c1,c2 = st.columns(2)



        with c1:


            st.metric(

                "📄 Resume Score",

                f"{resume_score}/100"

            )



        with c2:


            st.metric(

                "🎯 ATS Match",

                f"{ats_score}%"

            )




        st.progress(

            resume_score/100

        )



        st.progress(

            ats_score/100

        )




        st.divider()




        # ================= AI RESULT =================



        st.markdown(

        """
        <div class="hero-card">

        <h2>

        🤖 AI Resume Analysis

        </h2>


        </div>

        """,

        unsafe_allow_html=True

        )



        st.markdown(result)




        st.divider()



        # ================= SKILL DASHBOARD =================



        st.markdown(

        """
        <div class="hero-card">

        <h2>

        📊 Skill Intelligence Dashboard

        </h2>


        </div>

        """,

        unsafe_allow_html=True

        )



        skill_data={


            "Category":[

                "Matching Skills",

                "Missing Skills"

            ],


            "Count":[

                matching_skills,

                missing_skills

            ]

        }




        fig = px.pie(

            skill_data,

            values="Count",

            names="Category",

            hole=0.5,

            title="Skill Distribution"

        )



        fig.update_layout(

            paper_bgcolor="rgba(0,0,0,0)",

            plot_bgcolor="rgba(0,0,0,0)",

            font_color="white"

        )



        st.plotly_chart(

            fig,

            use_container_width=True

        )



        score_data={


            "Category":[

                "Resume Score",

                "ATS Match"

            ],


            "Score":[

                resume_score,

                ats_score

            ]

        }



        fig2 = px.bar(

            score_data,

            x="Category",

            y="Score",

            text="Score",

            title="Performance Overview"

        )



        fig2.update_traces(

            textposition="outside"

        )



        fig2.update_layout(

            paper_bgcolor="rgba(0,0,0,0)",

            plot_bgcolor="rgba(0,0,0,0)",

            font_color="white"

        )



        st.plotly_chart(

            fig2,

            use_container_width=True

        )
                # ================= ATS SCORE GAUGE =================


        st.divider()



        st.markdown(

        """
        <div class="hero-card">

        <h2>

        🎯 ATS Score Meter

        </h2>

        </div>

        """,

        unsafe_allow_html=True

        )




        gauge = go.Figure(

            go.Indicator(

                mode="gauge+number",

                value=ats_score,


                title={

                    "text":"ATS Match %"

                },


                gauge={


                    "axis":{

                        "range":[0,100]

                    },


                    "bar":{

                        "color":"#38bdf8"

                    }

                }

            )

        )




        gauge.update_layout(

            height=350,


            paper_bgcolor="rgba(0,0,0,0)",


            font={

                "color":"white",

                "size":18

            }

        )




        st.plotly_chart(

            gauge,

            use_container_width=True

        )





        st.divider()




        # ================= DOWNLOAD REPORT =================



        st.markdown(

        """
        <div class="hero-card">

        <h2>

        📥 Download AI Report

        </h2>

        </div>

        """,

        unsafe_allow_html=True

        )




        st.download_button(

            label="📥 Download Resume Analysis",

            data=result,

            file_name="AI_Resume_Report.txt",

            mime="text/plain",

            use_container_width=True

        )




        st.divider()




        # ================= AI CHATBOT =================



        st.markdown(

        """
        <div class="hero-card">


        <h2>

        🤖 Resume AI Assistant

        </h2>



        <p>

        Ask anything about your resume,
        skills and career improvement.

        </p>



        </div>

        """,

        unsafe_allow_html=True

        )





        # Previous chat messages


        for message in st.session_state.messages:


            with st.chat_message(

                message["role"]

            ):


                st.markdown(

                    message["content"]

                )




        question = st.chat_input(

            "Ask anything about your Resume..."

        )




        if question:



            st.session_state.messages.append(

                {

                    "role":"user",

                    "content":question

                }

            )



            with st.chat_message("user"):


                st.markdown(question)




            with st.spinner(

                "🤖 AI is thinking..."

            ):



                answer = chat_with_resume(

                    text,

                    question

                )




            st.session_state.messages.append(

                {

                    "role":"assistant",

                    "content":answer

                }

            )



            with st.chat_message("assistant"):


                st.markdown(answer)






# ================= CLEAR CHAT =================


if st.button(

    "🗑 Clear Chat"

):


    st.session_state.messages = []


    st.rerun()




# ================= FOOTER =================

st.markdown(
"""
<h3 style="text-align:center;color:#94a3b8;">
🤖 AI Resume Screening System
</h3>

<p style="text-align:center;color:#94a3b8;">
Built with Streamlit + AI + Machine Learning
</p>

<p style="text-align:center;color:#94a3b8;">
© 2026 Pragyan Yadav
</p>
""",
unsafe_allow_html=True
)