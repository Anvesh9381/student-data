console.log("JavaScript Loaded");
async function addStudent() {

    const name = document.getElementById("name").value;
    const age = document.getElementById("age").value;
    const course = document.getElementById("course").value;

    const student = {
        name: name,
        age: parseInt(age),
        course: course
    };

    const response = await fetch("http://127.0.0.1:8000/students", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(student)
    });

    if (response.ok) {
        alert("Student Added Successfully!");

        document.getElementById("name").value = "";
        document.getElementById("age").value = "";
        document.getElementById("course").value = "";

        loadStudents();
    }
}

// Load all students
async function loadStudents() {

    const response = await fetch("http://127.0.0.1:8000/students");

    const students = await response.json();

    const list = document.getElementById("studentList");

    list.innerHTML = "";

    students.forEach(student => {

        const li = document.createElement("li");

        li.innerHTML = `
            <b>${student.name}</b> -
            ${student.age} Years -
            ${student.course}
        `;

        list.appendChild(li);

    });

}

loadStudents();