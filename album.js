// XO WORLD — album details and Spotify track embeds.
const API_BASE_URL = "https://xo-world-api.onrender.com";
const KISS_LAND_SPOTIFY_ALBUM_ID = "3hhDpPtCFuQbppwYgsVhMO";
const albumId = new URLSearchParams(window.location.search).get("album") || "kissland";

const statusText = document.querySelector("#album-status");
const title = document.querySelector("#album-title");
const year = document.querySelector("#album-year");
const description = document.querySelector("#album-description");
const trackCount = document.querySelector("#track-count");
const trackList = document.querySelector("#album-track-list");
const songStory = document.querySelector("#album-song-story");
const spotifyPlayer = document.querySelector("#spotify-player");

// Verified Spotify track IDs. Each one opens an actual Spotify track embed.
const spotifyTracks = {
    1: "5ZicFGBDAi9J2YCVesboUp", // Professional
    2: "6LGIIPmpZa33ybzpd2Adam", // The Town
    3: "4pHQ9RYFhn3W0ha5KEuMnj", // Adaptation
    4: "2XvkaX3uhlusPH4CUkf47R", // Love In The Sky
    5: "0IcHNm3OVC4UhyyNFLnmsw", // Belong To The World
    6: "5TiqpChMv5rqzAwfRr8h1Y", // Live For
    7: "3b30Kdm3nKrD352zEPCAda", // Wanderlust
    8: "5FUn6vN4PDHXxqnb5LQhJQ", // Kiss Land
    9: "06iCqHBiXigDk456S5L11y"  // Pretty
};

const albumVisuals = {
    kissland: {
        label: "2013 · THE WORLD BEYOND",
        accent: "#8fc7a7",
        glow: "rgba(38, 116, 78, 0.28)"
    }
};

function loadSpotifyTrack(trackNumber) {
    const trackId = spotifyTracks[trackNumber];

    if (trackId) {
        spotifyPlayer.src = `https://open.spotify.com/embed/track/${trackId}?utm_source=generator&theme=0`;
    } else {
        // Track 10 uses the album embed until its individual track ID is verified.
        spotifyPlayer.src = `https://open.spotify.com/embed/album/${KISS_LAND_SPOTIFY_ALBUM_ID}?utm_source=generator&theme=0`;
    }
}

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

    loadSpotifyTrack(song.track);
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
        document.documentElement.style.setProperty("--album-accent", visual.accent);
        document.documentElement.style.setProperty("--album-glow", visual.glow);
        trackCount.textContent = String(album.songs.length).padStart(2, "0") + " TRACKS";

        album.songs.forEach((song) => {
            const item = document.createElement("li");
            item.className = "album-track-item";

            const button = document.createElement("button");
            button.type = "button";
            button.className = "album-track-button";
            button.setAttribute("aria-label", `Play ${song.title} and read its story`);

            const number = document.createElement("span");
            number.className = "album-track-number";
            number.textContent = String(song.track).padStart(2, "0");

            const name = document.createElement("span");
            name.className = "album-track-name";
            name.textContent = song.title;

            const arrow = document.createElement("span");
            arrow.className = "album-track-arrow";
            arrow.textContent = "▶";

            button.append(number, name, arrow);
            button.addEventListener("click", () => showSong(song, button));
            item.append(button);
            trackList.append(item);

            if (song.track === 1) {
                showSong(song, button);
            }
        });

        statusText.textContent = "KISS LAND FREQUENCY CONNECTED · SELECT A TRACK";
    } catch (error) {
        statusText.textContent = "WE COULDN'T LOAD THIS ALBUM.";
        statusText.classList.add("album-error");
        trackCount.textContent = "PLEASE TRY AGAIN";
        console.error("XO WORLD album error:", error);
    }
}

loadAlbum();