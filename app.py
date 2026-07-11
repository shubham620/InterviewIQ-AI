import re

import streamlit as st

from src.resume_parser import extract_resume_text
from src.job_parser import extract_job_text
from src.agents import (
    analyze_resume,
    analyze_job_description,
    analyze_skill_gap,
    generate_interactive_questions,
    evaluate_interview_answer,
    generate_readiness_report,
)


# ==================================================
# Page Configuration
# ==================================================

st.set_page_config(
    page_title="InterviewIQ AI",
    page_icon="🎯",
    layout="wide",
)


# ==================================================
# Session State
# ==================================================

default_state = {
    "interview_ready": False,
    "questions": [],
    "current_question": 0,
    "scores": [],
    "feedback_history": [],
    "current_feedback": "",
    "question_answered": False,
    "resume_analysis": "",
    "job_analysis": "",
    "skill_gap_analysis": "",
    "readiness_report": "",
    "role": "",
    "company": "",
    "experience": "",
}

for key, value in default_state.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==================================================
# Helper Functions
# ==================================================

def extract_score(feedback: str) -> float:
    """
    Extract interview answer score from Granite feedback.
    """

    patterns = [
        r"ANSWER SCORE:\s*(\d+(?:\.\d+)?)",
        r"ANSWER SCORE\s*\n\s*(\d+(?:\.\d+)?)",
        r"(\d+(?:\.\d+)?)\s*/\s*10",
    ]

    for pattern in patterns:
        match = re.search(
            pattern,
            feedback,
            re.IGNORECASE,
        )

        if match:
            score = float(match.group(1))
            return min(max(score, 0), 10)

    return 0.0


def reset_interview() -> None:
    """
    Reset complete interview session.
    """

    keys_to_reset = [
        "interview_ready",
        "questions",
        "current_question",
        "scores",
        "feedback_history",
        "current_feedback",
        "question_answered",
        "resume_analysis",
        "job_analysis",
        "skill_gap_analysis",
        "readiness_report",
        "role",
        "company",
        "experience",
    ]

    for key in keys_to_reset:
        st.session_state[key] = default_state[key]

    answer_keys = [
        key
        for key in st.session_state.keys()
        if isinstance(key, str)
        and key.startswith("answer_")
    ]

    for key in answer_keys:
        del st.session_state[key]
# ==================================================
# Sidebar
# ==================================================

with st.sidebar:

    st.title("🎯 InterviewIQ AI")

    st.caption(
        "Agentic AI Interview Preparation Platform"
    )

    st.markdown("---")

    st.subheader("🤖 AI Architecture")

    st.write("🧠 Agent 1 — Resume Intelligence")
    st.write("💼 Agent 2 — Job Analysis")
    st.write("🎯 Agent 3 — Skill Gap Detection")
    st.write("📝 Agent 4 — Interview Question Generation")
    st.write("📊 Agent 5 — Answer Evaluation")
    st.write("🎤 Agent 6 — Interactive Interview")
    st.write("📈 Agent 7 — Readiness Intelligence")

    st.markdown("---")

    st.caption("AI Model")
    st.write("IBM Granite 4 H Small")

    st.caption("AI Platform")
    st.write("IBM watsonx.ai")

    st.caption("Cloud")
    st.write("IBM Cloud")

    st.markdown("---")

    st.caption(
        "Designed & Developed by Shubham Raj"
    )


# ==================================================
# Header
# ==================================================

st.title("🎯 InterviewIQ AI")

st.subheader(
    "Your Personal Agentic AI Interview Coach "
    "powered by IBM Granite"
)

st.caption(
    "Resume Intelligence • Job Analysis • "
    "Skill Gap Detection • Adaptive Interview • "
    "AI Evaluation • Readiness Intelligence"
)

st.markdown("---")


# ==================================================
# Interview Setup
# ==================================================

if not st.session_state.interview_ready:

    st.header("🚀 Start Your AI Interview")

    st.write(
        "Upload your resume and target job description. "
        "The agentic AI pipeline will analyze your profile "
        "and create a personalized technical interview."
    )

    col1, col2 = st.columns(2)

    with col1:

        resume = st.file_uploader(
            "📄 Upload Resume (PDF)",
            type=["pdf"],
        )

    with col2:

        jd = st.file_uploader(
            "📑 Upload Job Description",
            type=["pdf", "txt"],
        )

    st.markdown("### 🎯 Interview Configuration")

    col1, col2, col3 = st.columns(3)

    with col1:

        role = st.selectbox(
            "Target Role",
            [
                "AI Engineer",
                "Machine Learning Engineer",
                "Software Engineer",
                "Data Scientist",
                "Backend Developer",
                "Frontend Developer",
                "DevOps Engineer",
            ],
        )

    with col2:

        company = st.selectbox(
            "Target Company",
            [
                "General",
                "Google",
                "Microsoft",
                "Amazon",
                "IBM",
                "Meta",
                "TCS",
                "Infosys",
                "Accenture",
            ],
        )

    with col3:

        experience = st.selectbox(
            "Experience Level",
            [
                "Fresher",
                "0-1 Years",
                "1-3 Years",
                "3-5 Years",
                "5+ Years",
            ],
        )

    st.markdown("---")

    if st.button(
        "🚀 Start AI Interview",
        type="primary",
        use_container_width=True,
    ):

        if not resume:

            st.error(
                "Please upload your resume."
            )

        elif not jd:

            st.error(
                "Please upload a job description."
            )

        else:

            try:

                resume_text = extract_resume_text(
                    resume
                )

                job_text = extract_job_text(
                    jd
                )

                with st.status(
                    "🤖 Agentic AI pipeline is working...",
                    expanded=True,
                ) as status:

                    st.write(
                        "🧠 Agent 1: Analyzing candidate resume..."
                    )

                    resume_analysis = analyze_resume(
                        resume_text
                    )

                    st.write(
                        "💼 Agent 2: Understanding job requirements..."
                    )

                    job_analysis = analyze_job_description(
                        job_text,
                        role,
                        company,
                    )

                    st.write(
                        "🎯 Agent 3: Detecting candidate-job skill gaps..."
                    )

                    skill_gap_analysis = analyze_skill_gap(
                        resume_analysis,
                        job_analysis,
                        role,
                    )

                    st.write(
                        "📝 Agent 4: Generating personalized "
                        "interview questions..."
                    )

                    questions = generate_interactive_questions(
                        resume_analysis,
                        job_analysis,
                        skill_gap_analysis,
                        role,
                        company,
                        experience,
                    )

                    st.write(
                        "🎤 Agent 6: Preparing interactive "
                        "interview session..."
                    )

                    status.update(
                        label="✅ Personalized AI interview is ready!",
                        state="complete",
                        expanded=False,
                    )

                if not questions:

                    raise ValueError(
                        "Interview question generation returned no questions."
                    )

                st.session_state.resume_analysis = (
                    resume_analysis
                )

                st.session_state.job_analysis = (
                    job_analysis
                )

                st.session_state.skill_gap_analysis = (
                    skill_gap_analysis
                )

                st.session_state.questions = questions

                st.session_state.role = role
                st.session_state.company = company
                st.session_state.experience = experience

                st.session_state.current_question = 0
                st.session_state.scores = []
                st.session_state.feedback_history = []
                st.session_state.current_feedback = ""
                st.session_state.question_answered = False
                st.session_state.readiness_report = ""

                st.session_state.interview_ready = True

                st.rerun()

            except Exception as error:

                st.error(
                    "Unable to prepare the AI interview."
                )

                st.exception(error)


# ==================================================
# Interactive Interview
# ==================================================

else:

    questions = st.session_state.questions

    question_index = (
        st.session_state.current_question
    )

    total_questions = len(questions)


    # ==================================================
    # Interview Completed
    # ==================================================

    if question_index >= total_questions:

        st.success(
            "🎉 AI Interview Completed Successfully!"
        )

        st.header(
            "📊 Interview Performance Dashboard"
        )

        scores = st.session_state.scores

        average_score = (
            sum(scores) / len(scores)
            if scores
            else 0.0
        )

        readiness_percentage = (
            average_score / 10
        ) * 100


        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Questions Completed",
            len(scores),
        )

        col2.metric(
            "Average Score",
            f"{average_score:.1f}/10",
        )

        col3.metric(
            "Interview Readiness",
            f"{readiness_percentage:.0f}%",
        )

        if average_score >= 8:

            readiness_level = "Excellent"

        elif average_score >= 6:

            readiness_level = "Good"

        elif average_score >= 4:

            readiness_level = "Developing"

        else:

            readiness_level = "Needs Preparation"

        col4.metric(
            "Readiness Level",
            readiness_level,
        )


        st.markdown("---")


        # ==================================================
        # Performance Verdict
        # ==================================================

        if average_score >= 8:

            st.success(
                "🌟 Excellent interview readiness. "
                "You demonstrated strong technical communication "
                "and interview performance."
            )

        elif average_score >= 6:

            st.info(
                "👍 Good interview readiness. "
                "Focus on the identified improvement areas "
                "before your real interview."
            )

        elif average_score >= 4:

            st.warning(
                "📚 Moderate interview readiness. "
                "Focused technical preparation and structured "
                "answer practice are recommended."
            )

        else:

            st.error(
                "⚠️ Significant preparation is recommended. "
                "Review technical fundamentals and practice "
                "explaining project decisions clearly."
            )


        # ==================================================
        # Question Score Analysis
        # ==================================================

        st.subheader(
            "📈 Question-by-Question Performance"
        )

        for index, score in enumerate(scores):

            category = questions[index].get(
                "category",
                "Technical",
            )

            st.write(
                f"**Question {index + 1} "
                f"• {category} • {score:.1f}/10**"
            )

            st.progress(
                min(max(score / 10, 0.0), 1.0)
            )


        st.markdown("---")


        # ==================================================
        # Agent 7 - Readiness Intelligence
        # ==================================================

        st.header(
            "🧠 Agent 7 — AI Interview Readiness Intelligence"
        )

        st.write(
            "IBM Granite is combining your resume profile, "
            "job requirements, skill gaps, interview scores, "
            "and detailed answer feedback."
        )


        if not st.session_state.readiness_report:

            try:

                with st.spinner(
                    "Agent 7 is generating your personalized "
                    "readiness report and preparation strategy..."
                ):

                    readiness_report = generate_readiness_report(
                        st.session_state.resume_analysis,
                        st.session_state.job_analysis,
                        st.session_state.skill_gap_analysis,
                        st.session_state.feedback_history,
                        st.session_state.scores,
                        st.session_state.role,
                        st.session_state.company,
                    )

                st.session_state.readiness_report = (
                    readiness_report
                )

            except Exception as error:

                st.error(
                    "Unable to generate the AI readiness report."
                )

                st.exception(error)


        if st.session_state.readiness_report:

            st.success(
                "📈 Personalized interview readiness report generated!"
            )

            st.markdown(
                st.session_state.readiness_report
            )


        st.markdown("---")


        # ==================================================
        # Supporting AI Analysis
        # ==================================================

        st.subheader(
            "🔍 Supporting AI Intelligence"
        )

        with st.expander(
            "🎯 Candidate–Job Skill Gap Analysis"
        ):

            st.markdown(
                st.session_state.skill_gap_analysis
            )


        with st.expander(
            "🧠 Resume Intelligence"
        ):

            st.markdown(
                st.session_state.resume_analysis
            )


        with st.expander(
            "💼 Job Requirement Intelligence"
        ):

            st.markdown(
                st.session_state.job_analysis
            )


        with st.expander(
            "📋 Detailed Interview Feedback"
        ):

            for index, feedback in enumerate(
                st.session_state.feedback_history
            ):

                st.markdown(
                    f"### Question {index + 1}"
                )

                st.markdown(
                    feedback
                )

                st.markdown("---")


        st.markdown("---")


        if st.button(
            "🔄 Start New AI Interview",
            type="primary",
            use_container_width=True,
        ):

            reset_interview()

            st.rerun()


    # ==================================================
    # Active Interview
    # ==================================================

    else:

        current_question = questions[
            question_index
        ]

        progress = (
            question_index / total_questions
        )

        st.progress(progress)

        st.caption(
            f"Interview Progress • "
            f"Question {question_index + 1} "
            f"of {total_questions}"
        )


        col1, col2 = st.columns(
            [3, 1]
        )

        with col1:

            st.header(
                "🎤 AI Interview Question"
            )

        with col2:

            st.info(
                current_question.get(
                    "category",
                    "Technical",
                )
            )


        st.markdown(
            f"### {current_question['question']}"
        )


        st.markdown("---")


        answer_key = (
            f"answer_{question_index}"
        )

        candidate_answer = st.text_area(
            "✍️ Your Interview Answer",
            key=answer_key,
            height=220,
            placeholder=(
                "Answer naturally as if you are speaking "
                "to a real technical interviewer. Explain your "
                "approach, decisions, challenges, and results."
            ),
            disabled=(
                st.session_state.question_answered
            ),
        )


        if not st.session_state.question_answered:

            if st.button(
                "🧠 Submit Answer for AI Evaluation",
                type="primary",
                use_container_width=True,
            ):

                if not candidate_answer.strip():

                    st.warning(
                        "Please write your answer first."
                    )

                else:

                    try:

                        with st.spinner(
                            "Agent 5 is evaluating technical depth, "
                            "clarity, relevance, and answer quality..."
                        ):

                            feedback = evaluate_interview_answer(
                                current_question["question"],
                                candidate_answer,
                                st.session_state.role,
                                st.session_state.experience,
                            )


                        score = extract_score(
                            feedback
                        )


                        st.session_state.scores.append(
                            score
                        )

                        st.session_state.feedback_history.append(
                            feedback
                        )

                        st.session_state.current_feedback = (
                            feedback
                        )

                        st.session_state.question_answered = True

                        st.rerun()


                    except Exception as error:

                        st.error(
                            "Answer evaluation failed."
                        )

                        st.exception(error)


        # ==================================================
        # AI Feedback
        # ==================================================

        if st.session_state.question_answered:

            st.markdown("---")

            st.header(
                "📊 AI Interviewer Feedback"
            )

            current_score = (
                st.session_state.scores[-1]
            )


            col1, col2 = st.columns(
                [1, 3]
            )

            with col1:

                st.metric(
                    "Answer Score",
                    f"{current_score:.1f}/10",
                )

            with col2:

                if current_score >= 8:

                    st.success(
                        "🌟 Strong interview answer"
                    )

                elif current_score >= 6:

                    st.info(
                        "👍 Good answer with improvement potential"
                    )

                elif current_score >= 4:

                    st.warning(
                        "📚 Answer needs more technical depth"
                    )

                else:

                    st.error(
                        "⚠️ Significant answer improvement required"
                    )


            st.markdown(
                st.session_state.current_feedback
            )


            if st.button(
                "➡️ Next Interview Question",
                type="primary",
                use_container_width=True,
            ):

                st.session_state.current_question += 1

                st.session_state.current_feedback = ""

                st.session_state.question_answered = False

                st.rerun()


# ==================================================
# Professional Footer
# ==================================================

# ==================================================
# Professional Footer
# ==================================================

st.markdown("---")

footer_html = """
<div style="text-align: center; padding: 35px 15px; opacity: 0.90;">
<h2>🎯 InterviewIQ AI</h2>

<p style="font-size: 17px;">
Agentic AI Interview Preparation & Candidate Readiness Platform
</p>

<p>
Powered by <b>IBM Granite</b> •
<b>IBM watsonx.ai</b> •
<b>IBM Cloud</b>
</p>

<br>

<p style="font-size: 16px;">
<b>Designed & Developed by Shubham Raj</b>
</p>

<p>
B.Tech in Computer Science & Engineering<br>
Specialization in Artificial Intelligence & Machine Learning
</p>

<p>
<b>Manipal University Jaipur</b>
</p>

<br>

<p style="font-size: 13px; max-width: 750px; margin: auto;">
InterviewIQ AI is an agentic AI system designed to deliver
personalized, evidence-based and adaptive interview preparation
through intelligent candidate analysis, job understanding,
skill-gap detection and AI-driven interview evaluation.
</p>

<br>

<p style="font-size: 12px; opacity: 0.65;">
© 2026 InterviewIQ AI •
Designed and Developed by Shubham Raj •
All Rights Reserved
</p>
</div>
"""

st.markdown(
    footer_html,
    unsafe_allow_html=True,
)