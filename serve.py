#!/usr/bin/env python3
"""
HAK5 WiFi Pager Theme Visual Renderer Server
Run this script to start the web server and view theme renderings in your browser.
"""

import http.server
import socketserver
import webbrowser
import os
from pathlib import Path

PORT = 8000

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add CORS headers to allow local file access
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()

    def log_message(self, format, *args):
        # Custom log format
        print(f"[{self.log_date_time_string()}] {format % args}")

def main():
    # Change to script directory
    os.chdir(Path(__file__).parent)
    
    Handler = MyHTTPRequestHandler
    
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print("=" * 70)
        print(f"🚀 HAK5 WiFi Pager Theme Visual Renderer")
        print("=" * 70)
        print(f"Server running at: http://localhost:{PORT}")
        print(f"Open in browser:   http://localhost:{PORT}/index.html")
        print("=" * 70)
        print("Press Ctrl+C to stop the server")
        print("=" * 70)
        
        # Try to open browser automatically
        try:
            webbrowser.open(f'http://localhost:{PORT}/index.html')
            print("✓ Browser opened automatically")
        except:
            print("⚠ Could not open browser automatically")
        
        print("\nServer logs:")
        print("-" * 70)
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n" + "=" * 70)
            print("Server stopped")
            print("=" * 70)

if __name__ == "__main__":
    main()
