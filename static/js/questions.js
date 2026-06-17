const container =
document.getElementById("questionsContainer");

const totalQuestions =
parseInt(localStorage.getItem("numQuestions"));

for (let i = 1; i <= totalQuestions; i++) {

    container.innerHTML += `

    <hr>

    <h3>Question ${i}</h3>

    <label>Question Text</label>
    <input id="question_${i}" type="text" placeholder="Enter Question">

    <label>Marks</label>
    <input id="marks_${i}" type="number" placeholder="Enter Marks">

    <label>Question Type</label>
    <select id="type_${i}" onchange="toggleFields(${i})">

        <option value="descriptive">Descriptive</option>
        <option value="mcq">MCQ</option>

    </select>

    <div id="extra_${i}"></div>

    `;

    toggleFields(i);
}

function toggleFields(i) {

    const type =
    document.getElementById(`type_${i}`).value;

    const extra =
    document.getElementById(`extra_${i}`);

    if (type === "mcq") {

        extra.innerHTML = `

        <label>Number of Options (2 to 6)</label>
        <input type="number" id="count_${i}" min="2" max="6" value="4" onchange="renderOptions(${i})">

        <div id="mcq_options_${i}"></div>

        <label>Correct Answer (option number)</label>
        <input id="correct_${i}" type="number" placeholder="1,2,3...">

        `;

        renderOptions(i);

    } else {

    extra.innerHTML = `
    <p>Descriptive Question</p>
    `;
    }
}

function renderOptions(i) {

    const count =
    parseInt(document.getElementById(`count_${i}`).value);

    const container =
    document.getElementById(`mcq_options_${i}`);

    let html = "";

    for (let j = 1; j <= count; j++) {

        html += `
        <label>Option ${j}</label>
        <input type="text" id="opt_${i}_${j}" placeholder="Enter option ${j}">
        `;
    }

    container.innerHTML = html;
}

function saveQuestions() {

    let questions = [];
    let totalAssignedMarks = 0;

    for (let i = 1; i <= totalQuestions; i++) {

        const type =
        document.getElementById(`type_${i}`).value;

        const marks =
        parseInt(document.getElementById(`marks_${i}`).value);

        if (isNaN(marks)) {
            alert(`Please enter marks for Question ${i}`);
            return;
        }

        totalAssignedMarks += marks;

        let questionObj = {

            question: document.getElementById(`question_${i}`).value,
            marks: marks,
            type: type
        };

        if (type === "mcq") {

            const count =
            parseInt(document.getElementById(`count_${i}`).value);

            let options = {};

            for (let j = 1; j <= count; j++) {

                options[j] =
                document.getElementById(`opt_${i}_${j}`).value;

            }
            questionObj.options = JSON.stringify(options);

            questionObj.correctAnswer =
            document.getElementById(`correct_${i}`).value;

        } 
        questions.push(questionObj);
    }

    const totalMarks =
    parseInt(localStorage.getItem("totalMarks"));

    if (totalAssignedMarks !== totalMarks) {
        alert(`Assigned Marks (${totalAssignedMarks}) must equal Total Marks (${totalMarks})`);
        return;
    }

    fetch("/save-exam", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            title: localStorage.getItem("title"),
            totalMarks: localStorage.getItem("totalMarks"),
            numQuestions: localStorage.getItem("numQuestions"),
            questions: questions
        })
    })
    .then(res => res.json())
    .then(data => {

        const examLink =
        `${window.location.origin}/exam/${data.exam_code}`;

        document.getElementById("examLinkContainer").innerHTML = `

        <hr>

        <h2>Exam Created Successfully</h2>

        <p><strong>Exam Code:</strong> ${data.exam_code}</p>

        <a href="${examLink}" target="_blank">Open Student Exam</a>

        <br><br>

        <input type="text" value="${examLink}" readonly style="width:100%;padding:10px;">

        `;

    })
    .catch(error => {
        console.error(error);
        alert("Error saving exam.");
    });
}