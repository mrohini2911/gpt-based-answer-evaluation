CREATE TABLE IF NOT EXISTS exams(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    total_marks INTEGER,
    num_questions INTEGER,
    exam_code TEXT
);

CREATE TABLE IF NOT EXISTS questions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    exam_id INTEGER,
    question_text TEXT,
    question_type TEXT,
    marks INTEGER,
    options TEXT,
    correct_answer TEXT
);

CREATE TABLE IF NOT EXISTS student_answers(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    exam_id INTEGER,
    student_name TEXT,
    question_id INTEGER,
    answer TEXT
);
