document
.getElementById("examForm")
.addEventListener(
"submit",
function(e){

    e.preventDefault();

    const studentName =
    document.getElementById(
        "studentName"
    ).value;

    if(!studentName.trim()){

        alert(
            "Please enter your name"
        );

        return;
    }

    const form =
    new FormData(this);

    let answers = [];

    for(
        const pair of form.entries()
    ){

        if(
            pair[0].startsWith(
                "answer_"
            )
        ){

            answers.push({

                question_id:
                pair[0].replace(
                    "answer_",
                    ""
                ),

                answer:
                pair[1]

            });

        }

    }

    fetch(
        `/submit-exam/${examCode}`,
        {
            method:"POST",

            headers:{
                "Content-Type":
                "application/json"
            },

            body:JSON.stringify({

                student_name:
                studentName,

                answers:
                answers

            })
        }
    )
    .then(
        res => res.json()
    )
    .then(data => {

        alert(
            "Exam Submitted Successfully"
        );

        window.location.href =
        data.redirect;

    })
    .catch(error => {

        console.error(error);

        alert(
            "Submission Failed"
        );

    });

});