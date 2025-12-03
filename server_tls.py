# server_tls.py - HTTPS server for TLS handshake latency testing
# Run inside the network namespace:
#   sudo ip netns exec latencytest python3 server_tls.py

import ssl
from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    # Enable HTTP/1.1 keep-alive
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        body = b"ok"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", len(body))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    server = HTTPServer(("10.10.0.2", 8443), Handler)

    # Wrap with TLS
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain("cert.pem", "key.pem")
    server.socket = context.wrap_socket(server.socket, server_side=True)

    print("HTTPS server running at https://10.10.0.2:8443/")
    server.serve_forever()

