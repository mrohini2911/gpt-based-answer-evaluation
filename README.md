# GPT-Based Answer Evaluation System

## Overview

The GPT-Based Answer Evaluation System is an AI-powered web application developed using Flask, SQLite, and Google Gemini AI. The system allows instructors to create examinations containing descriptive and multiple-choice questions, while students can attempt exams online using a unique exam code.

The application automatically evaluates descriptive answers using Gemini AI and grades MCQ answers based on predefined correct answers. It generates detailed feedback, strengths, weaknesses, question-wise scores, and overall performance reports.

This project is designed to reduce manual grading effort and provide consistent, intelligent, and automated assessment of student responses.

---

## Features

### Exam Management
- Create custom exams
- Generate unique exam codes
- Add multiple questions
- Assign marks for each question
- Support for descriptive and MCQ questions

### Student Examination
- Enter student name
- Access exams using exam code
- Submit answers online
- User-friendly exam interface

### AI-Based Evaluation
- Automated descriptive answer evaluation
- Gemini AI integration
- Question-wise scoring
- Strength identification
- Weakness identification
- Personalized feedback generation

### MCQ Evaluation
- Automatic answer checking
- Instant scoring
- Correct answer validation

### Result Generation
- AI Evaluation Report
- Question-wise marks
- Total score calculation
- Percentage calculation
- Detailed feedback display

### Error Handling
- Empty answer handling
- Invalid answer handling
- AI service exception handling
- Missing response validation

---

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Google Gemini API
- Jinja2 Templates

---

## Project Structure

```text
gpt-based-answer-evaluation/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── instance/
│   └── database.db
│
├── services/
│   └── gemini_evaluator.py
│
├── templates/
│   ├── index.html
│   ├── create_exam.html
│   ├── add_questions.html
│   ├── take_exam.html
│   ├── exam_page.html
│   └── evaluation.html
│
└── static/
    ├── css/
    └── js/
```

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/your-username/gpt-based-answer-evaluation.git
```

### 2. Open Project Folder

```bash
cd gpt-based-answer-evaluation
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### 5. Install Required Packages

```bash
pip install -r requirements.txt
```

---

## Configure Gemini API

Open:

```python
services/gemini_evaluator.py
```

Replace:

```python
API_KEY = "YOUR_API_KEY"
```

with your Gemini API Key.

---

## Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## Functionalities

### Create Exam

- Enter exam details
- Define total marks
- Add number of questions
- Generate exam code automatically

### Add Questions

#### Descriptive Questions

- Question text
- Mark allocation
- AI evaluation support

#### MCQ Questions

- Multiple options
- Correct answer selection
- Automatic grading

### Student Exam Portal

- Enter student name
- Join using exam code
- Attempt all questions
- Submit responses

### AI Evaluation

For descriptive questions:

- Analyze answer quality
- Compare relevance to question
- Assign marks
- Generate strengths
- Generate weaknesses
- Generate feedback

### Report Generation

Displays:

- Student name
- Question-wise answers
- AI evaluation
- Marks obtained
- Total score
- Percentage

---

## Sample Output

### Descriptive Question

```text
Question: What is Machine Learning?

Score: 2/8

Strengths:
- Correctly identifies ML as a subset of AI.

Weaknesses:
- Lacks explanation of learning from data.
- Missing examples and details.

Feedback:
Basic understanding is present, but the answer lacks depth and completeness.
```

### MCQ Question

```text
Question: Which is a supervised learning algorithm?

Answer:
Linear Regression

Result:
✅ Correct Answer

Score: 2/2
```

---

## Evaluation Logic

### Descriptive Questions

The system evaluates:

- Accuracy
- Relevance
- Completeness
- Concept Understanding
- Explanation Quality

### MCQ Questions

| Student Answer | Result |
|---------------|---------|
| Correct Option | Full Marks |
| Incorrect Option | Zero Marks |

---

## Edge Cases Handled

- Empty answers
- Very short answers
- Incorrect MCQ responses
- Missing submissions
- AI evaluation failures
- Invalid exam codes
- Partial answer attempts

---

## Future Improvements

- Student authentication system
- Instructor dashboard
- PDF report generation
- Export results to Excel
- Result analytics dashboard
- Database-backed user accounts
- Email result notifications
- Cloud deployment

---

## Use Cases

- Educational institutions
- Online examinations
- Assignment evaluation
- Practice tests
- Recruitment assessments
- Certification examinations
- Training and learning platforms

---