console.log("JavaScript Loaded");

function getBotReply(message) {
    const text = message.toLowerCase();

    if (text.includes("hello") || text.includes("hi") || text.includes("hey")) {
        return "Hello! I can help you add, view, or manage student records.";
    }

    if (text.includes("add") || text.includes("new student") || text.includes("create")) {
        return "You can add a student using the form above by entering their name, age, and course.";
    }

    if (text.includes("list") || text.includes("show") || text.includes("view")) {
        return "The student list below shows all the students currently saved in the system.";
    }

    if (text.includes("course") || text.includes("class")) {
        return "You can record the course or class in the course field on the form.";
    }

    if (text.includes("help") || text.includes("what can you do")) {
        return "I can help with adding students, viewing the list, and explaining the form fields.";
    }

    return "I can help with student records. Try asking to add a student, show the list, or explain the form.";
}

function appendMessage(text, type) {
    const messages = document.getElementById("chatMessages");
    const message = document.createElement("div");
    message.className = `message ${type}`;
    message.textContent = text;
    messages.appendChild(message);
    messages.scrollTop = messages.scrollHeight;
}

function setupChatbot() {
    const form = document.getElementById("chatForm");
    const input = document.getElementById("chatInput");
    const toggle = document.getElementById("chatToggle");
    const panel = document.getElementById("chatPanel");

    toggle.addEventListener("click", () => {
        const isHidden = panel.hasAttribute("hidden");
        panel.hidden = !isHidden;
        if (!panel.hidden) {
            input.focus();
        }
    });

    form.addEventListener("submit", (event) => {
        event.preventDefault();

        const message = input.value.trim();
        if (!message) {
            return;
        }

        appendMessage(message, "user");
        input.value = "";

        setTimeout(() => {
            appendMessage(getBotReply(message), "bot");
        }, 300);
    });
}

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
            <b>${student.name}</b>
            <div class="student-info">${student.age} Years &bull; ${student.course}</div>
        `;

        list.appendChild(li);

    });

}

loadStudents();
setupChatbot();