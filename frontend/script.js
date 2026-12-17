
const matchForm = document.getElementById("matchForm");
const matchButton = document.getElementById("matchButton");
const statusMessage = document.getElementById("statusMessage");
const results = document.getElementById("results");

function showSkills(elementId, skills, missing = false) {
    const container = document.getElementById(elementId);
    container.innerHTML = "";

    (skills || []).forEach(skill => {
        const tag = document.createElement("span");
        tag.className = "skill-tag";
        tag.textContent = skill;
        container.appendChild(tag);
    });

    if (!skills || skills.length === 0) {
        container.textContent = "No skills found.";
    }
}

matchForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const resume = document.getElementById("resume").files[0];
    const jobDescription =
        document.getElementById("jobDescription").value.trim();

    if (!resume || !jobDescription) {
        statusMessage.textContent =
            "Please upload your resume and enter a job description.";
        return;
    }

    const formData = new FormData();
    formData.append("resume", resume);
    formData.append("job_description", jobDescription);

    matchButton.disabled = true;
    matchButton.textContent = "Analyzing...";
    statusMessage.textContent = "Analyzing your resume. Please wait.";

    try {
        const response = await fetch("/resume-match", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Resume matching failed.");
        }

        document.getElementById("matchScore").textContent =
            (data.match_score ?? data.score ?? 0) + "%";

        showSkills("matchingSkills",
            data.matching_skills || data.matched_skills);

        showSkills("missingSkills",
            data.missing_skills);

        const suggestionList = document.getElementById("suggestions");
        suggestionList.innerHTML = "";

        (data.suggestions || []).forEach(item => {
            const li = document.createElement("li");
            li.textContent = item;
            suggestionList.appendChild(li);
        });

        document.getElementById("scoreDescription").textContent =
            data.message || "Your resume matching analysis is complete.";

        results.classList.remove("hidden");
        results.scrollIntoView({ behavior: "smooth" });
        statusMessage.textContent = "Analysis completed!";

    } catch (error) {
        statusMessage.textContent = error.message;
    } finally {
        matchButton.disabled = false;
        matchButton.textContent = "Match Resume";
    }
});

document.getElementById("resetButton").addEventListener("click", () => {
    matchForm.reset();
    results.classList.add("hidden");
    statusMessage.textContent = "";
    document.getElementById("matcher").scrollIntoView({
        behavior: "smooth"
    });
});

const chatForm = document.getElementById("chatForm");
const chatInput = document.getElementById("chatInput");
const chatMessages = document.getElementById("chatMessages");
const chatStatus = document.getElementById("chatStatus");

function addMessage(message, sender) {
    const div = document.createElement("div");
    div.className = `chat-message ${sender}-message`;
    div.textContent = message;
    chatMessages.appendChild(div);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const message = chatInput.value.trim();
    if (!message) return;

    addMessage(message, "user");
    chatInput.value = "";

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Chat request failed.");
        }

        addMessage(
            data.response || data.answer || data.reply ||
            "I could not find an answer. Please try another question.",
            "bot"
        );

    } catch (error) {
        chatStatus.textContent = error.message;
    }
});

document.getElementById("clearChatButton").addEventListener("click", () => {
    chatMessages.innerHTML = "";
    chatStatus.textContent = "";
    addMessage(
        "Hello! Welcome to CareerMate. Ask me about resumes, skills, jobs and interviews.",
        "bot"
    );
});
