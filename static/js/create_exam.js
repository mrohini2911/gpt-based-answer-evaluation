function goToQuestions() {

    const title =
        document.getElementById("title").value;

    const totalMarks =
        document.getElementById("total_marks").value;

    const numQuestions =
        document.getElementById("num_questions").value;

    if (!title || !totalMarks || !numQuestions) {
        alert("Please fill all fields");
        return;
    }

    localStorage.setItem("title", title);
    localStorage.setItem("totalMarks", totalMarks);
    localStorage.setItem("numQuestions", numQuestions);

    window.location.href = "/add-questions";
}