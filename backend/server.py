from http.server import HTTPServer, BaseHTTPRequestHandler


class XOHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/trilogy":
            message = "Three mixtapes. One dark universe."

        elif self.path == "/kissland":
            message = "Welcome to Kiss Land."

        else:
            message = "Welcome to XO WORLD!"

        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()

        self.wfile.write(message.encode("utf-8"))


server = HTTPServer(("localhost", 8000), XOHandler)

print("XO WORLD server is running...")

server.serve_forever()
