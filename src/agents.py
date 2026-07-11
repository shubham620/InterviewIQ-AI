from src.granite_client import generate_text


# ==================================================
# Agent 1: Resume Analysis Agent
# ==================================================

def analyze_resume(resume_text: str) -> str:
    """Analyze a candidate resume using IBM Granite."""

    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text is empty.")

    prompt = f"""
You are the Resume Analysis Agent for InterviewIQ AI.

Analyze the candidate resume for technical interview preparation.

Use only information available in the resume.
Do not invent information.

Return exactly these sections:

CANDIDATE SUMMARY:
Write a concise 3-4 line professional summary.

TECHNICAL SKILLS:
List technical skills found in the resume.

EDUCATION:
Summarize the educational background.

PROJECTS:
List important projects and briefly explain them.

EXPERIENCE:
Summarize internships or professional experience.
If none is present, write "No professional experience found."

STRENGTHS:
List the candidate's main strengths.

WEAK AREAS:
Identify areas the candidate should improve for technical interviews.

RESUME:
---------------- BEGIN RESUME ----------------

{resume_text}

----------------- END RESUME -----------------
"""

    return generate_text(prompt)


# ==================================================
# Agent 2: Job Description Analysis Agent
# ==================================================

def analyze_job_description(
    job_description: str,
    role: str,
    company: str
) -> str:
    """Analyze a job description using IBM Granite."""

    if not job_description or not job_description.strip():
        raise ValueError("Job description text is empty.")

    prompt = f"""
You are the Job Description Analysis Agent for InterviewIQ AI.

Analyze the following job description.

Use only information available in the job description.
Do not invent requirements.

TARGET ROLE:
{role}

TARGET COMPANY:
{company}

Return exactly these sections:

ROLE SUMMARY:
Briefly explain the role.

REQUIRED TECHNICAL SKILLS:
List the required technical skills.

REQUIRED SOFT SKILLS:
List required professional and soft skills.

KEY RESPONSIBILITIES:
List the main responsibilities.

IMPORTANT TECHNOLOGIES:
List programming languages, frameworks, libraries,
databases, cloud platforms, and tools mentioned.

INTERVIEW FOCUS AREAS:
List technical areas that should be tested during the interview.

JOB DESCRIPTION:
---------------- BEGIN JOB DESCRIPTION ----------------

{job_description}

----------------- END JOB DESCRIPTION -----------------
"""

    return generate_text(prompt)


# ==================================================
# Agent 3: Skill Gap Analysis Agent
# ==================================================

def analyze_skill_gap(
    resume_analysis: str,
    job_analysis: str,
    role: str
) -> str:
    """Compare candidate profile with job requirements."""

    if not resume_analysis or not resume_analysis.strip():
        raise ValueError("Resume analysis is empty.")

    if not job_analysis or not job_analysis.strip():
        raise ValueError("Job analysis is empty.")

    prompt = f"""
You are the Skill Gap Analysis Agent for InterviewIQ AI.

Compare the candidate profile with the target job requirements.

TARGET ROLE:
{role}

CANDIDATE ANALYSIS:
----------------
{resume_analysis}
----------------

JOB ANALYSIS:
----------------
{job_analysis}
----------------

Return exactly these sections:

MATCH SCORE:
Give a realistic compatibility score from 0 to 100.

MATCHED SKILLS:
List candidate skills that match the job requirements.

MISSING SKILLS:
List important job requirements not clearly supported
by the candidate resume.

CANDIDATE ADVANTAGES:
Explain the candidate's strongest advantages for the role.

HIGH PRIORITY IMPROVEMENTS:
List important areas the candidate should improve before the interview.

PREPARATION STRATEGY:
Give a short practical interview preparation strategy.

IMPORTANT RULES:

1. Do not invent candidate skills.
2. Use only the supplied analyses.
3. Keep the match score realistic.
4. Focus on interview preparation.
"""

    return generate_text(prompt)


# ==================================================
# Agent 4: Interview Generation Agent
# ==================================================

def generate_interview_questions(
    resume_analysis: str,
    job_analysis: str,
    skill_gap_analysis: str,
    role: str,
    company: str,
    experience: str
) -> str:
    """Generate personalized interview questions."""

    prompt = f"""
You are the Interview Generation Agent for InterviewIQ AI.

Create a personalized technical interview for the candidate.

TARGET ROLE:
{role}

TARGET COMPANY:
{company}

EXPERIENCE LEVEL:
{experience}

CANDIDATE ANALYSIS:
----------------
{resume_analysis}
----------------

JOB ANALYSIS:
----------------
{job_analysis}
----------------

SKILL GAP ANALYSIS:
----------------
{skill_gap_analysis}
----------------

Generate the interview using exactly these sections:

TECHNICAL QUESTIONS:
Generate 5 technical interview questions.

PROJECT-BASED QUESTIONS:
Generate 4 questions based on candidate projects or technologies.

SKILL GAP QUESTIONS:
Generate 3 questions testing missing or weak skills.

BEHAVIORAL QUESTIONS:
Generate 3 behavioral questions.

HR QUESTIONS:
Generate 3 personalized HR questions.

INTERVIEW STRATEGY:
Give 5 short practical interview tips.

IMPORTANT RULES:

1. Personalize the questions.
2. Use candidate projects where possible.
3. Match difficulty to experience level.
4. Do not invent candidate experience.
5. Avoid duplicate questions.
6. Do not provide answers.
"""

    return generate_text(prompt)


# ==================================================
# Agent 5: Answer Evaluation Agent
# ==================================================

def evaluate_interview_answer(
    question: str,
    candidate_answer: str,
    role: str,
    experience: str
) -> str:
    """
    Evaluate an interview answer using IBM Granite.
    """

    prompt = f"""
You are a strict professional technical interviewer and interview coach.

Evaluate the candidate's answer.

TARGET ROLE:
{role}

EXPERIENCE LEVEL:
{experience}

INTERVIEW QUESTION:
----------------
{question}
----------------

CANDIDATE ANSWER:
----------------
{candidate_answer}
----------------

Evaluate the answer using technical accuracy, relevance,
clarity, depth, and interview communication quality.

Return the evaluation using exactly these sections:

ANSWER SCORE:
Give a score from 0 to 10.
Use format: ANSWER SCORE: X/10

ANSWER QUALITY:
Choose one:
Poor
Needs Improvement
Average
Good
Excellent

STRENGTHS:
List the genuine strengths of the candidate's actual answer.

WEAKNESSES:
List weaknesses in the candidate's actual answer.

MISSING POINTS:
List important technical or communication points that
could have improved the answer.

IMPROVEMENT SUGGESTIONS:
Explain how the candidate should improve the answer.

IMPROVED SAMPLE ANSWER:
Write a better and interview-ready version of the answer.

INTERVIEWER VERDICT:
Give a short final assessment.

CRITICAL RULES:

1. Evaluate only the candidate's actual answer.

2. Do not assume that the candidate used a technology,
algorithm, dataset, framework, model, or technique unless
the candidate explicitly mentioned it.

3. Do not invent project implementation details.

4. Do not invent datasets.

5. Do not invent model architectures.

6. Do not invent accuracy, precision, recall, F1 score,
mAP, latency, or any other numerical result.

7. Do not invent achievements or experimental results.

8. In the IMPROVED SAMPLE ANSWER, preserve only facts
stated by the candidate.

9. If important technical information is missing, use
phrases such as:

"I would explain the specific algorithm used here."

or

"I should mention the evaluation metrics used in the project."

Do not fabricate the missing information.

10. The improved answer must help the candidate structure
their real experience honestly.

11. Be strict but constructive.

12. Do not reward vague technical claims.
"""

    return generate_text(prompt)

import json


# ==================================================
# Agent 6: Interactive Interview Question Agent
# ==================================================

def generate_interactive_questions(
    resume_analysis: str,
    job_analysis: str,
    skill_gap_analysis: str,
    role: str,
    company: str,
    experience: str
) -> list[dict]:
    """
    Generate structured interview questions for interactive mode.
    """

    prompt = f"""
You are the Interactive Interview Agent for InterviewIQ AI.

Create exactly 10 personalized interview questions.

TARGET ROLE:
{role}

TARGET COMPANY:
{company}

EXPERIENCE LEVEL:
{experience}

CANDIDATE ANALYSIS:
{resume_analysis}

JOB ANALYSIS:
{job_analysis}

SKILL GAP ANALYSIS:
{skill_gap_analysis}

Create:

- 4 technical questions
- 2 project-based questions
- 2 skill-gap questions
- 1 behavioral question
- 1 HR question

Return ONLY valid JSON.

Use exactly this format:

[
  {{
    "category": "Technical",
    "question": "Question text"
  }},
  {{
    "category": "Project",
    "question": "Question text"
  }}
]

IMPORTANT RULES:

1. Return exactly 10 questions.
2. Personalize questions using candidate information.
3. Do not provide answers.
4. Do not use markdown.
5. Do not write text before or after JSON.
"""

    response = generate_text(prompt)

    cleaned_response = response.strip()

    if cleaned_response.startswith("```json"):
        cleaned_response = cleaned_response[7:]

    if cleaned_response.startswith("```"):
        cleaned_response = cleaned_response[3:]

    if cleaned_response.endswith("```"):
        cleaned_response = cleaned_response[:-3]

    try:
        questions = json.loads(
            cleaned_response.strip()
        )

    except json.JSONDecodeError as error:
        raise ValueError(
            "Granite returned invalid question JSON."
        ) from error

    if not isinstance(questions, list):
        raise ValueError(
            "Question response must be a list."
        )

    if len(questions) != 10:
        raise ValueError(
            f"Expected 10 questions, received {len(questions)}."
        )

    for question in questions:

        if not isinstance(question, dict):
            raise ValueError(
                "Invalid question structure."
            )

        if "category" not in question:
            raise ValueError(
                "Question category is missing."
            )

        if "question" not in question:
            raise ValueError(
                "Question text is missing."
            )

    return questions


def generate_readiness_report(
    questions: list,
    feedback_history: list,
    scores: list,
    skill_gap_analysis: str,
    role: str,
    company: str,
    experience: str
) -> str:
    """
    Generate the final interview readiness and coaching report.
    """

    interview_history = []

    for index, question in enumerate(questions):

        feedback = (
            feedback_history[index]
            if index < len(feedback_history)
            else "No feedback available."
        )

        score = (
            scores[index]
            if index < len(scores)
            else 0
        )

        interview_history.append(
            f"""
QUESTION {index + 1}

CATEGORY:
{question.get("category", "Unknown")}

QUESTION:
{question.get("question", "")}

SCORE:
{score}/10

INTERVIEWER FEEDBACK:
{feedback}
"""
        )

    interview_history_text = "\n".join(
        interview_history
    )

    average_score = (
        sum(scores) / len(scores)
        if scores
        else 0
    )

    prompt = f"""
You are the Final Interview Readiness and Coaching Agent
for InterviewIQ AI.

Analyze the candidate's COMPLETE interview performance.

TARGET ROLE:
{role}

TARGET COMPANY:
{company}

EXPERIENCE LEVEL:
{experience}

NUMERICAL AVERAGE SCORE:
{average_score:.2f}/10

CANDIDATE-JOB SKILL GAP ANALYSIS:
----------------
{skill_gap_analysis}
----------------

COMPLETE INTERVIEW HISTORY:
----------------
{interview_history_text}
----------------

Generate a professional final interview readiness report.

Return exactly these sections:

OVERALL READINESS SCORE:
Give a score from 0 to 100.

READINESS LEVEL:
Choose exactly one:
Not Ready
Needs Significant Preparation
Developing
Interview Ready
Strong Candidate

TECHNICAL READINESS:
Evaluate technical knowledge, depth, and accuracy.

COMMUNICATION QUALITY:
Evaluate clarity, structure, confidence reflected in answers,
and ability to explain technical ideas.

STRONGEST INTERVIEW AREAS:
List the candidate's strongest demonstrated areas.

WEAKEST INTERVIEW AREAS:
List the weakest demonstrated areas.

SKILL GAP RISK:
Explain which job requirements may create interview risk.

ANSWER CONSISTENCY:
Evaluate whether performance was consistent across questions.

PRIORITY PREPARATION TOPICS:
List the most important topics the candidate should prepare.

7-DAY IMPROVEMENT PLAN:
Create a personalized seven-day interview preparation plan.
Write Day 1 through Day 7 separately.

FINAL INTERVIEWER VERDICT:
Give a professional final hiring-interview readiness assessment.

CRITICAL RULES:

1. Use only evidence from the interview feedback,
scores, and skill gap analysis.

2. Do not invent candidate skills.

3. Do not invent project implementation details.

4. Do not invent achievements, metrics, or experience.

5. Do not claim the candidate demonstrated something
unless supported by the interview evaluation.

6. The readiness score must reflect the actual interview
performance.

7. A low average score must not receive a high readiness score.

8. Be strict, constructive, and personalized.

9. Focus on the target role and company.

10. The seven-day plan must address the candidate's
actual weak areas.

11. Do not use generic motivational statements.

12. Do not provide a hiring guarantee.
"""

    return generate_text(prompt)