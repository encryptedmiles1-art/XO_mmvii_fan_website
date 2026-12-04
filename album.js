// XO WORLD — one reusable album page and one Spotify player.
const API_BASE_URL = "https://xo-world-api.onrender.com";
const albumId = new URLSearchParams(window.location.search).get("album") || "kissland";

const statusText = document.querySelector("#album-status");
const title = document.querySelector("#album-title");
const year = document.querySelector("#album-year");
const description = document.querySelector("#album-description");
const trackCount = document.querySelector("#track-count");
const trackList = document.querySelector("#album-track-list");
const songStory = document.querySelector("#album-song-story");
const spotifyEmbed = document.querySelector("#spotify-embed");
const playerInstruction = document.querySelector("#player-instruction");
const albumArtwork = document.querySelector("#album-artwork");
const trackHeading = document.querySelector("#tracklist-heading");
const backLink = document.querySelector("#album-back-link");
const previousLink = document.querySelector("#album-previous");
const nextLink = document.querySelector("#album-next");

const kissLandSpotifyTracks = {
    1: "spotify:track:5ZicFGBDAi9J2YCVesboUp",
    2: "spotify:track:6LGIIPmpZa33ybzpd2Adam",
    3: "spotify:track:4pHQ9RYFhn3W0ha5KEuMnj",
    4: "spotify:track:2XvkaX3uhlusPH4CUkf47R",
    5: "spotify:track:0IcHNm3OVC4UhyyNFLnmsw",
    6: "spotify:track:5TiqpChMv5rqzAwfRr8h1Y",
    7: "spotify:track:3b30Kdm3nKrD352zEPCAda",
    8: "spotify:track:5FUn6vN4PDHXxqnb5LQhJQ",
    9: "spotify:track:06iCqHBiXigDk456S5L11y",
    10: "spotify:track:7FeSiBUEyqxlKvjGbfwKku"
};

const albumVisuals = {
    kissland: { accent: "#8fc7a7", glow: "rgba(38, 116, 78, 0.28)" },
    houseofballoons: { accent: "#c6a0e2", glow: "rgba(107, 59, 139, 0.3)" },
    thursday: { accent: "#b4a6d8", glow: "rgba(75, 62, 128, 0.3)" },
    echoesofsilence: { accent: "#9ca7c7", glow: "rgba(55, 70, 112, 0.3)" },
    bbtm: { accent: "#d7a2a0", glow: "rgba(135, 48, 53, 0.3)" },
    starboy: { accent: "#d6b46e", glow: "rgba(139, 103, 38, 0.3)" },
    mdm: { accent: "#b6a3bf", glow: "rgba(91, 65, 109, 0.3)" },
    afterhours: { accent: "#e06b63", glow: "rgba(142, 30, 28, 0.34)" },
    dawnfm: { accent: "#a8b6c9", glow: "rgba(62, 86, 119, 0.3)" },
    hurryuptomorrow: { accent: "#d6c3bb", glow: "rgba(127, 91, 83, 0.3)" }
};

const albumOrder = [
    { id: "houseofballoons", title: "HOUSE OF BALLOONS", href: "album.html?album=houseofballoons" },
    { id: "thursday", title: "THURSDAY", href: "album.html?album=thursday" },
    { id: "echoesofsilence", title: "ECHOES OF SILENCE", href: "album.html?album=echoesofsilence" },
    { id: "kissland", title: "KISS LAND", href: "album.html?album=kissland" },
    { id: "bbtm", title: "BEAUTY BEHIND THE MADNESS", href: "album.html?album=bbtm" },
    { id: "starboy", title: "STARBOY", href: "album.html?album=starboy" },
    { id: "mdm", title: "MY DEAR MELANCHOLY,", href: "album.html?album=mdm" },
    { id: "afterhours", title: "AFTER HOURS", href: "album.html?album=afterhours" },
    { id: "dawnfm", title: "DAWN FM", href: "album.html?album=dawnfm" },
    { id: "hurryuptomorrow", title: "HURRY UP TOMORROW", href: "album.html?album=hurryuptomorrow" }
];

let spotifyController = null;
let spotifyControllerReady = false;
let currentSpotifyUri = null;
let currentAlbum = null;

function loadSpotifyTrack(trackNumber) {
    const uri = kissLandSpotifyTracks[trackNumber];
    if (!uri) return;
    currentSpotifyUri = uri;
    if (spotifyController && spotifyControllerReady) {
        spotifyController.loadEntity(uri);
    }
}

function initializeSpotifyPlayer(IFrameAPI) {
    if (!currentAlbum) return;

    const isFullAlbumPlayer = currentAlbum.player_mode === "album";
    const initialUri = isFullAlbumPlayer
        ? currentAlbum.spotify_uri
        : (currentSpotifyUri || kissLandSpotifyTracks[1] || currentAlbum.spotify_uri);

    IFrameAPI.createController(
        spotifyEmbed,
        {
            width: "100%",
            height: isFullAlbumPlayer ? "352" : "152",
            uri: initialUri
        },
        (EmbedController) => {
            spotifyController = EmbedController;

            spotifyController.addListener("ready", () => {
                spotifyControllerReady = true;
                if (!isFullAlbumPlayer && currentSpotifyUri && currentSpotifyUri !== initialUri) {
                    spotifyController.loadEntity(currentSpotifyUri);
                }
                statusText.textContent = isFullAlbumPlayer
                    ? "ALBUM PLAYER CONNECTED · CHOOSE A SONG IN THE PLAYER"
                    : "KISS LAND FREQUENCY CONNECTED · SELECT A TRACK BELOW";
            });

            spotifyController.addListener("playback_started", (event) => {
                console.info("XO WORLD Spotify playback:", event.data.playingURI);
            });
        }
    );
}

function loadSpotifyIframeAPI() {
    window.onSpotifyIframeApiReady = initializeSpotifyPlayer;

    const script = document.createElement("script");
    script.src = "https://open.spotify.com/embed/iframe-api/v1";
    script.async = true;
    script.onerror = () => {
        statusText.textContent = "SPOTIFY PLAYER COULDN'T LOAD. PLEASE REFRESH.";
        statusText.classList.add("album-error");
    };
    document.body.appendChild(script);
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

    if (currentAlbum && currentAlbum.player_mode === "tracks") {
        loadSpotifyTrack(song.track);
        if (playerInstruction) playerInstruction.textContent = "The selected song is loaded in this player.";
    } else {
        statusText.textContent = "STORY SELECTED · PLAY THIS SONG IN THE SPOTIFY PLAYER ABOVE";
        if (playerInstruction) playerInstruction.textContent = "Play any song using the tracklist inside this Spotify player. Select a title below to read its story.";
    }
}

async function loadAlbum() {
    try {
        const response = await fetch(`${API_BASE_URL}/api/albums/${encodeURIComponent(albumId)}`);
        if (!response.ok) throw new Error("Album not found");

        const album = await response.json();
        currentAlbum = album;
        currentSpotifyUri = album.player_mode === "album"
            ? album.spotify_uri
            : kissLandSpotifyTracks[1];

        const visual = albumVisuals[albumId] || albumVisuals.kissland;
        document.title = album.title + " — XO WORLD";
        title.textContent = album.title;
        if (albumArtwork && album.artwork) {
            albumArtwork.src = album.artwork;
            albumArtwork.alt = album.title + " artwork";
        }
        year.textContent = album.label || String(album.year);
        description.textContent = album.description;
        document.documentElement.style.setProperty("--album-accent", visual.accent);
        document.documentElement.style.setProperty("--album-glow", visual.glow);

        const currentIndex = albumOrder.findIndex((item) => item.id === albumId);
        const isTrilogyMixtape = ["houseofballoons", "thursday", "echoesofsilence"].includes(albumId);
        backLink.href = isTrilogyMixtape ? "trilogy.html" : "index.html#" + albumId;
        backLink.textContent = isTrilogyMixtape ? "← BACK TO TRILOGY" : "← BACK TO THE ERAS";
        trackHeading.textContent = albumId === "kissland" ? "THE TRACKLIST" : "THE TRACK STORIES";
        trackCount.textContent = albumId === "kissland"
            ? String(album.songs.length).padStart(2, "0") + " TRACKS"
            : String(album.songs.length).padStart(2, "0") + " TRACKS · PLAY ABOVE";
        if (playerInstruction) {
            playerInstruction.textContent = albumId === "kissland"
                ? "Select a track below to load it into this player."
                : "Play the full album using the Spotify tracklist above. Select any title here to explore its story.";
        }

        if (previousLink && nextLink && currentIndex !== -1) {
            const previous = albumOrder[currentIndex - 1];
            const next = albumOrder[currentIndex + 1];
            previousLink.href = previous ? previous.href : "trilogy.html";
            previousLink.innerHTML = previous
                ? "<span>PREVIOUS ERA</span><strong>← " + previous.title + "</strong>"
                : "<span>BACK TO THE ORIGIN</span><strong>← TRILOGY</strong>";
            nextLink.href = next ? next.href : "index.html#about";
            nextLink.innerHTML = next
                ? "<span>NEXT ERA</span><strong>" + next.title + " →</strong>"
                : "<span>THE FINAL CHAPTER</span><strong>THE JOURNEY ENDS →</strong>";
            previousLink.classList.toggle("is-disabled", !previous);
            nextLink.classList.toggle("is-disabled", !next);
        }

        trackList.replaceChildren();

        album.songs.forEach((song) => {
            const item = document.createElement("li");
            item.className = "album-track-item";

            const button = document.createElement("button");
            button.type = "button";
            button.className = "album-track-button";
            button.setAttribute("aria-label", `Read the story behind ${song.title}`);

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

        statusText.textContent = album.player_mode === "album"
            ? "LOADING THE MIXTAPE PLAYER..."
            : "LOADING THE KISS LAND PLAYER...";
    } catch (error) {
        statusText.textContent = "WE COULDN'T LOAD THIS ALBUM.";
        statusText.classList.add("album-error");
        trackCount.textContent = "PLEASE TRY AGAIN";
        console.error("XO WORLD album error:", error);
    }
}

loadAlbum().then(() => loadSpotifyIframeAPI());
