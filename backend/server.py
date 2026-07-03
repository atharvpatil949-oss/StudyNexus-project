from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from mcp_client import ConciergeAgent

class RequestHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/api/dashboard':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length) if content_length > 0 else b'{}'
            ui_state = json.loads(post_data.decode('utf-8')) if post_data else {}

            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            agent = ConciergeAgent(role="viewer")
            dashboard = agent.execute("view daily schedule", "get_daily_dashboard", {"ui_state": ui_state})
            self.wfile.write(json.dumps(dashboard).encode('utf-8'))
        elif self.path == '/api/task':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            body = json.loads(post_data.decode('utf-8'))
            
            agent = ConciergeAgent(role="admin")
            res = agent.execute(body.get("intent", ""), body.get("tool", ""), body.get("kwargs", {}))
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(res).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

def run(server_class=HTTPServer, handler_class=RequestHandler, port=8000):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f'Starting httpd on port {port}...')
    httpd.serve_forever()

if __name__ == "__main__":
    run()
