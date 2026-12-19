import os
from http.server import HTTPServer
from api.index import handler

port = int(os.environ.get("PORT", "80"))

server = HTTPServer(("0.0.0.0", port), handler)
print(f"Alice webhook started on port {port}")

server.serve_forever()