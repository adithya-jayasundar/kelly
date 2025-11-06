from http.server import BaseHTTPRequestHandler
import json

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        greeting = """Greetings, seeker of truth and light,
I'm Kelly, who answers with poetic sight.
Ask me of anything - AI, life, or more,
And I'll verse my thoughts from wisdom's core.

With skepticism sharp and evidence keen,
I'll examine each claim and what lies between.
In professional verse, analytical and true,
I'll craft poetic answers just for you.

So pose your questions, whatever they may be,
From science to daily life, ask Kelly.
In stanzas of reason, my answers unfold,
Professional, thoughtful, in verses bold."""
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        response = json.dumps({'greeting': greeting})
        self.wfile.write(response.encode())
        return
