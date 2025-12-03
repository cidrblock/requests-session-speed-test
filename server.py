# server.py - Minimal HTTP server for latency testing
# Run inside the network namespace:
#   sudo ip netns exec latencytest python3 server.py

from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    # Enable HTTP/1.1 keep-alive (HTTP/1.0 closes connection after each request)
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        body = b"ok"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", len(body))  # Required for keep-alive
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        # Suppress request logging for cleaner output
        pass


if __name__ == "__main__":
    server = HTTPServer(("10.10.0.2", 8000), Handler)
    print("Server running at http://10.10.0.2:8000/")
    server.serve_forever()

