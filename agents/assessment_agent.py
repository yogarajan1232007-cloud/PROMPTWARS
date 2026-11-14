import json
import random

from pathlib import Path

from database.db import SessionLocal
from database.models import Assessment, Learner


class AssessmentAgent:

    def __init__(self):

        self.data_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "assessments.json"
        )

        with open(self.data_path, "r", encoding="utf-8") as file:
            self.question_bank = json.load(file)

    # =========================================
    # GET AVAILABLE SKILLS
    # =========================================

    def get_available_skills(self):

        return list(self.question_bank.keys())

    # =========================================
    # GET QUESTIONS
    # =========================================

    def get_questions(
        self,
        skill,
        difficulty="Beginner",
        count=5
    ):

        if skill not in self.question_bank:
            raise ValueError("Skill not available.")

        if difficulty not in self.question_bank[skill]:
            raise ValueError("Invalid difficulty level.")

        if count <= 0:
            raise ValueError("Question count must be positive.")

        questions = self.question_bank[skill][difficulty]

        selected = random.sample(
            list(enumerate(questions)),
            min(count, len(questions))
        )

        # Preserve original question IDs.
        # Never expose answer keys to the frontend.
        return [
            {
                "id": original_index,
                "question": item["question"],
                "options": item["options"]
            }
            for original_index, item in selected
        ]

    # =========================================
    # EVALUATE ANSWERS
    # =========================================

    def evaluate_answers(
        self,
        skill,
        difficulty,
        questions,
        answers
    ):

        if not questions:
            raise ValueError("No questions submitted.")

        if len(answers) != len(questions):
            raise ValueError("Answer count mismatch.")

        if skill not in self.question_bank:
            raise ValueError("Skill not available.")

        if difficulty not in self.question_bank[skill]:
            raise ValueError("Invalid difficulty.")

        correct_count = 0
        feedback = []

        bank = self.question_bank[skill][difficulty]

        for question, answer in zip(questions, answers):

            question_index = question["id"]

            if not isinstance(question_index, int):
                raise ValueError("Invalid question identifier.")

            if question_index < 0 or question_index >= len(bank):
                raise ValueError("Invalid question identifier.")

            original = bank[question_index]

            if not isinstance(answer, int):
                raise ValueError("Invalid answer.")

            if answer < 0 or answer >= len(original["options"]):
                raise ValueError("Answer option out of range.")

            is_correct = answer == original["answer"]

            if is_correct:
                correct_count += 1

            feedback.append({
                "question": original["question"],
                "correct": is_correct,
                "explanation": original["explanation"]
            })

        total = len(questions)

        percentage = round(
            correct_count / total * 100,
            2
        )

        return {
            "skill": skill,
            "difficulty": difficulty,
            "correct_answers": correct_count,
            "total_questions": total,
            "score": percentage,
            "feedback": feedback
        }

    # =========================================
    # SAVE ASSESSMENT RESULT
    # =========================================

    def save_result(self, learner_id, result):

        db = SessionLocal()

        try:

            learner = db.query(Learner).filter(
                Learner.id == learner_id
            ).first()

            if learner is None:
                raise ValueError("Learner not found.")

            assessment = Assessment(
                learner_id=learner_id,
                skill_name=result["skill"],
                score=result["score"],
                total_marks=100,
                difficulty=result["difficulty"],
                feedback=json.dumps(
                    result["feedback"],
                    ensure_ascii=False
                )
            )

            db.add(assessment)
            db.commit()
            db.refresh(assessment)

            return assessment.id

        except Exception:

            db.rollback()
            raise

        finally:

            db.close()