// XO WORLD — small scroll effects, no libraries needed.

const revealElements = document.querySelectorAll(
    ".hero-inner, .era-content, .artwork-frame, .about-section > *"
);

// Reveal elements as they enter the screen.
const revealObserver = new IntersectionObserver(
    (entries, observer) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add("is-visible");
                observer.unobserve(entry.target);
            }
        });
    },
    {
        threshold: 0.12
    }
);

revealElements.forEach((element) => {
    element.classList.add("reveal");
    revealObserver.observe(element);
});

// Highlight the navigation link for the section currently on screen.
const pageSections = document.querySelectorAll("main section[id]");
const navLinks = document.querySelectorAll(".site-header nav a");

const sectionObserver = new IntersectionObserver(
    (entries) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                navLinks.forEach((link) => {
                    const isCurrentSection =
                        link.getAttribute("href") === "#" + entry.target.id;

                    link.classList.toggle("is-active", isCurrentSection);
                });
            }
        });
    },
    {
        rootMargin: "-35% 0px -55% 0px"
    }
);

pageSections.forEach((section) => {
    sectionObserver.observe(section);
});

// Load Kiss Land data from the Python API when the visitor opens its tracklist.
const kisslandToggle = document.querySelector("#kissland-toggle");
const kisslandPanel = document.querySelector("#kissland-tracks");
const kisslandSongList = document.querySelector("#kissland-song-list");
const kisslandStatus = document.querySelector("#kissland-status");
const kisslandSongDescription = document.querySelector("#kissland-song-description");

// During local development, the Python API runs on this computer.
const API_BASE_URL = "https://xo-world-api.onrender.com";

if (kisslandToggle && kisslandPanel) {
    kisslandToggle.addEventListener("click", async () => {
        const isOpening = kisslandPanel.hidden;
        kisslandPanel.hidden = !isOpening;
        kisslandToggle.setAttribute("aria-expanded", String(isOpening));
        kisslandToggle.querySelector("span").textContent = isOpening ? "－" : "＋";

        if (isOpening && kisslandSongList.children.length === 0) {
            kisslandStatus.textContent = "LOADING TRACKS...";

            try {
                const response = await fetch(`${API_BASE_URL}/api/albums/kissland`);

                if (!response.ok) {
                    throw new Error(`API request failed: ${response.status}`);
                }

                const album = await response.json();
                kisslandStatus.textContent = `${album.title.toUpperCase()} · ${album.year} · ${album.songs.length} TRACKS`;

                album.songs.forEach((song) => {
                    const listItem = document.createElement("li");
                    const songButton = document.createElement("button");

                    songButton.type = "button";
                    songButton.className = "song-button";
                    songButton.textContent = `${String(song.track).padStart(2, "0")} — ${song.title}`;

                    songButton.addEventListener("click", () => {
                        kisslandSongDescription.innerHTML = "";
                        const heading = document.createElement("h3");
                        const paragraph = document.createElement("p");

                        heading.textContent = song.title;
                        paragraph.textContent = song.description;

                        kisslandSongDescription.append(heading, paragraph);

                        document.querySelectorAll(".song-button").forEach((button) => {
                            button.classList.remove("is-selected");
                        });
                        songButton.classList.add("is-selected");
                    });

                    listItem.appendChild(songButton);
                    kisslandSongList.appendChild(listItem);
                });

                kisslandStatus.textContent += " · SELECT A TRACK";
            } catch (error) {
                kisslandStatus.textContent = "COULDN'T CONNECT TO THE XO WORLD API. Make sure the Python server is running on this computer.";
                console.error("Kiss Land API error:", error);
            }
        }
    });
}
