from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse
import json
import os


# Album information lives here. The frontend requests one album by its ID.
albums = {
    "kissland": {
        "title": "Kiss Land",
        "artwork": "https://image-cdn-fa.spotifycdn.com/image/ab67616d00001e02e4860d5331509e2c9ee4de10",
        "year": 2013,
        "label": "2013 · THE WORLD BEYOND",
        "description": "A strange new world of neon lights, isolation, and obsession. Where unfamiliar places become beautiful nightmares.",
        "spotify_uri": "spotify:album:3hhDpPtCFuQbppwYgsVhMO",
        "player_mode": "tracks",
        "songs": [
            {"track": 1, "title": "Professional", "description": "An atmospheric opening about fame, ambition, and the emotional distance that can come with success."},
            {"track": 2, "title": "The Town", "description": "A dark reflection on returning to a place shaped by memories, relationships, and change."},
            {"track": 3, "title": "Adaptation", "description": "A song about changing yourself to survive a new life, while feeling the cost of that transformation."},
            {"track": 4, "title": "Love in the Sky", "description": "A hazy, intimate escape into a relationship that feels detached from the outside world."},
            {"track": 5, "title": "Belong to the World", "description": "A conflicted story about desire, attachment, and realizing someone cannot be held onto."},
            {"track": 6, "title": "Live For", "description": "A collaboration about chasing the rush of success and the lifestyle surrounding it."},
            {"track": 7, "title": "Wanderlust", "description": "A restless track about freedom, movement, and refusing to stay in one place."},
            {"track": 8, "title": "Kiss Land", "description": "The album's unsettling centerpiece, exploring temptation and unfamiliar territory."},
            {"track": 9, "title": "Pretty", "description": "A tense song about jealousy, heartbreak, and the darker side of romantic obsession."},
            {"track": 10, "title": "Tears in the Rain", "description": "A reflective closing track about loneliness, fame, and the fear of being forgotten."}
        ]
    },
    "houseofballoons": {
        "title": "House of Balloons",
        "artwork": "https://image-cdn-ak.spotifycdn.com/image/ab67616d00001e02274b406a7e18acebcf743079",
        "year": 2011,
        "label": "2011 · THE BEGINNING",
        "description": "The first chapter: hazy parties, temptation, vulnerability, and the dark atmosphere that introduced the XO universe.",
        "spotify_uri": "spotify:album:7zCODUHkfuRxsUjtuzNqbd",
        "player_mode": "album",
        "songs": [
            {"track": 1, "title": "High for This", "description": "An invitation into a world of heightened sensation, uncertainty, and surrender."},
            {"track": 2, "title": "What You Need", "description": "A complicated connection where desire and emotional distance pull in opposite directions."},
            {"track": 3, "title": "House of Balloons / Glass Table Girls", "description": "Two contrasting halves move from a hazy party atmosphere into a darker, more chaotic world."},
            {"track": 4, "title": "The Morning", "description": "A cool, detached look at excess, ambition, and the lifestyle surrounding the early rise."},
            {"track": 5, "title": "Wicked Games", "description": "A vulnerable confession about intimacy, insecurity, and wanting to be loved despite feeling damaged."},
            {"track": 6, "title": "The Party & The After Party", "description": "A long night shifts from the energy of a party into a blurred, dreamlike after-hours encounter."},
            {"track": 7, "title": "Coming Down", "description": "The emotional crash after a night of escape, with regret and longing taking over."},
            {"track": 8, "title": "Loft Music", "description": "A drifting late-night atmosphere built around isolation, intoxication, and an uncertain connection."},
            {"track": 9, "title": "The Knowing", "description": "A haunting closer about betrayal, heartbreak, and the quiet certainty that something has changed."}
        ]
    },
    "thursday": {
        "title": "Thursday",
        "artwork": "https://image-cdn-fa.spotifycdn.com/image/ab67616d00001e02e01c2631218e2de27765b7d5",
        "year": 2011,
        "label": "2011 · THE SECOND CHAPTER",
        "description": "The second chapter expands the mystery: distance, obsession, fractured relationships, and the feeling of being caught between connection and escape.",
        "spotify_uri": "spotify:album:6F87lH0I09qlrzvCCKc7lz",
        "player_mode": "album",
        "songs": [
            {"track": 1, "title": "Lonely Star", "description": "A relationship shaped by absence, uncertainty, and the need to feel wanted."},
            {"track": 2, "title": "Life of the Party", "description": "A dark, uneasy party scene where excitement and danger sit uncomfortably close together."},
            {"track": 3, "title": "Thursday", "description": "A relationship follows its own rules, built around a particular night and emotional distance."},
            {"track": 4, "title": "The Zone", "description": "A hypnotic collaboration about slipping into a private headspace and shutting out the world."},
            {"track": 5, "title": "The Birds, Pt. 1", "description": "A warning about commitment from someone afraid of the pain that love can bring."},
            {"track": 6, "title": "The Birds, Pt. 2", "description": "The emotional consequences of that warning unfold in a tense and dramatic continuation."},
            {"track": 7, "title": "Gone", "description": "An extended, restless journey through memory, excess, and the desire to disappear."},
            {"track": 8, "title": "Rolling Stone", "description": "A more exposed moment about identity, emotional walls, and the fear of being misunderstood."},
            {"track": 9, "title": "Heaven or Las Vegas", "description": "A blurred, atmospheric finale balancing euphoria, uncertainty, and emotional escape."}
        ]
    },
    "echoesofsilence": {
        "title": "Echoes of Silence",
        "artwork": "https://image-cdn-fa.spotifycdn.com/image/ab67616d00001e0236fb79728dbb379579cef97e",
        "year": 2011,
        "label": "2011 · THE FINAL CHAPTER",
        "description": "The final chapter turns inward: loneliness, consequences, emotional numbness, and the silence left after everything else fades.",
        "spotify_uri": "spotify:album:04hy4jb1GDD00otiwzsFUB",
        "player_mode": "album",
        "songs": [
            {"track": 1, "title": "D.D.", "description": "A dark reinterpretation that turns a familiar melody into something tense and unsettling."},
            {"track": 2, "title": "Montreal", "description": "A distant, reflective track about memory, language, and a connection that cannot quite be reached."},
            {"track": 3, "title": "Outside", "description": "A conflicted encounter explores intimacy, vulnerability, and the boundaries people try to keep."},
            {"track": 4, "title": "XO / The Host", "description": "A two-part descent from the XO world into a shadowy space of temptation and emotional detachment."},
            {"track": 5, "title": "Initiation", "description": "An unsettling story about pressure, power, and being pulled into a world you may not control."},
            {"track": 6, "title": "Same Old Song", "description": "A familiar cycle of desire and disappointment returns, with a guest verse adding another perspective."},
            {"track": 7, "title": "The Fall", "description": "A hazy confession about excess, consequences, and the difficulty of changing direction."},
            {"track": 8, "title": "Next", "description": "A cold, defensive reflection on fame, relationships, and emotional disconnection."},
            {"track": 9, "title": "Echoes of Silence", "description": "A stripped-back closing meditation on heartbreak, loneliness, and the emptiness that remains."}
        ]
    }
}


class XOHandler(BaseHTTPRequestHandler):
    def send_json(self, data, status=200):
        response = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(response)

    def do_HEAD(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        path = urlparse(self.path).path

        if path == "/api/albums":
            album_list = [
                {"id": album_id, "title": album["title"], "year": album["year"]}
                for album_id, album in albums.items()
            ]
            self.send_json(album_list)
            return

        if path.startswith("/api/albums/"):
            album_id = path.split("/")[-1]
            album = albums.get(album_id)
            if album is None:
                self.send_json({"error": "Album not found"}, 404)
                return
            self.send_json(album)
            return

        self.send_json({
            "message": "Welcome to XO WORLD!",
            "available_endpoints": ["/api/albums", "/api/albums/kissland",
                "/api/albums/houseofballoons", "/api/albums/thursday",
                "/api/albums/echoesofsilence"]
        })


host = "0.0.0.0"
port = int(os.environ.get("PORT", 8000))
server = HTTPServer((host, port), XOHandler)
print(f"XO WORLD API is running on {host}:{port}")
server.serve_forever()
