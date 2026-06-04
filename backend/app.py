from http.server import BaseHTTPRequestHandler, HTTPServer
import socket

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()

        self.wfile.write(b"Hello from internal backend service\n\n")
        self.wfile.write(b"Headers received by backend:\n\n")

        for name, value in self.headers.items():
            line = f"{name}: {value}\n"
            self.wfile.write(line.encode())

        self.wfile.write(b"\nBackend container hostname:\n")
        self.wfile.write(socket.gethostname().encode())

server = HTTPServer(("0.0.0.0", 5000), Handler)

print("Backend running on port 5000")
server.serve_forever()