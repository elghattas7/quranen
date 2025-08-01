#!/usr/bin/env python3
"""
Simple HTTP server with CORS support for the English Quran reader
"""

import http.server
import socketserver
import os
import mimetypes
from urllib.parse import urlparse

class CORSHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add CORS headers
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Cross-Origin-Embedder-Policy', 'require-corp')
        self.send_header('Cross-Origin-Opener-Policy', 'same-origin')
        super().end_headers()
    
    def do_OPTIONS(self):
        # Handle OPTIONS requests for CORS
        self.send_response(200)
        self.end_headers()
    
    def guess_type(self, path):
        # Ensure correct MIME type for PDFs
        mimetype, encoding = mimetypes.guess_type(path)
        if path.endswith('.pdf'):
            mimetype = 'application/pdf'
        elif path.endswith('.js'):
            mimetype = 'application/javascript'
        elif path.endswith('.css'):
            mimetype = 'text/css'
        elif path.endswith('.html'):
            mimetype = 'text/html'
        return mimetype, encoding
    
    def log_message(self, format, *args):
        # Custom log
        print(f"[{self.date_time_string()}] {format % args}")

def run_server(port=8002):
    # Change to script directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    print(f"🚀 Starting English Quran server on port {port}")
    print(f"📁 Directory: {os.getcwd()}")
    print(f"🌐 URL: http://localhost:{port}")
    print(f"📖 PDF: {os.path.exists('quranEN.pdf')}")
    
    with socketserver.TCPServer(("", port), CORSHTTPRequestHandler) as httpd:
        print(f"✅ Server started successfully")
        print("Press Ctrl+C to stop")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Stopping server")

if __name__ == "__main__":
    run_server()
