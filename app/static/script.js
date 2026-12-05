// ---------- DOM Elements ----------

const questionForm = document.getElementById("question-form");
const questionInput = document.getElementById("question-input");
const askButton = document.getElementById("ask-button");
const answerResult = document.getElementById("answer-result");

const troubleshootForm = document.getElementById("troubleshoot-form");
const troubleshootInput = document.getElementById("troubleshoot-input");
const troubleshootButton = document.getElementById("troubleshoot-button");
const troubleshootResult = document.getElementById("troubleshoot-result");

const questionHistory = document.getElementById("question-history");
const refreshButton = document.getElementById("refresh-button");
const questionSearch = document.getElementById("question-search");
const clearSearchButton = document.getElementById("clear-search");


// ---------- Display Messages ----------

function showResult(element, message, isError = false) {
    element.textContent = message;
    element.hidden = false;
    element.classList.toggle("error-message", isError);
    element.classList.toggle("success-message", !isError);
}


// ---------- Ask Question ----------

questionForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const question = questionInput.value.trim();

    if (question.length < 3) {
        showResult(
            answerResult,
            "Please enter at least 3 characters.",
            true
        );
        return;
    }

    if (question.length > 300) {
        showResult(
            answerResult,
            "Your question cannot exceed 300 characters.",
            true
        );
        return;
    }

    askButton.disabled = true;
    askButton.textContent = "Submitting...";

    try {
        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Unable to submit question.");
        }

        showResult(
            answerResult,
            `${data.message} Question ID: ${data.id}`
        );

        questionInput.value = "";

        await loadQuestions(questionSearch.value);

    } catch (error) {
        showResult(answerResult, error.message, true);

    } finally {
        askButton.disabled = false;
        askButton.textContent = "Ask";
    }
});


// ---------- Troubleshooting Report ----------


function renderTroubleshootingReport(data) {
    troubleshootResult.innerHTML = "";
    troubleshootResult.hidden = false;

    const analysis = data.analysis;

    // Report heading
    const heading = document.createElement("h3");
    heading.textContent = "Troubleshooting Report";
    heading.className = "report-title";
    troubleshootResult.appendChild(heading);

    // Problem description
    const problemCard = document.createElement("div");
    problemCard.className = "report-problem";

    const problem = document.createElement("p");
    problem.textContent = `Problem: ${data.problem}`;

    problemCard.appendChild(problem);
    troubleshootResult.appendChild(problemCard);

    // Handle text-based analysis
    if (typeof analysis === "string") {
        const message = document.createElement("p");
        message.className = "report-message";
        message.textContent = analysis;
        troubleshootResult.appendChild(message);
        return;
    }

    // Create report sections
    function addSection(title, items, className) {
        if (!Array.isArray(items) || items.length === 0) {
            return;
        }

        const section = document.createElement("div");
        section.className = `report-section ${className}`;

        const sectionHeading = document.createElement("h4");
        sectionHeading.textContent = title;

        const list = document.createElement("ul");

        items.forEach((item) => {
            const listItem = document.createElement("li");
            listItem.textContent = item;
            list.appendChild(listItem);
        });

        section.appendChild(sectionHeading);
        section.appendChild(list);

        troubleshootResult.appendChild(section);
    }

    addSection(
        "Possible Causes",
        analysis.causes,
        "causes-section"
    );

    addSection(
        "Suggested Solutions",
        analysis.solutions,
        "solutions-section"
    );

    // Safety warning
    if (analysis.safety_warning) {
        const warning = document.createElement("div");
        warning.className = "safety-warning";

        const warningTitle = document.createElement("h4");
        warningTitle.textContent = "Safety Warning";

        const warningText = document.createElement("p");
        warningText.textContent = analysis.safety_warning;

        warning.appendChild(warningTitle);
        warning.appendChild(warningText);

        troubleshootResult.appendChild(warning);
    }
}



// ---------- Troubleshoot Circuit ----------

troubleshootForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const problem = troubleshootInput.value.trim();

    if (problem.length < 3) {
        showResult(
            troubleshootResult,
            "Please describe the problem using at least 3 characters.",
            true
        );
        return;
    }

    troubleshootButton.disabled = true;
    troubleshootButton.textContent = "Analyzing...";

    try {
        const response = await fetch("/troubleshoot", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ problem })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Troubleshooting failed.");
        }

        renderTroubleshootingReport(data);
        troubleshootInput.value = "";

    } catch (error) {
        showResult(troubleshootResult, error.message, true);

    } finally {
        troubleshootButton.disabled = false;
        troubleshootButton.textContent = "Troubleshoot";
    }
});


// ---------- Load Question History with Search, Edit and Delete ----------

async function loadQuestions(searchTerm = "") {
    questionHistory.innerHTML =
        '<p class="empty-message">Loading questions...</p>';

    try {
        const params = new URLSearchParams({
            limit: "10",
            skip: "0"
        });

        if (searchTerm.trim()) {
            params.append("search", searchTerm.trim());
        }

        const response = await fetch(`/questions?${params.toString()}`);

        if (!response.ok) {
            throw new Error("Unable to load question history.");
        }

        const questions = await response.json();

        questionHistory.innerHTML = "";

        if (questions.length === 0) {
            const emptyMessage = document.createElement("p");
            emptyMessage.className = "empty-message";

            emptyMessage.textContent = searchTerm.trim()
                ? "No matching questions found."
                : "No questions yet. Ask your first question!";

            questionHistory.appendChild(emptyMessage);
            return;
        }

        questions.forEach((item) => {
            const historyItem = document.createElement("div");
            historyItem.className = "history-item";

            const details = document.createElement("div");
            details.className = "history-details";

            const questionText = document.createElement("p");
            questionText.textContent = item.question;

            const dateText = document.createElement("small");
            dateText.textContent =
                `Question #${item.id} · ${item.created_at || "Date unavailable"}`;

            details.appendChild(questionText);
            details.appendChild(dateText);

            // ---------- Edit Button ----------

            const editButton = document.createElement("button");
            editButton.type = "button";
            editButton.textContent = "Edit";
            editButton.className = "edit-button";

            editButton.addEventListener("click", () => {
                details.innerHTML = "";

                const editInput = document.createElement("textarea");
                editInput.value = item.question;
                editInput.maxLength = 300;
                editInput.rows = 3;
                editInput.className = "edit-input";

                const editMessage = document.createElement("p");
                editMessage.className = "edit-message";

                const saveButton = document.createElement("button");
                saveButton.type = "button";
                saveButton.textContent = "Save";
                saveButton.className = "save-button";

                const cancelButton = document.createElement("button");
                cancelButton.type = "button";
                cancelButton.textContent = "Cancel";
                cancelButton.className = "cancel-button";

                details.appendChild(editInput);
                details.appendChild(saveButton);
                details.appendChild(cancelButton);
                details.appendChild(editMessage);

                editInput.focus();

                saveButton.addEventListener("click", async () => {
                    const updatedQuestion = editInput.value.trim();

                    if (updatedQuestion.length < 3) {
                        editMessage.textContent =
                            "Question must contain at least 3 characters.";
                        return;
                    }

                    saveButton.disabled = true;
                    cancelButton.disabled = true;
                    editMessage.textContent = "Saving...";

                    try {
                        const updateResponse = await fetch(
                            `/questions/${item.id}`,
                            {
                                method: "PUT",
                                headers: {
                                    "Content-Type": "application/json"
                                },
                                body: JSON.stringify({
                                    question: updatedQuestion
                                })
                            }
                        );

                        const result = await updateResponse.json();

                        if (!updateResponse.ok) {
                            throw new Error(
                                result.detail || "Unable to update question."
                            );
                        }

                        await loadQuestions(questionSearch.value);

                    } catch (error) {
                        editMessage.textContent = error.message;
                        saveButton.disabled = false;
                        cancelButton.disabled = false;
                    }
                });

                cancelButton.addEventListener("click", () => {
                    loadQuestions(questionSearch.value);
                });
            });

            // ---------- Delete Button ----------

            const deleteButton = document.createElement("button");
            deleteButton.type = "button";
            deleteButton.textContent = "Delete";
            deleteButton.className = "delete-button";

            deleteButton.addEventListener("click", async () => {
                const confirmed = window.confirm(
                    `Are you sure you want to delete Question #${item.id}?`
                );

                if (!confirmed) {
                    return;
                }

                deleteButton.disabled = true;
                deleteButton.textContent = "Deleting...";

                try {
                    const deleteResponse = await fetch(
                        `/questions/${item.id}`,
                        {
                            method: "DELETE"
                        }
                    );

                    const result = await deleteResponse.json();

                    if (!deleteResponse.ok) {
                        throw new Error(
                            result.detail || "Unable to delete question."
                        );
                    }

                    await loadQuestions(questionSearch.value);

                } catch (error) {
                    alert(error.message);
                    deleteButton.disabled = false;
                    deleteButton.textContent = "Delete";
                }
            });

            // ---------- Add History Item ----------

            const actionButtons = document.createElement("div");
            actionButtons.className = "history-actions";

            actionButtons.appendChild(editButton);
            actionButtons.appendChild(deleteButton);

            historyItem.appendChild(details);
            historyItem.appendChild(actionButtons);

            questionHistory.appendChild(historyItem);
        });

    } catch (error) {
        questionHistory.innerHTML = "";

        const message = document.createElement("p");
        message.className = "empty-message";
        message.textContent = error.message;

        questionHistory.appendChild(message);
    }
}


// ---------- Search Questions ----------

questionSearch.addEventListener("input", () => {
    loadQuestions(questionSearch.value);
});


// ---------- Clear Search ----------

clearSearchButton.addEventListener("click", () => {
    questionSearch.value = "";
    loadQuestions();
});


// ---------- Refresh History ----------

refreshButton.addEventListener("click", () => {
    loadQuestions(questionSearch.value);
});


// ---------- Initial Page Load ----------

loadQuestions();
