import json
from services.report_service import ReportService
from storage.sessions import session_storage
from services.ai_service import AIService

MAX_QUESTIONS = 3


class InterviewService:

    def __init__(self):
        self.ai = AIService()
        self.report_service = ReportService()

    # -----------------------------
    # First Question
    # -----------------------------
    def generate_first_question(self, candidate: dict):

        prompt = f"""
You are a professional technical interviewer.

Candidate Name: {candidate.get("name")}
Career Domain: {candidate.get("career_domain")}
Experience Level: {candidate.get("experience_level")}

Skills:
{candidate.get("skills")}

Projects:
{candidate.get("projects")}

Generate ONE friendly opening interview question.

Return ONLY the question.
"""

        return self.ai.generate(prompt)

    # -----------------------------
    # Start Interview
    # -----------------------------
    def start_interview(self, candidate):

        session_id = session_storage.create_session(candidate)

        question = self.generate_first_question(candidate)

        session = session_storage.get_session(session_id)

        session["history"].append({
            "question": question,
            "answer": None,
            "score": None,
            "feedback": None
        })

        session_storage.update_session(session_id, session)

        return {
            "session_id": session_id,
            "question_number": 1,
            "question": question
        }

    # -----------------------------
    # Evaluate Answer
    # -----------------------------
    def evaluate_answer(self, question: str, answer: str):

        prompt = f"""
You are a senior technical interviewer.

Question:
{question}

Candidate Answer:
{answer}

Evaluate the answer fairly.

Scoring Guide:
10 = Outstanding
8-9 = Strong answer
6-7 = Good understanding
4-5 = Basic understanding
2-3 = Weak answer
0-1 = Incorrect answer

Return ONLY valid JSON.

{{
    "score": 0,
    "feedback": "",
    "strengths": [],
    "improvements": []
}}
"""

        response = self.ai.generate(prompt)

        response = (
            response
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        return json.loads(response)

    # -----------------------------
    # Next Question
    # -----------------------------
    def generate_next_question(self, candidate, history):

        prompt = f"""
You are conducting a technical interview.

Candidate Profile:
{candidate}

Previous Interview History:
{history}

Generate the NEXT interview question.

Rules:
- Ask only ONE question.
- Don't repeat previous questions.
- Increase difficulty gradually.
- Refer to previous answers if appropriate.

Return ONLY the question.
"""

        return self.ai.generate(prompt)

    # -----------------------------
    # Submit Answer
    # -----------------------------
    def submit_answer(self, session_id: str, answer: str):

        session = session_storage.get_session(session_id)

        if session is None:
            raise ValueError("Invalid session ID")

        current = session["history"][-1]

        evaluation = self.evaluate_answer(
            current["question"],
            answer
        )

        current["answer"] = answer
        current["score"] = evaluation["score"]
        current["feedback"] = evaluation["feedback"]

        # Stop after 5 questions
        if len(session["history"]) >= MAX_QUESTIONS:

            report = self.generate_final_report(session)
            pdf_path = self.report_service.generate_pdf(session,report)
            session["report"] = report
            session["pdf_path"] = pdf_path  
            session_storage.update_session(session_id, session)

            return {
                "success": True,
                "interview_completed": True,
                "report": report,
                "pdf_path": pdf_path
            }

        # Increment ONLY ONCE
        session["question_number"] += 1

        next_question = self.generate_next_question(
            session["candidate"],
            session["history"]
        )

        session["history"].append({
            "question": next_question,
            "answer": None,
            "score": None,
            "feedback": None
        })

        session_storage.update_session(session_id, session)

        return {
            "interview_completed": False,
            "question_number": session["question_number"],
            "evaluation": evaluation,
            "next_question": next_question
        }

    # -----------------------------
    # Final Report
    # -----------------------------
    def generate_final_report(self, session):

        prompt = f"""
You are a senior technical interviewer.

Candidate Profile:
{session["candidate"]}

Interview History:
{session["history"]}

Create a final interview report.

Return ONLY valid JSON.

{{
    "overall_score": 0,
    "communication": 0,
    "technical_knowledge": 0,
    "problem_solving": 0,
    "confidence": 0,
    "strengths": [],
    "areas_for_improvement": [],
    "summary": "",
    "recommendation": ""
}}
"""

        response = self.ai.generate(prompt)

        response = (
            response
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        return json.loads(response)