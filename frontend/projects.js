async function loadProjects() {
    try {
        const response = await fetch("/api/projects");

        if (!response.ok) {
            throw new Error("Could not load projects");
        }

        const projects = await response.json();

        document.querySelectorAll(".project-card").forEach(card => {
            const project = projects.find(
                item => item.name === card.dataset.project
            );

            if (project) {
                card.querySelector("h3").textContent = project.name;
                card.querySelector(".tag").textContent =
                    project.status.toUpperCase();

                card.querySelector("p").textContent =
                    project.description;
            }
        });
    } catch (error) {
        console.error("Project loading failed:", error);
    }
}

loadProjects();