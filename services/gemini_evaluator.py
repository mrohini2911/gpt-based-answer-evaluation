from google import genai

API_KEY = "YOUR_API_KEY"

client = genai.Client(api_key=API_KEY)


def evaluate_answer(question, student_answer, marks):

    prompt = f"""
You are an expert examiner.

Question:
{question}

Student Answer:
{student_answer}

Maximum Marks:
{marks}

Evaluation Rules:
1. Award marks fairly based on correctness and completeness.
2. Give partial marks if the core concept is correct.
3. If the answer is empty, award 0 marks.
4. Mention both strengths and weaknesses.
5. Provide a short overall feedback summary.
6. Penalize very short answers that lack explanation.
7. Score must never exceed {marks}.
8. For descriptive questions, evaluate based on accuracy, completeness, and relevance to the question.

Return EXACTLY in this format:

Strengths:
- point 1
- point 2

Weaknesses:
- point 1
- point 2

Feedback:
Short overall evaluation summary.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text