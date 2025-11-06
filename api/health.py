from http.server import BaseHTTPRequestHandler
import json
import sys
import os

# Add parent directory to path
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            from llm_handler import LLMHandler
            
            llm = LLMHandler()
            health = llm.health_check()
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response = json.dumps(health)
            self.wfile.write(response.encode())
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response = json.dumps({'status': 'unhealthy', 'error': str(e)})
            self.wfile.write(response.encode())
