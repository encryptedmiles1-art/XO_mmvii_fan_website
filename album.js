// XO WORLD — reusable album page powered by the Python API.
const API_BASE_URL = "https://xo-world-api.onrender.com";
const albumId = new URLSearchParams(window.location.search).get("album") || "kissland";

const statusText = document.querySelector("#album-status");
const title = document.querySelector("#album-title");
const year = document.querySelector("#album-year");
const description = document.querySelector("#album-description");
const cover = document.querySelector("#album-cover");
const trackCount = document.querySelector("#track-count");
const trackList = document.querySelector("#album-track-list");
const songStory = document.querySelector("#album-song-story");

const albumVisuals = {
    kissland: {
        cover: "kissland.jpg",
        label: "2013 · THE WORLD BEYOND",
        accent: "#8fc7a7",
        glow: "rgba(38, 116, 78, 0.28)"
    }
};

function showSong(song, selectedButton) {
    songStory.replaceChildren();

    const label = document.createElement("p");
    label.className = "story-label";
    label.textContent = "TRACK " + String(song.track).padStart(2, "0") + " · THE STORY";

    const heading = document.createElement("h3");
    heading.textContent = song.title;

    const paragraph = document.createElement("p");
    paragraph.textContent = song.description;

    songStory.append(label, heading, paragraph);

    document.querySelectorAll(".album-track-button").forEach((button) => {
        button.classList.remove("is-selected");
    });
    selectedButton.classList.add("is-selected");
}

async function loadAlbum() {
    try {
        const response = await fetch(`${API_BASE_URL}/api/albums/${encodeURIComponent(albumId)}`);
        if (!response.ok) throw new Error("Album not found");

        const album = await response.json();
        const visual = albumVisuals[albumId] || albumVisuals.kissland;

        document.title = album.title + " — XO WORLD";
        title.textContent = album.title;
        year.textContent = visual.label || String(album.year);
        description.textContent = album.description;
        cover.src = visual.cover;
        cover.alt = album.title + " album artwork";
        document.documentElement.style.setProperty("--album-accent", visual.accent);
        document.documentElement.style.setProperty("--album-glow", visual.glow);
        trackCount.textContent = String(album.songs.length).padStart(2, "0") + " TRACKS";

        album.songs.forEach((song) => {
            const item = document.createElement("li");
            item.className = "album-track-item";

            const button = document.createElement("button");
            button.type = "button";
            button.className = "album-track-button";

            const number = document.createElement("span");
            number.className = "album-track-number";
            number.textContent = String(song.track).padStart(2, "0");

            const name = document.createElement("span");
            name.className = "album-track-name";
            name.textContent = song.title;

            const arrow = document.createElement("span");
            arrow.className = "album-track-arrow";
            arrow.textContent = "↗";

            button.append(number, name, arrow);
            button.addEventListener("click", () => showSong(song, button));
            item.append(button);
            trackList.append(item);

            if (song.track === 1) showSong(song, button);
        });

        statusText.textContent = "NOW PLAYING IN YOUR IMAGINATION · EXPLORE THE ALBUM";
    } catch (error) {
        statusText.textContent = "WE COULDN'T LOAD THIS ALBUM.";
        statusText.classList.add("album-error");
        trackCount.textContent = "PLEASE TRY AGAIN";
        console.error("XO WORLD album error:", error);
    }
}

loadAlbum();
