from flask import Flask, render_template, request, jsonify
from config import Config
from services.gemini_evaluator import evaluate_answer
import sqlite3
import uuid
import json

app = Flask(__name__)
app.config.from_object(Config)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/create-exam")
def create_exam():
    return render_template("create_exam.html")


@app.route("/add-questions")
def add_questions():
    return render_template("add_questions.html")


@app.route("/save-exam", methods=["POST"])
def save_exam():

    data = request.json

    title = data["title"]
    total_marks = data["totalMarks"]
    num_questions = data["numQuestions"]
    questions = data["questions"]

    exam_code = str(uuid.uuid4())[:8]

    conn = sqlite3.connect("instance/database.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO exams
        (title, total_marks, num_questions, exam_code)
        VALUES (?, ?, ?, ?)
    """, (
        title,
        total_marks,
        num_questions,
        exam_code
    ))

    exam_id = cursor.lastrowid

    for q in questions:

        cursor.execute("""
            INSERT INTO questions(
                exam_id,
                question_text,
                question_type,
                marks,
                options,
                correct_answer
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """, (
            exam_id,
            q["question"],
            q["type"],
            q["marks"],
            q.get("options", ""),
            q.get("correctAnswer", "")
            )
        )

    conn.commit()
    conn.close()

    return jsonify({
        "success": True,
        "exam_code": exam_code
    })


@app.route("/exam/<exam_code>")
def take_exam(exam_code):
    return render_template(
        "take_exam.html",
        exam_code=exam_code
    )


@app.route("/start-exam/<exam_code>")
def start_exam(exam_code):

    student_name = request.args.get(
        "student_name",
        ""
    )

    conn = sqlite3.connect("instance/database.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM exams WHERE exam_code=?",
        (exam_code,)
    )

    exam = cursor.fetchone()

    cursor.execute(
        "SELECT * FROM questions WHERE exam_id=?",
        (exam["id"],)
    )

    questions = cursor.fetchall()

    conn.close()

    formatted_questions = []

    for q in questions:

        q = dict(q)

        if q["question_type"] == "mcq":

            try:
                q["options"] = json.loads(
                    q["options"]
                )
            except:
                q["options"] = {}

        formatted_questions.append(q)

    return render_template(
        "exam_page.html",
        exam=exam,
        questions=formatted_questions,
        student_name=student_name
    )

@app.route(
    "/submit-exam/<exam_code>",
    methods=["POST"]
)
def submit_exam(exam_code):

    data = request.json

    student_name = data["student_name"]
    answers = data["answers"]

    conn = sqlite3.connect(
        "instance/database.db"
    )

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM exams WHERE exam_code=?",
        (exam_code,)
    )

    exam = cursor.fetchone()

    for answer in answers:

        cursor.execute("""
            INSERT INTO student_answers(
                exam_id,
                student_name,
                question_id,
                answer
            )
            VALUES (?, ?, ?, ?)
        """, (
            exam["id"],
            student_name,
            answer["question_id"],
            answer["answer"]
        ))

    conn.commit()
    conn.close()

    return jsonify({
    "redirect":
    f"/evaluate/{exam_code}/{student_name}"
})

@app.route("/evaluate/<exam_code>/<student_name>")
def evaluate_exam(exam_code, student_name):

    import re

    conn = sqlite3.connect("instance/database.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # ---------------- Get Exam ----------------
    cursor.execute(
        "SELECT * FROM exams WHERE exam_code=?",
        (exam_code,)
    )
    exam = cursor.fetchone()

    # ---------------- Get Questions + Answers ----------------
    cursor.execute("""
        SELECT
            q.*,
            sa.answer AS student_answer
        FROM questions q
        LEFT JOIN student_answers sa
        ON q.id = sa.question_id
        WHERE q.exam_id=?
        AND sa.student_name=?
    """, (
        exam["id"],
        student_name
    ))

    questions = cursor.fetchall()

    results = []
    total_score = 0
    max_marks = 0

    # ---------------- Evaluation Loop ----------------
    for q in questions:

        score = 0
        feedback = ""
        student_answer_text = ""

        max_marks += q["marks"]

        # ================= MCQ =================
        if q["question_type"] == "mcq":

            options = json.loads(q["options"])

            student_option = str(
                q["student_answer"]
            ).strip()

            correct_option = str(
                q["correct_answer"]
            ).strip()

            student_answer_text = (
                f"{student_option}. "
                f"{options.get(student_option, '')}"
            )

            correct_answer_text = (
                f"{correct_option}. "
                f"{options.get(correct_option, '')}"
            )

            if student_option == correct_option:

                score = q["marks"]

                feedback = (
                    "✅ CORRECT ANSWER\n\n"
                )

            else:

                feedback = (
                    "❌ WRONG ANSWER\n\n"
                    f"Correct Answer:\n"
                    f"{correct_answer_text}"
                )

        # ================= DESCRIPTIVE =================
        else:

            student_answer = (
                q["student_answer"] or ""
            ).strip()

            # Handle Empty Answers
            if not student_answer:

                score = 0

                feedback = """
Strengths:
- No answer provided.

Weaknesses:
- Question was left unanswered.

Feedback:
The student did not attempt this question.
"""

            else:

                try:

                    gemini_result = evaluate_answer(
                        q["question_text"],
                        student_answer,
                        q["marks"]
                    )
                    feedback = re.sub(
                        r"Score:\s*\d+(?:\.\d+)?/\d+\s*",
                        "",
                        gemini_result,
                        count=1
                    ).strip()

                    # Extract score safely
                    match = re.search(
                        r"Score:\s*(\d+(?:\.\d+)?)",
                        gemini_result
                    )

                    if match:
                        score = float(
                            match.group(1)
                        )
                    else:
                        score = 0

                except Exception as e:

                    feedback = """
Strengths:
- Evaluation failed.

Weaknesses:
- Gemini evaluation error.

Feedback:
AI evaluation service is temporarily unavailable.
"""

                    score = 0

            student_answer_text = student_answer

        # ---------------- Accumulate ----------------
        total_score += score

        results.append({
            "question": q["question_text"],
            "student_answer": student_answer_text,
            "marks": q["marks"],
            "score": score,
            "feedback": feedback
        })

    conn.close()

    percentage = (
        round((total_score / max_marks) * 100, 2)
        if max_marks > 0
        else 0
    )

    conn.close()

    percentage = round((total_score / max_marks) * 100, 2) if max_marks > 0 else 0

    return render_template(
        "evaluation.html",
        student_name=student_name,
        exam=exam,
        results=results,
        total_score=total_score,
        max_marks=max_marks,
        percentage=percentage
    )

if __name__ == "__main__":
    app.run(debug=True)