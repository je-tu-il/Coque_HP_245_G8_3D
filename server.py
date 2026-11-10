"""
Coque HP 245 G8 3D - Backend Server & CAD API
Port: 8099
"""
import os
import sys
import json
import urllib.parse
import http.server
import socketserver
import cad_engine

PORT = 8099
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def handle_get(handler, parsed):
    path = parsed.path
    query_params = urllib.parse.parse_qs(parsed.query)

    if path == "/api/specs":
        handler.send_response(200)
        handler.send_header("Content-Type", "application/json; charset=utf-8")
        handler.end_headers()
        data = {
            "specs": cad_engine.CHASSIS_SPECS,
            "materials": cad_engine.MATERIALS,
            "inserts": cad_engine.INSERT_SPECS
        }
        handler.wfile.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))
        return True

    if path == "/api/dimensions":
        mat = query_params.get("material", ["PETG"])[0]
        wall = float(query_params.get("wall", [2.2])[0])
        dim = cad_engine.calculate_adjusted_dimensions(mat, wall)
        handler.send_response(200)
        handler.send_header("Content-Type", "application/json; charset=utf-8")
        handler.end_headers()
        handler.wfile.write(json.dumps(dim, ensure_ascii=False).encode("utf-8"))
        return True

    if path == "/api/slicer":
        mat = query_params.get("material", ["PETG"])[0]
        prof = cad_engine.generate_slicer_profile(mat)
        handler.send_response(200)
        handler.send_header("Content-Type", "application/json; charset=utf-8")
        handler.end_headers()
        handler.wfile.write(json.dumps(prof, ensure_ascii=False).encode("utf-8"))
        return True

    if path == "/api/download/scad":
        part = query_params.get("part", ["bottom"])[0]
        scad_file = "hp_245_g8_bottom_shell.scad" if part == "bottom" else "hp_245_g8_hinge_bracket.scad"
        file_path = os.path.join(BASE_DIR, "cad_models", scad_file)
        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            handler.send_response(200)
            handler.send_header("Content-Type", "application/x-openscad")
            handler.send_header("Content-Disposition", f"attachment; filename=\"{scad_file}\"")
            handler.end_headers()
            handler.wfile.write(content.encode("utf-8"))
            return True

    return False

def handle_post(handler, parsed, payload):
    return False

class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/health":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "healthy", "service": "Coque_HP_245_G8_3D", "port": PORT}).encode("utf-8"))
            return
        if handle_get(self, parsed):
            return
        return super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        content_len = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_len).decode("utf-8") if content_len > 0 else "{}"
        try:
            payload = json.loads(body)
        except Exception:
            payload = {}
        if handle_post(self, parsed, payload):
            return
        self.send_response(404)
        self.end_headers()

if __name__ == "__main__":
    socketserver.TCPServer.allow_reuse_address = True
    os.chdir(BASE_DIR)
    with socketserver.TCPServer(("", PORT), CustomHandler) as httpd:
        print(f"[Coque HP 245 G8 3D] Serveur actif sur http://localhost:{PORT}")
        httpd.serve_forever()
