from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse
import json
import os


# Our first album: Kiss Land.
# Each album is a dictionary, and its songs are stored in a list.
albums = {
    "kissland": {
        "title": "Kiss Land",
        "year": 2013,
        "description": "A strange new world of neon lights, isolation, and obsession.",
        "songs": [
            {
                "track": 1,
                "title": "Professional",
                "description": "An atmospheric opening about fame, ambition, and the emotional distance that can come with success."
            },
            {
                "track": 2,
                "title": "The Town",
                "description": "A dark reflection on returning to a place shaped by memories, relationships, and change."
            },
            {
                "track": 3,
                "title": "Adaptation",
                "description": "A song about changing yourself to survive a new life, while feeling the cost of that transformation."
            },
            {
                "track": 4,
                "title": "Love in the Sky",
                "description": "A hazy, intimate escape into a relationship that feels detached from the outside world."
            },
            {
                "track": 5,
                "title": "Belong to the World",
                "description": "A conflicted story about desire, attachment, and realizing someone cannot be held onto."
            },
            {
                "track": 6,
                "title": "Live For",
                "description": "A collaboration about chasing the rush of success and the lifestyle surrounding it."
            },
            {
                "track": 7,
                "title": "Wanderlust",
                "description": "A restless track about freedom, movement, and refusing to stay in one place."
            },
            {
                "track": 8,
                "title": "Kiss Land",
                "description": "The album's unsettling centerpiece, exploring temptation and unfamiliar territory."
            },
            {
                "track": 9,
                "title": "Pretty",
                "description": "A tense song about jealousy, heartbreak, and the darker side of romantic obsession."
            },
            {
                "track": 10,
                "title": "Tears in the Rain",
                "description": "A reflective closing track about loneliness, fame, and the fear of being forgotten."
            }
        ]
    }
}


class XOHandler(BaseHTTPRequestHandler):

    def send_json(self, data):
        response = json.dumps(data).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()

        self.wfile.write(response)

    def do_HEAD(self):
        # Render uses HEAD requests for health checks.
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        # Ignore query parameters so tracking tags don't break API routes.
        path = urlparse(self.path).path

        if path == "/api/albums":
            album_list = [
                {
                    "id": album_id,
                    "title": album["title"],
                    "year": album["year"]
                }
                for album_id, album in albums.items()
            ]
            self.send_json(album_list)

        elif path.startswith("/api/albums/"):
            album_id = path.split("/")[-1]
            album = albums.get(album_id)

            if album is None:
                self.send_response(404)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                self.wfile.write(json.dumps({"error": "Album not found"}).encode("utf-8"))
                return

            self.send_json(album)

        else:
            self.send_json({
                "message": "Welcome to XO WORLD!",
                "available_endpoints": [
                    "/api/albums",
                    "/api/albums/kissland"
                ]
            })


host = "0.0.0.0"
port = int(os.environ.get("PORT", 8000))
server = HTTPServer((host, port), XOHandler)

print(f"XO WORLD API is running on {host}:{port}")

server.serve_forever()
