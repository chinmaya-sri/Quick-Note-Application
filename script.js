
async function saveNote() {
    const noteInput = document.getElementById("noteInput");
    const note = noteInput.value.trim();

    if (note === "") {
        alert("Please enter a note!");
        return;
    }

    try {
        const response = await fetch("http://127.0.0.1:5000/api/notes", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ content: note })
        });

        if (!response.ok) {
            throw new Error("Could not save note");
        }

        noteInput.value = "";
        alert("Note saved successfully!");

        loadNotes();

    } catch (error) {
        alert("Backend is not connected yet. We will set it up next!");
    }
}

async function loadNotes() {
    try {
        const response = await fetch("http://127.0.0.1:5000/api/notes");

        if (!response.ok) {
            throw new Error("Could not load notes");
        }

        const notes = await response.json();
        const notesList = document.getElementById("notesList");

        notesList.innerHTML = "";

        notes.forEach(function(note) {
            const noteDiv = document.createElement("div");
            noteDiv.className = "note";
            noteDiv.textContent = note.content;
            notesList.appendChild(noteDiv);
        });

    } catch (error) {
        console.log("Waiting for Python backend...");
    }
}

loadNotes();
